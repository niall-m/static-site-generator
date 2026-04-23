import os

from md_blocks import markdown_to_html_node


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        content = f.read()

    with open(template_path, "r", encoding="utf-8") as t:
        template_file = t.read()

    html_str = markdown_to_html_node(content).to_html()
    title = extract_title(content)
    template_file = template_file.replace("{{ Title }}", title)
    template_file = template_file.replace("{{ Content }}", html_str)

    parent_dir = os.path.dirname(dest_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as d:
        d.write(template_file)


def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No h1 tag title tag found in markdown")
