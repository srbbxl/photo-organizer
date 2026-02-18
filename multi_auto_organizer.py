import os
import shutil
import datetime
from PIL import Image, ExifTags

class MultiOrganizer:
    def __init__(self, base_dir, new_dir, tags):
        self.base_dir = base_dir
        self.new_dir = new_dir
        self.tags = tags

    def get_file_date(self, file_path):
        try:
            img = Image.open(file_path)
            exif = img.getexif()
            for tag_id, value in exif.items():
                tag = ExifTags.TAGS.get(tag_id, tag_id)
                if tag == 'DateTimeOriginal':
                    return datetime.datetime.strptime(value, "%Y:%m:%d %H:%M:%S").date()
        except:
            pass

        mod_time = os.path.getctime(file_path)
        return datetime.datetime.fromtimestamp(mod_time).date()

    def organize(self):
        os.makedirs(self.new_dir, exist_ok=True)

        for filename in os.listdir(self.base_dir):

            full_path = os.path.join(self.base_dir, filename)

            if not os.path.isfile(full_path):
                continue

            file_date = self.get_file_date(full_path)
            file_date_str = file_date.strftime("%d.%m.%Y")

            tag = self.tags.get(file_date_str, "")

            folder_name = file_date.strftime("%d.%m.%y") + (f" - {tag}" if tag else "")
            dest_folder = os.path.join(self.new_dir, folder_name)
            os.makedirs(dest_folder, exist_ok=True)

            dest_path = os.path.join(dest_folder, filename)
            shutil.copy(full_path, dest_path)
