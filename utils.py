import os

def get_unique_name(file_path):
    """
    Prevents overwriting files by adding a number if file already exists.
    Example: file.txt → file_1.txt → file_2.txt
    """
    if not os.path.exists(file_path):
        return file_path

    base, ext = os.path.splitext(file_path)
    counter = 1

    new_path = f"{base}_{counter}{ext}"
    while os.path.exists(new_path):
        counter += 1
        new_path = f"{base}_{counter}{ext}"

    return new_path


def is_hidden(file_name):
    """
    Checks if file is hidden (starts with .)
    """
    return file_name.startswith(".")