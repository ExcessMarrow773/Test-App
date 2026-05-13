from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout


class Color(QWidget):
	def __init__(self, color, index):
		super().__init__()
		self.setAutoFillBackground(True)

		layout = QVBoxLayout()
		self.setLayout(layout)

		palette = self.palette()
		palette.setColor(QPalette.ColorRole.Window, QColor(color))
		self.setPalette(palette)

		label = QLabel(str(index))
		label.setStyleSheet("color: white")
		label.setAlignment(Qt.AlignmentFlag.AlignCenter)
		font = label.font()
		font.setPointSize(30)
		label.setFont(font)
		label.setAlignment(
			Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
		)
		layout.addWidget(label)
