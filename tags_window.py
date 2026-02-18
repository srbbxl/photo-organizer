import os
import random

from multi_auto_organizer import MultiOrganizer
from preview_label import PreviewLabel

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QPushButton, QScrollArea, QFrame, QLineEdit

class TagEntryWindow(QWidget):
    def __init__(self, source_dir, dest_dir, dates):
        super().__init__()

        self.source_dir = source_dir
        self.dest_dir = dest_dir

        self.dates = dates
        self.tag_inputs = {}

        self.setWindowTitle("Tag Entry")
        self.resize(800, 350)

        self.help_text = QLabel('Hover over folder icon to see preview of photos from assigned date')
        self.help_text.setAlignment(Qt.AlignCenter)
        self.help_text.setStyleSheet("font: 12px;")

        self.hlayout = QHBoxLayout()
        self.vlayout = QVBoxLayout()
        self.confirm_layout = QHBoxLayout()
        self.main_layout = QVBoxLayout()

        self.scroll_area = QScrollArea()
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setWidgetResizable(True)

        self.scroll_layout = QHBoxLayout()
        self.scroll_content = QWidget()
        self.scroll_content.setLayout(self.scroll_layout)

        self.scroll_area.setWidget(self.scroll_content)

        self.preview_area = QFrame()

        self.folder_icon = QPixmap('folder_icon.png')
        self.scaled_folder_icon = self.folder_icon.scaled(100, 100)

        for date in self.dates:
            self.adding_folders(date)

        self.btn_confirm = QPushButton("Confirm")
        self.btn_confirm.clicked.connect(self.on_confirm)

        self.init_ui()

    def init_ui(self):
        self.main_layout.addWidget(self.help_text)
        self.hlayout.addWidget(self.scroll_area)
        self.hlayout.addWidget(self.preview_area)
        self.confirm_layout.addWidget(self.btn_confirm)
        self.main_layout.addLayout(self.vlayout)
        self.main_layout.addLayout(self.hlayout)
        self.main_layout.addLayout(self.confirm_layout)
        self.setLayout(self.main_layout)

    def adding_folders(self, date):
        date_label = QLabel(str(date))
        date_label.setAlignment(Qt.AlignCenter)

        tag_input = QLineEdit()
        tag_input.setFixedWidth(200)

        preview_path = self.get_sample_photo(date)
        folder_icon = PreviewLabel(self.scaled_folder_icon, preview_path)
        folder_icon.setFixedWidth(200)
        folder_icon.setFixedHeight(150)
        folder_icon.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.addWidget(folder_icon)
        layout.addWidget(date_label)
        layout.addWidget(tag_input)

        block = QWidget()
        block.setLayout(layout)
        self.scroll_layout.addWidget(block)

        self.tag_inputs[date] = tag_input

    def get_sample_photo(self, date):
        folder_path = os.path.join(self.source_dir)
        files = [f for f in os.listdir(folder_path) if f.lower().endswith((".jpg", ".jpeg", ".png", ".nef"))]
        if not files:
            return None
        return os.path.join(folder_path, random.choice(files))

    def get_tags(self):
        tags = {}
        for date, widget in self.tag_inputs.items():
            tags[date] = widget.text()
        return tags

    def on_confirm(self):
        tags = self.get_tags()
        print(tags)
        multi_organizer = MultiOrganizer(self.source_dir, self.dest_dir, tags)
        multi_organizer.organize()
