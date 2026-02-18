
# Automatic Photo Organizer

A simple tool to automatically organize photos into folders based on their creation date, with optional tagging support.

## Features

- Choose source and target folders via GUI
- Automatically move files into date-based folders
- Optional: add a single tag to all folders or individual tags per folder
- Built with Python and PyQt5

## File Structure

- `single_auto_organizer.py` — core logic for moving files when using a single tag for all photos
- `multi_auto_organizer.py` — core logic for moving files when using individual tags per folder
- `gui.py` — main GUI for folder selection, tag choice, and organizing
- `tags_window.py` — GUI window for entering multiple tags per date/folder
- `main.py` — execution file that launches the application

## Screenshots / Usage Instructions

You can include screenshots to guide the user. Example:

![Main Window](screenshots/main_window.png)  
*Main application window with source/destination selection and tagging options.*

![Tag Window](screenshots/tag_entry_window.png)  
*Multi-tag window where individual tags can be assigned to folders.*

![Result](screenshots/dest.png)  
*Moved files into chosen directory*

### Basic Usage

1. Run the application:

   ```bash
   python main.py

2. Select the source folder with your photos.
3. Select the destination folder where organized folders will be created.
4. (Optional) Enable tags:

   * **Universal tag**: adds the same tag to all folders
   * **Individual tags**: open the multi-tag window and assign a tag per date/folder
5. Press **Organize** to move files.

## Requirements

* Python 3.10+
* PyQt5 (`QtCore`, `QtGui`, `QtWidgets`)
* exifread
* PIL
* Standard Python libraries: `os`, `shutil`, `datetime`