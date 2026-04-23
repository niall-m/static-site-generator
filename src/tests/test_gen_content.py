import unittest
import tempfile
from pathlib import Path

from gen_content import generate_page, extract_title


class TestGeneratePage(unittest.TestCase):
    def test_generate_page_replaces_template_placeholders(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            markdown_path = tmp_path / "index.md"
            template_path = tmp_path / "template.html"
            dest_path = tmp_path / "public" / "index.html"

            markdown_path.write_text("# Hello\n\nThis is **content**.", encoding="utf-8")
            template_path.write_text(
                "<html><head><title>{{ Title }}</title></head><body><article>{{ Content }}</article></body></html>",
                encoding="utf-8",
            )

            generate_page(str(markdown_path), str(template_path), str(dest_path))

            output = dest_path.read_text(encoding="utf-8")
            self.assertIn("<title>Hello</title>", output)
            self.assertIn("<article><div><h1>Hello</h1><p>This is <b>content</b>.</p></div></article>", output)
            self.assertNotIn("{{ Content }}", output)
            self.assertNotIn("{{ Title }}", output)


class TestExtractTitle(unittest.TestCase):
    def test_extract_title_from_h1(self):
        markdown = "# Hello"
        self.assertEqual(extract_title(markdown), "Hello")

    def test_extract_title_strips_whitespace(self):
        markdown = "#   Hello Boot.dev   "
        self.assertEqual(extract_title(markdown), "Hello Boot.dev")

    def test_extract_title_ignores_non_h1_headings(self):
        markdown = "## Subtitle\n# Real Title"
        self.assertEqual(extract_title(markdown), "Real Title")

    def test_extract_title_raises_without_h1(self):
        markdown = "## Subtitle\nParagraph text"
        with self.assertRaisesRegex(ValueError, "No h1"):
            extract_title(markdown)


if __name__ == "__main__":
    unittest.main()
