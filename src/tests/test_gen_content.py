import unittest
import tempfile
from pathlib import Path

from gen_content import generate_page, generate_pages_recursive, extract_title


class TestGeneratePage(unittest.TestCase):
    def test_generate_page_replaces_template_placeholders(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            markdown_path = tmp_path / "index.md"
            template_path = tmp_path / "template.html"
            dest_path = tmp_path / "docs" / "index.html"

            markdown_path.write_text(
                '# Hello\n\nThis is **content** with a [link](/blog/post) and ![image](/images/pic.png).',
                encoding="utf-8",
            )
            template_path.write_text(
                "<html><head><title>{{ Title }}</title></head><body><article>{{ Content }}</article></body></html>",
                encoding="utf-8",
            )

            generate_page(str(markdown_path), str(template_path), str(dest_path), "/repo/")

            output = dest_path.read_text(encoding="utf-8")
            self.assertIn("<title>Hello</title>", output)
            self.assertIn("<article><div><h1>Hello</h1>", output)
            self.assertIn("This is <b>content</b>", output)
            self.assertIn('href="/repo/blog/post"', output)
            self.assertIn('src="/repo/images/pic.png"', output)
            self.assertNotIn("{{ Content }}", output)
            self.assertNotIn("{{ Title }}", output)


class TestGeneratePagesRecursive(unittest.TestCase):
    def test_generate_pages_recursive_writes_html_files(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            content_dir = tmp_path / "content"
            blog_dir = content_dir / "blog" / "post"
            template_path = tmp_path / "template.html"
            dest_dir = tmp_path / "docs"

            blog_dir.mkdir(parents=True)
            dest_dir.mkdir()

            (content_dir / "index.md").write_text("# Home\n\nWelcome home.", encoding="utf-8")
            (blog_dir / "index.md").write_text("# Post\n\nNested page.", encoding="utf-8")
            template_path.write_text(
                "<html><head><title>{{ Title }}</title></head><body>{{ Content }}</body></html>",
                encoding="utf-8",
            )

            generate_pages_recursive(str(content_dir), str(template_path), str(dest_dir), "/repo/")

            self.assertTrue((dest_dir / "index.html").exists())
            self.assertTrue((dest_dir / "blog" / "post" / "index.html").exists())
            self.assertFalse((dest_dir / "index.md").exists())
            self.assertFalse((dest_dir / "blog" / "post" / "index.md").exists())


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
