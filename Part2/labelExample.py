
from PyQt6.QtGui import QIcon, QFont, QPixmap, QMovie
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
import sys
class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 700, 400)
        self.setWindowTitle("Python Gui development")
        self.setWindowIcon(QIcon("../images/python.png"))
        label = QLabel("Python Gui development",self)
        label.setText("new text")
        label.move(100,100)
        label.setFont(QFont("Arial", 20))
        label.setStyleSheet("color: green;")
        label.setText(str(12))
        label.setNum(24)
        label.clear()

        label2=QLabel(self)
        # pixmap = QPixmap("../images/python.png")
        # label2.setPixmap(pixmap)
        movie= QMovie("../images/movie.gif")
        label2.setMovie(movie)
        movie.start()




app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
