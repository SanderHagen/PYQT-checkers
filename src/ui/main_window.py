from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout
from .board import Board
from .menu import Menu

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt6 Checkers")
        self.setMinimumSize(800, 600)
        
        main_widget = QWidget()
        main_layout = QHBoxLayout()
        main_layout.addWidget(Board(self), 2)
        main_layout.addWidget(Menu(), 1)

        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
    