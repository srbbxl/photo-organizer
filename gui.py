import os
import datetime

from single_auto_organizer import SingleOrgainizer
from tags_window import TagEntryWindow

from PIL import Image
from PIL.ExifTags import TAGS

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox, QCheckBox, QLineEdit,
    QRadioButton
)


class PhotoOrganizerApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Photo organizer")
        self.resize(250, 300)

        self.source_dir = ''
        self.dest_dir = ''
        self.tag = ''
        self.dates = {}

        self.label_from = QLabel('No directory has been chosen')
        self.label_to = QLabel('No directory has been chosen')
        self.label_confirm = QLabel('Organize your photos')

        self.btn_source = QPushButton('Choose source folder')
        self.btn_dest = QPushButton('Choose destination folder')
        self.btn_confirm = QPushButton('Organize')

        self.rbtn_single = QRadioButton('Universal tag to all folders')
        self.rbtn_single.setDisabled(True)
        self.rbtn_multi = QRadioButton('Individual tag to all folders')
        self.rbtn_multi.setDisabled(True)

        self.tag_entry = QLineEdit()
        self.tag_entry.setPlaceholderText('Enter tag here')
        self.tag_entry.setDisabled(True)

        self.dialogs = list()

        self.tag_checkbox = QCheckBox('Choose tag')

        self.init_ui()

        self.btn_source.clicked.connect(self.choose_source)
        self.btn_dest.clicked.connect(self.choose_dest)
        self.btn_confirm.clicked.connect(self.organize)
        self.tag_checkbox.clicked.connect(self.enable_tags)
        self.rbtn_single.clicked.connect(self.enable_single_tag)
        self.rbtn_multi.clicked.connect(self.enable_multi_tag)

    def init_ui(self):
        layout = QVBoxLayout()
        button_widget = QWidget()
        button_layout = QVBoxLayout()

        button_widget.setLayout(button_layout)

        layout.addWidget(self.btn_source)
        layout.addWidget(self.label_from)
        layout.addWidget(self.btn_dest)
        layout.addWidget(self.label_to)

        layout.addWidget(self.tag_checkbox)
        button_layout.addWidget(self.rbtn_single)
        button_layout.addWidget(self.tag_entry)
        button_layout.addWidget(self.rbtn_multi)

        layout.addWidget(button_widget)
        layout.addWidget(self.btn_confirm)
        layout.addWidget(self.label_confirm)

        self.setLayout(layout)

    def choose_source(self):
        dir_name = QFileDialog.getExistingDirectory(self, 'Choose source folder')
        if dir_name:
            self.source_dir = dir_name
            self.label_from.setText(f"Chosen source folder: {self.source_dir}")

    def choose_dest(self):
        dir_name = QFileDialog.getExistingDirectory(self, 'Choose destination folder')
        if dir_name:
            self.dest_dir = dir_name
            self.label_to.setText(f"Chosen destination folder: {self.dest_dir}")

    def enable_tags(self):
        self.tag = ''
        if self.tag_checkbox.isChecked():
            self.rbtn_single.setEnabled(True)
            self.rbtn_multi.setEnabled(True)
        else:
            self.rbtn_single.setEnabled(False)
            self.rbtn_multi.setEnabled(False)

    def enable_single_tag(self):
        if self.rbtn_single.isChecked():
            self.tag_entry.setEnabled(True)

    def enable_multi_tag(self):
        if self.rbtn_multi.isChecked():
            self.tag_entry.setDisabled(True)
            self.tag_entry.clear()

    def get_exif_data(self, file_path):
        try:
            img = Image.open(file_path)
            exif_data = img.getexif()

            if not exif_data:
                return None

            for tag, value in exif_data.items():
                tag = TAGS.get(tag, tag)
                if tag == "DateTimeOriginal":
                    date_obj = datetime.datetime.strptime(value, "%Y:%m:%d %H:%M:%S").date()
                    return date_obj.strftime("%d.%m.%Y")

        except Exception as e:
            print(f"Error with {file_path}: {e}")
            return None

    def date_listing(self):
        for x in os.listdir(self.source_dir):
            full_path = os.path.join(self.source_dir, x)

            if os.path.isfile(full_path):
                creation_date = self.get_exif_data(full_path)
                if creation_date is None:
                    print(f"{x} is not a valid file (probably does not have EXIF data")
                else:
                    self.dates[creation_date] = ''
                print(creation_date)

  #  def tags_entry_window(self):


    def organize(self):

        if not self.source_dir or not self.dest_dir:
            self.label_confirm.setText("No source folder selected")
            return
        else:
            if self.tag_checkbox.isChecked():

                if self.rbtn_single.isChecked():
                    self.tag = self.tag_entry.text()

                    confirm = QMessageBox.question(self, 'Organize your photos', "Organize your photos?",
                                                   QMessageBox.Yes | QMessageBox.No)

                    if confirm == QMessageBox.Yes:
                        organizer = SingleOrgainizer(self.source_dir, self.dest_dir, self.tag)
                        organizer.organize()
                        self.label_confirm.setText("Organize successfully")
                    else:
                        self.label_from.setText("Operation cancelled")

                elif self.rbtn_multi.isChecked():
                    self.date_listing()
                    tag_window = TagEntryWindow(self.source_dir, self.dest_dir, self.dates)
                    self.dialogs.append(tag_window)
                    tag_window.show()