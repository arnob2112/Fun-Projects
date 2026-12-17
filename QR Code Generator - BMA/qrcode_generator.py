import os
import qrcode
import pythoncom
import docx2pdf
import cv2
import numpy as np
from flask import redirect, url_for

from docx import Document
from docx.shared import Mm, Pt
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.enum.text import WD_ALIGN_PARAGRAPH


# QR data
# name = "Ehshan"
# oc_number = 14299
# platoon = "M-5"
# data = "BMA-PT-14299-d160f7f3-ce4e-4e35-92d9-25eabb34a2e1"

def generate_qr_code(name, oc_number, platoon, data):
    # Updating specification of qr code
    qr = qrcode.QRCode(border=1)

    # Generating QR code
    if type(data) is str:
        info = data
        # print("str: ")
    else:
        # Read image bytes directly into memory
        image_bytes = data.read()

        # Convert bytes into an OpenCV image
        array = np.frombuffer(image_bytes, dtype=np.uint8)
        image = cv2.imdecode(array, cv2.IMREAD_COLOR)
        info = scan_qr_code(image)

    qr.add_data(info)
    qr.make(fit=True)
    img = qr.make_image(
        fill_color="#000000",
        back_color="#FFFFFF"
    )
    img.save("./Results/qr_img.png")
    print("QR code generated.")

    formating_into_A4(name, oc_number, platoon)
    converting_doc2pdf()
    os.remove("./Results/qr_img.png")

def scan_qr_code(image):
    detector = cv2.QRCodeDetector()
    info, points, _ = detector.detectAndDecode(image)

    if info:
        return info
    return None

def scan_from_webcam():
    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return None

    decoded_data = None

    print("Show a QR code to the webcam. Press 'q' to quit.")

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                print("Error: Could not read webcam frame.")
                break

            # Detect and decode the QR code
            data, points, _ = detector.detectAndDecode(frame)

            if data:
                decoded_data = data
                # print("QR Code detected:", decoded_data)

                # Draw a box around the QR code
                if points is not None:
                    points = points.astype(int).reshape(-1, 2)

                    for i in range(len(points)):
                        pt1 = tuple(points[i])
                        pt2 = tuple(points[(i + 1) % len(points)])
                        cv2.line(frame, pt1, pt2, (0, 255, 0), 3)

                cv2.putText(
                    frame, data[:50], (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                cv2.imshow("QR Code Scanner", frame)
                cv2.waitKey(500)  # Briefly show the detected QR code
                break

            # Display the live webcam feed
            cv2.namedWindow("QR Code Scanner", cv2.WINDOW_NORMAL)
            cv2.setWindowProperty("QR Code Scanner", cv2.WND_PROP_TOPMOST, 1)
            cv2.putText(
                frame, "Show a QR code to the webcam. Press 'q' to quit.",
                (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2, cv2.LINE_AA)
            cv2.imshow("QR Code Scanner", frame)

            # Allow the user to quit manually
            if cv2.waitKey(1) & 0xFF == ord("q"):
                return None

    finally:
        # Always release the webcam and close OpenCV windows
        cap.release()
        cv2.destroyAllWindows()

    return decoded_data



def formating_into_A4(name, oc_number, platoon):
    # Create Word document
    doc = Document()

    # A4 page
    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)

    # Margins
    section.left_margin = Mm(10)
    section.right_margin = Mm(10)
    section.top_margin = Mm(8)
    section.bottom_margin = Mm(4)

    # Create table: 5 rows × 2 columns
    table = doc.add_table(rows=5, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Set column widths
    for row in table.rows:
        row.cells[0].width = Mm(92)
        row.cells[1].width = Mm(92)

    for row in table.rows:
        row.height = Mm(56)
        row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY

    # Add QR code and text to each cell
    for row in table.rows:
        for cell in row.cells:

            # Name above QR code
            p1 = cell.paragraphs[0]
            p1.alignment = WD_ALIGN_PARAGRAPH.CENTER

            # Spacing
            p1.paragraph_format.space_before = Pt(30)
            p1.paragraph_format.space_after = Pt(0)
            p1.paragraph_format.line_spacing = 1

            text_run = p1.add_run(name.upper())
            text_run.font.name = "Arial"
            text_run.font.size = Pt(8)
            text_run.bold = True

            # QR code
            p = cell.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1

            run = p.add_run()
            run.add_picture("./Results/qr_img.png", width=Mm(23), height=Mm(23))

            # Data below QR code
            p2 = cell.add_paragraph()
            p2.alignment = WD_ALIGN_PARAGRAPH.CENTER

            p2.paragraph_format.space_before = Pt(0)
            p2.paragraph_format.space_after = Pt(1)
            p2.paragraph_format.line_spacing = 1

            text_run = p2.add_run(str(oc_number) + " - " + platoon)
            text_run.font.name = "Arial"
            text_run.font.size = Pt(8)
            text_run.bold = True

    # Save document
    doc.save("./Results/qr_doc.docx")
    print("Word document created successfully.")

def converting_doc2pdf():
    pythoncom.CoInitialize()
    try:
        docx2pdf.convert(
            "./Results/qr_doc.docx",
            "./Results/QR_Code.pdf"
        )
    finally:
        pythoncom.CoUninitialize()

    print("PDF created.")
    os.remove("./Results/qr_doc.docx")