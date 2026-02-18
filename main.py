import sys

from gui import PhotoOrganizerApp

from PyQt5.QtWidgets import QApplication

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = PhotoOrganizerApp()
    window.show()
    app.exec_()