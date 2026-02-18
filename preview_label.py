import os

from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QLabel

class PreviewLabel(QLabel):
    def __init__(self, folder_icon, preview_path=None):
        super().__init__()
        self.folder_icon = folder_icon
        self.preview_path = preview_path
        self.setPixmap(self.folder_icon)

    def enterEvent(self, event):
        if self.preview_path and os.path.exists(self.preview_path):
            pixmap = QPixmap(self.preview_path).scaled(200, 150, aspectRatioMode=1)
            self.setPixmap(pixmap)

    def leaveEvent(self, event):
        self.setPixmap(self.folder_icon)
