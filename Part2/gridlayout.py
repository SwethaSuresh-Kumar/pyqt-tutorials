from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QLabel
from PyQt6.QtGui import QIcon
import sys



class Window(QWidget):
    def displaymessage(self,param):
        self.label.setText(param)


    def __init__(self):
        super().__init__()

        self.setGeometry(200,200, 700, 400)
        self.setWindowTitle("PyQt6 QGridLayout")
        self.setWindowIcon(QIcon('images/python.png'))
        self.label = QLabel(self)
        grid = QGridLayout()

        btn1 = QPushButton("One")
        btn1.clicked.connect(lambda: self.displaymessage("1"))
        btn2 = QPushButton("Two")
        btn3 = QPushButton("Three")
        btn4 = QPushButton("Four")
        btn5 = QPushButton("Five")
        btn6 = QPushButton("Six")
        btn7 = QPushButton("Seven")
        btn8 = QPushButton("Eight")

        grid.addWidget(btn1, 0,0)
        grid.addWidget(btn2, 0, 1)
        grid.addWidget(btn3, 0, 2)
        grid.addWidget(btn4, 0, 3)
        grid.addWidget(btn5, 1, 0)
        grid.addWidget(btn6, 1, 1)
        grid.addWidget(btn7, 1, 2)
        grid.addWidget(btn8, 1, 3)

        self.setLayout(grid)




app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())