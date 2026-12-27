from PyQt5.QtWidgets import (
    QWidget,
    QApplication,
    QPushButton,
    QLineEdit,
    QHBoxLayout,
    QVBoxLayout,
    QLabel
)


class calculate(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator")
        self.setStyleSheet("""
            QWidget {
                background-color: #efe3c2;
                color: #2b2b2b;
                font-family: "Courier New", "Courier", monospace;
                font-size: 28px;
                font-weight: bold;
            }
            QLineEdit {
                background-color: #fbf5e1;
                color: #1a1a1a;
                border: none;
                border-bottom: 3px solid #2b2b2b;
                padding: 6px;
            }
            QLabel {
                background: transparent;
                color: #6b5b45;
            }
            QPushButton {
                background-color: #2f2f2f;
                color: #f1e6c8;
                border: 4px solid #b9b2a0;
                border-radius: 28px;
                min-width: 56px;
                min-height: 56px;
            }
            QPushButton:hover {
                background-color: #444444;
            }
            QPushButton:pressed {
                background-color: #1a1a1a;
                border-color: #8a8472;
                padding-top: 4px;
            }
            QPushButton#op {
                background-color: #7a1f1f;
            }
            QPushButton#op:hover {
                background-color: #933030;
            }
            QPushButton#op:pressed {
                background-color: #5a1515;
            }
        """)

        self.number_edit = QLineEdit()
        self.number_edit.setReadOnly(True)
        self.lab = QLabel()

        self.btn_0 = QPushButton("0")
        self.btn_1 = QPushButton("1")
        self.btn_2 = QPushButton("2")
        self.btn_3 = QPushButton("3")
        self.btn_4 = QPushButton("4")
        self.btn_5 = QPushButton("5")
        self.btn_6 = QPushButton("6")
        self.btn_7 = QPushButton("7")
        self.btn_8 = QPushButton("8")
        self.btn_9 = QPushButton("9")

        self.btn_plus = QPushButton("+")
        self.btn_minus = QPushButton("-")
        self.btn_mult = QPushButton("*")
        self.btn_div = QPushButton("/")
        self.btn_eq = QPushButton("=")

        self.btn_plus.setObjectName("op")
        self.btn_minus.setObjectName("op")
        self.btn_mult.setObjectName("op")
        self.btn_div.setObjectName("op")
        self.btn_eq.setObjectName("op")

        self.row_1 = QHBoxLayout()
        self.row_1.addWidget(self.btn_7)
        self.row_1.addWidget(self.btn_8)
        self.row_1.addWidget(self.btn_9)
        self.row_1.addWidget(self.btn_plus)
        self.row_2 = QHBoxLayout()
        self.row_2.addWidget(self.btn_4)
        self.row_2.addWidget(self.btn_5)
        self.row_2.addWidget(self.btn_6)
        self.row_2.addWidget(self.btn_minus)
        self.row_3 = QHBoxLayout()
        self.row_3.addWidget(self.btn_1)
        self.row_3.addWidget(self.btn_2)
        self.row_3.addWidget(self.btn_3)
        self.row_3.addWidget(self.btn_mult)
        self.row_4 = QHBoxLayout()
        self.row_4.addStretch()
        self.row_4.addWidget(self.btn_0)
        self.row_4.addStretch()   
        self.row_4.addWidget(self.btn_div)
        self.row_5 = QHBoxLayout()
        self.row_5.addWidget(self.btn_eq)

        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.number_edit)
        self.vbox.addWidget(self.lab)

        self.vbox.addSpacing(55)
        self.vbox.addLayout(self.row_1)
        self.vbox.addLayout(self.row_2)
        self.vbox.addLayout(self.row_3)
        self.vbox.addLayout(self.row_4)
        self.vbox.addLayout(self.row_5)
        self.vbox.addSpacing(55)

        self.setLayout(self.vbox)

        # Holat o'zgaruvchilari
        self.first = None
        self.op = None
        self.new_input = False

        # Raqam tugmalari
        self.btn_0.clicked.connect(lambda: self.add_digit("0"))
        self.btn_1.clicked.connect(lambda: self.add_digit("1"))
        self.btn_2.clicked.connect(lambda: self.add_digit("2"))
        self.btn_3.clicked.connect(lambda: self.add_digit("3"))
        self.btn_4.clicked.connect(lambda: self.add_digit("4"))
        self.btn_5.clicked.connect(lambda: self.add_digit("5"))
        self.btn_6.clicked.connect(lambda: self.add_digit("6"))
        self.btn_7.clicked.connect(lambda: self.add_digit("7"))
        self.btn_8.clicked.connect(lambda: self.add_digit("8"))
        self.btn_9.clicked.connect(lambda: self.add_digit("9"))

        # Amal tugmalari
        self.btn_plus.clicked.connect(lambda: self.set_operation("+"))
        self.btn_minus.clicked.connect(lambda: self.set_operation("-"))
        self.btn_mult.clicked.connect(lambda: self.set_operation("*"))
        self.btn_div.clicked.connect(lambda: self.set_operation("/"))

        # "=" tugmasi
        self.btn_eq.clicked.connect(self.show_result)

    # Sonni chiroyli ko'rsatish: 5.0 -> 5
    def format_number(self, value):
        if value == int(value):
            return str(int(value))
        return str(value)

    # Natijadan keyin yoki xatodan keyin holatni tozalash
    def reset_state(self):
        self.first = None
        self.op = None
        self.new_input = True

    def add_digit(self, digit):
        if self.new_input:
            self.number_edit.clear()
            self.new_input = False
        self.number_edit.setText(self.number_edit.text() + digit)

    def set_operation(self, symbol):
        text = self.number_edit.text()

        if not text:
            self.lab.setText("Avval son kiriting")
            return

        try:
            self.first = float(text)
        except ValueError:
            self.lab.setText("Noto'g'ri son kiritildi!")
            self.number_edit.clear()
            return

        self.op = symbol
        self.lab.setText(self.format_number(self.first))
        self.new_input = True

    # Amallar alohida funksiyalarda
    def plus(self, a, b):
        return a + b

    def minus(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b

    def calculate_result(self, second):
        if self.op == "+":
            return self.plus(self.first, second)
        elif self.op == "-":
            return self.minus(self.first, second)
        elif self.op == "*":
            return self.multiply(self.first, second)
        else:
            return self.divide(self.first, second)

    def show_result(self):
        text = self.number_edit.text()

        # 1-son, amal yoki 2-son yo'q bo'lsa
        if self.op is None or self.first is None or not text or self.new_input:
            self.lab.setText("Avval son, amal va 2-sonni kiriting")
            return

        try:
            second = float(text)
            result = self.calculate_result(second)

            self.lab.clear()
            self.number_edit.setText(self.format_number(result))
        except ZeroDivisionError:
            self.lab.setText("Nolga bo'lib bo'lmaydi!")
            self.number_edit.setText("Xato")
        except ValueError:
            self.lab.setText("Noto'g'ri son kiritildi!")
            self.number_edit.clear()
        finally:
            self.reset_state()

app = QApplication([])
calculus = calculate()
calculus.show()
app.exec_()