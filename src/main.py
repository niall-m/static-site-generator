import sys
import os
import shutil

from copy_static import copy_files_recursive
from gen_content import generate_pages_recursive

dir_path_static = "./static"
dir_path_gh_docs = "./docs"
dir_path_content = "./content"
template_path = "template.html"

def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    
    print("Deleting docs directory...")
    if os.path.exists(dir_path_gh_docs):
        shutil.rmtree(dir_path_gh_docs)

    copy_files_recursive(dir_path_static, dir_path_gh_docs)
    generate_pages_recursive(
        dir_path_content,
        template_path,
        dir_path_gh_docs,
        basepath,
    )


if __name__ == "__main__":
    main()
