from flask import Flask, render_template, request, send_file, session, url_for, redirect

from qrcode_generator import generate_qr_code, scan_from_webcam

app = Flask(__name__)
app.secret_key = "Arnob"


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name") # or "Arnob"
        oc_number = request.form.get("oc_number") # or 14299
        platoon = request.form.get("platoon") # or "M-5"
        data = request.form.get("data") # or "BMA-PT-14299-d160f7f3-ce4e-4e35-92d9-25eabb34a2e1"
        image = request.files["qr_image"]
        generate_qr_code(name, oc_number, platoon, data or image)
        return render_template("download_page.html", name=name)
    info = session.get("info") or ""
    session.clear()
    return render_template("home.html", info=info)

@app.route("/download", methods=["POST"])
def download():
    name = dict(request.form.items()).get("name")
    return send_file("./Results/QR_Code.pdf",
              as_attachment=True,
              download_name="{}_QR_code.pdf".format(name))

@app.route("/webcam", methods=["GET"])
def webcam():
    info = scan_from_webcam()
    session["info"] = info
    print("scaned from webcam: ",info)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
