import shutil
import os

from gen_content import generate_page

dir_path_static = "./static"
dir_path_public = "./public"
dir_path_content = "./content"
template_path = "template.html"


def main():
    copy_static_to_public(dir_path_static, dir_path_public)
    generate_page(
        os.path.join(dir_path_content, "index.md"),
        template_path,
        os.path.join(dir_path_public, "index.html"),
    )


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
