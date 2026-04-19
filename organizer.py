import os
import shutil
from config import FILE_TYPES

def organize_folder(path):
    if not os.path.exists(path):
        print("Path does not exist")
        return

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            moved = False

            for folder, extensions in FILE_TYPES.items():
                if any(file.lower().endswith(ext) for ext in extensions):

                    folder_path = os.path.join(path, folder)

                    if not os.path.exists(folder_path):
                        os.makedirs(folder_path)

                    shutil.move(file_path, os.path.join(folder_path, file))
                    print(f"Moved: {file} → {folder}")
                    moved = True
                    break

            if not moved:
                other_path = os.path.join(path, "Others")
                if not os.path.exists(other_path):
                    os.makedirs(other_path)

                shutil.move(file_path, os.path.join(other_path, file))
                print(f"Moved: {file} → Others")