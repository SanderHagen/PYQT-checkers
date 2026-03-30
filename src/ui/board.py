from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor

class Board(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.light_square_color = QColor(240, 217, 181)
        self.dark_square_color = QColor(181, 136, 99)
        self.setMinimumSize(400, 400)    

    def paintEvent(self, event):
        painter = QPainter(self)
        board_size = min(self.width(), self.height())
        square_size = board_size // 8
        
        for row in range(8):
            for col in range(8):
                x = col * square_size
                y = row * square_size
                
                if (row + col) % 2 == 0:
                    color = self.light_square_color
                else:
                    color = self.dark_square_color
                    
                painter.fillRect(x, y, square_size, square_size, color)