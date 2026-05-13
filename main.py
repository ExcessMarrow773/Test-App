import sys

from PyQt6.QtCore import Qt, QSize
from PyQt6.QtWidgets import QApplication, QMainWindow, QGridLayout, QWidget

from layout_colorwidget import Color

colors = ["#BF504D", "#9bbb5a", "#f79745", "#5081be", "#007B66"]

class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("My App")
		layout = QGridLayout()

		layout.setContentsMargins(0,0,0,0)
		# layout.setSpacing(20)

		for x in range(len(colors)):
			for y in range(len(colors)):
				colorSquare = Color(colors[round(y-x)], f"{x},{y}")
				colorSquare.setFixedSize(QSize(100, 100))
				layout.addWidget(colorSquare, x, y)

		widget = QWidget()
		widget.setLayout(layout)
		self.setCentralWidget(widget)



app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()