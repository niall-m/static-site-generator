import os

from md_blocks import markdown_to_html_node


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for filename in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content, filename)
        if os.path.isfile(content_path):
            name, extension = os.path.splitext(filename)
            if extension != ".md":
                continue
            dest_path = os.path.join(dest_dir_path, f"{name}.html")
            generate_page(content_path, template_path, dest_path, basepath)
        elif os.path.isdir(content_path):
            dest_path = os.path.join(dest_dir_path, filename)
            os.mkdir(dest_path)
            generate_pages_recursive(content_path, template_path, dest_path, basepath)


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        content = f.read()

    with open(template_path, "r", encoding="utf-8") as f:
        template_file = f.read()

    html_str = markdown_to_html_node(content).to_html()
    title = extract_title(content)
    template_file = template_file.replace("{{ Title }}", title)
    template_file = template_file.replace("{{ Content }}", html_str)
    template_file = template_file.replace('href="/', f'href="{basepath}')
    template_file = template_file.replace('src="/', f'src="{basepath}')

    parent_dir = os.path.dirname(dest_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(template_file)


def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No h1 tag title tag found in markdown")
