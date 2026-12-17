class CreateRow:
    segments = {
        "a" : "-",
        "f" : "|",
        "b" : "|",
        "g" : "-",
        "e" : "|",
        "c" : "|",
        "d" : "-"
    }
    digits = {
        0 : ["a", "f", "b", "e", "c", "d"],
        1 : ["b", "c"],
        2 : ["a", "b", "g", "e", "d"],
        3 : ["a", "b", "g", "c", "d"],
        4 : ["f", "b", "g", "c"],
        5 : ["a", "f", "g", "c", "d"],
        6 : ["a", "f", "g", "e", "c", "d"],
        7 : ["a", "b", "c"],
        8 : ["a", "f", "b", "g", "e", "c", "d"],
        9 : ["a", "f", "b", "g", "c"]
    }

    def __init__(self, size):
        self.size = size
    #top
    def top_row(self, d):
        top = " " + (self.segments["a"] if "a" in self.digits[d] else " ") * self.size + " "
        return top
    #upper
    def upper_row(self, d):
        left = self.segments["f"] if "f" in self.digits[d] else " "
        right = self.segments["b"] if "b" in self.digits[d] else " "
        return left + " " * self.size + right

    #middle
    def middle_row(self, d):
        middle = " " + (self.segments["g"] if "g" in self.digits[d] else " ") * self.size + " "
        return middle

    #lower
    def lower_row(self, d):
        left = self.segments["e"] if "e" in self.digits[d] else " "
        right = self.segments["c"] if "c" in self.digits[d] else " "
        return left + " " * self.size + right

    #bottom
    def bottom_row(self, d):
        bottom = " " + (self.segments["d"] if "d" in self.digits[d] else " ") * self.size + " "
        return bottom

class LCD(CreateRow):
    def __init__(self, number, size):
        super().__init__(size)
        self.number = number
        self.lcd = {
            "top" : [],
            "upper" : [],
            "middle" : [],
            "lower" : [],
            "bottom" : []
        }

        self.create_rows()
        self.show_number()

    def create_rows(self):
        for n in str(self.number):
            self.lcd["top"].append(self.top_row(int(n)))
            self.lcd["upper"].append(self.upper_row(int(n)))
            self.lcd["middle"].append(self.middle_row(int(n)))
            self.lcd["lower"].append(self.lower_row(int(n)))
            self.lcd["bottom"].append(self.bottom_row(int(n)))

    def show_number(self):
        print(" ".join(self.lcd["top"]))
        for _ in range(self.size):
            print(" ".join(self.lcd["upper"]))
        print(" ".join(self.lcd["middle"]))
        for _ in range(self.size):
            print(" ".join(self.lcd["lower"]))
        print(" ".join(self.lcd["bottom"]))


while True:
    s, n = map(int, input().split())
    if s == 0 and n == 0:
        break
    LCD(n, s)
