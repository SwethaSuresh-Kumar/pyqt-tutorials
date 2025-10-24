from PyQt6.QtWidgets import QApplication, QWidget, QDialog
from PyQt6 import uic
import sys

class UI(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("./images/WindowUI.ui",self)

app = QApplication(sys.argv)
ui = UI()
ui.show()
app.exec()