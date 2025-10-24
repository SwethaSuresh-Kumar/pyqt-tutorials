from PyQt6.QtWidgets import QApplication, QWidget, QHBoxLayout, QPushButton, QLabel
from PyQt6.QtGui import QIcon
import sys

class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(200, 200, 700, 400)
        self.setWindowTitle("PyQt6 QHBoxLayout")
        self.setWindowIcon(QIcon('images/python.png'))

        self.label = QLabel("", self)
        self.label.move(100, 100)

        hbox = QHBoxLayout()

        btn1 = QPushButton("Click One")
        btn1.clicked.connect(lambda checked=False, p="1": self.displaybutton(p))

        btn2 = QPushButton("Click Two")
        btn2.clicked.connect(lambda checked=False, p="2": self.displaybutton(p))

        btn3 = QPushButton("Click Three")
        btn3.clicked.connect(lambda checked=False, p="3": self.displaybutton(p))

        btn4 = QPushButton("Click Four")
        btn4.clicked.connect(lambda checked=False, p="4": self.displaybutton(p))

        hbox.addWidget(btn1)
        hbox.addWidget(btn2)
        hbox.addWidget(btn3)
        hbox.addWidget(btn4)
        hbox.addStretch(5)

        self.setLayout(hbox)

    def displaybutton(self, param):
        self.label.setText(f"You clicked button {param}")
        self.label.adjustSize()  # Resize label to fit new text

app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
