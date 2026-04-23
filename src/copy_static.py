import os
import shutil


def copy_files_recursive(src, dest):
    if not os.path.exists(dest):
        os.mkdir(dest)

    for filename in os.listdir(src):
        src_path = os.path.join(src, filename)
        dest_path = os.path.join(dest, filename)
        if os.path.isfile(src_path):
            print(f"Copying file {src_path} to {dest_path}")
            shutil.copy(src_path, dest_path)
        elif os.path.isdir(src_path):
            os.makedirs(dest_path, exist_ok=True)
            copy_files_recursive(src_path, dest_path)
