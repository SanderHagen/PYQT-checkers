#!/usr/bin/env python3

import sys
import os
from PyQt6.QtWidgets import QApplication

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("PyQt6 Checkers")
    app.setApplicationVersion("1.0.0")
    
    stylesheet_path = os.path.join(os.path.dirname(__file__), "resources", "styles.qss")
    if os.path.exists(stylesheet_path):
        with open(stylesheet_path, 'r') as f:
            app.setStyleSheet(f.read())
    
    try:
        window = MainWindow()
        window.show()
        
        sys.exit(app.exec())
        
    except Exception as e:
        print(f"Error loading: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    main()