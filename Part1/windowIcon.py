from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QWidget
import sys

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 700, 400)
        self.setWindowTitle("Python Gui development")
        self.setWindowIcon(QIcon("../images/python.png"))
        self.setFixedSize(700, 400)
        self.setStyleSheet("background-color: green;")
        self.setWindowOpacity(0.8)

app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
