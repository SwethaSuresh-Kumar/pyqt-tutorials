from PyQt6.QtWidgets import QApplication, QDialog
import sys

app = QApplication(sys.argv)
window = QDialog()
# window.statusBar().showMessage("welcome to pyqt")
# window.menuBar().addMenu("File")
window.show()
sys.exit(app.exec())

