import sys
from PyQt6.QtWidgets import QApplication
from controller import MovieTrackerController
from gui import MovieTrackerView

def main() -> None:
    app = QApplication(sys.argv)
    window = MovieTrackerView()
    controller = MovieTrackerController(window)
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
