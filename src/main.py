import shutil
import os


def main():
    copy_static_to_public("static", "public")


def copy_static_to_public(src, dest):
    if os.path.exists(dest):
        shutil.rmtree(dest)
    os.mkdir(dest)
    _copy_recursive(src, dest)


def _copy_recursive(src_dir, dest_dir):
    for filename in os.listdir(src_dir):
        src_path = os.path.join(src_dir, filename)
        dest_path = os.path.join(dest_dir, filename)
        if os.path.isfile(src_path):
            print(f"Copying file {src_path} to {dest_path}")
            shutil.copy(src_path, dest_path)
        elif os.path.isdir(src_path):
            os.mkdir(dest_path)
            _copy_recursive(src_path, dest_path)


if __name__ == "__main__":
    main()
