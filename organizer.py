

#~ Core logic for Smart File Organizer.
#~ Responsible for organizing files into category folders.


import shutil
from pathlib import Path

from file_types import (
    IMAGE_EXTENSIONS,
    DOCUMENT_EXTENSIONS,
    VIDEO_EXTENSIONS,
    AUDIO_EXTENSIONS,
    ARCHIVE_EXTENSIONS,
    PROGRAMMING_EXTENSIONS
)

from config import CATEGORY_FOLDERS


def get_category(extension):

    # Returns the category name based on file extension.
  
    extension = extension.lower()

    if extension in IMAGE_EXTENSIONS:
        return CATEGORY_FOLDERS["Images"]

    if extension in DOCUMENT_EXTENSIONS:
        return CATEGORY_FOLDERS["Documents"]

    if extension in VIDEO_EXTENSIONS:
        return CATEGORY_FOLDERS["Videos"]

    if extension in AUDIO_EXTENSIONS:
        return CATEGORY_FOLDERS["Audio"]

    if extension in ARCHIVE_EXTENSIONS:
        return CATEGORY_FOLDERS["Archives"]

    if extension in PROGRAMMING_EXTENSIONS:
        return CATEGORY_FOLDERS["Programming"]

    return CATEGORY_FOLDERS["Others"]


def create_folder(folder):
    folder.mkdir(exist_ok=True)


def move_file(source_file, destination_folder):
    destination = destination_folder / source_file.name
    shutil.move(str(source_file), str(destination))


def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError("Selected folder does not exist.")

    statistics = {
        "Images": 0,
        "Documents": 0,
        "Videos": 0,
        "Audio": 0,
        "Archives": 0,
        "Programming": 0,
        "Others": 0
    }

    total_files = 0

    for item in folder.iterdir():
        if item.is_dir():
            continue

        category = get_category(item.suffix)
        destination_folder = folder / category

        create_folder(destination_folder)

        move_file(item, destination_folder)
        statistics[category] += 1
        total_files += 1

    return total_files, statistics