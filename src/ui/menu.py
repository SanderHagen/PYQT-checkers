from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor

class Menu(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor(200, 200, 200))
        painter.drawText(10, 20, "Player 1: 12")
        painter.drawText(10, 40, "Player 2: 12")