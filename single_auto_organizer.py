import shutil
import os
import datetime

class SingleOrgainizer:

    def __init__(self, base_dir, new_dir, tag):
        self.base_dir = base_dir
        self.new_dir = new_dir
        self.tag = tag


    def organize(self):
        if not os.path.exists(self.base_dir):
            print(f"Path {self.base_dir} does not exits")
            return
        
        os.makedirs(self.new_dir, exist_ok=True)

        for x in os.listdir(self.base_dir):
            full_path = os.path.join(self.base_dir, x)

            if os.path.isfile(full_path):
                mod_time = os.path.getctime(full_path)
                mod_date = datetime.datetime.fromtimestamp(mod_time)

                if self.tag == "":
                    date_str = mod_date.strftime("%d.%m.%y")
                else:
                    date_str = mod_date.strftime("%d.%m.%y") + f" - {self.tag}"

                date_folder = os.path.join(self.new_dir, date_str)
                os.makedirs(date_folder, exist_ok=True)

                new_path = os.path.join(date_folder, x)

                print(f"Processing {x}")
                print(f"Last modification date {mod_date}")
                print(f"File moved to {new_path}")

                shutil.copy(full_path, new_path)