import tempfile
import unittest
from pathlib import Path

from copy_static import copy_files_recursive


class TestCopyFilesRecursive(unittest.TestCase):
    def test_copies_nested_directories_and_files(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            src_dir = tmp_path / "static"
            nested_dir = src_dir / "images" / "authors"
            dest_dir = tmp_path / "public"

            nested_dir.mkdir(parents=True)
            (src_dir / "index.css").write_text("body { color: red; }", encoding="utf-8")
            (src_dir / "images" / "logo.png").write_text("logo", encoding="utf-8")
            (nested_dir / "tolkien.txt").write_text("legendarium", encoding="utf-8")

            copy_files_recursive(str(src_dir), str(dest_dir))

            self.assertTrue((dest_dir / "index.css").exists())
            self.assertTrue((dest_dir / "images" / "logo.png").exists())
            self.assertTrue((dest_dir / "images" / "authors" / "tolkien.txt").exists())
            self.assertEqual(
                (dest_dir / "images" / "authors" / "tolkien.txt").read_text(encoding="utf-8"),
                "legendarium",
            )

    def test_allows_rerun_when_destination_tree_already_exists(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            src_dir = tmp_path / "static"
            nested_dir = src_dir / "images"
            dest_dir = tmp_path / "public"
            existing_nested_dir = dest_dir / "images"

            nested_dir.mkdir(parents=True)
            existing_nested_dir.mkdir(parents=True)

            (src_dir / "index.css").write_text("body { color: blue; }", encoding="utf-8")
            (nested_dir / "logo.png").write_text("new-logo", encoding="utf-8")
            (existing_nested_dir / "stale.txt").write_text("keep me", encoding="utf-8")

            copy_files_recursive(str(src_dir), str(dest_dir))

            self.assertEqual(
                (dest_dir / "index.css").read_text(encoding="utf-8"),
                "body { color: blue; }",
            )
            self.assertEqual(
                (dest_dir / "images" / "logo.png").read_text(encoding="utf-8"),
                "new-logo",
            )
            self.assertEqual(
                (dest_dir / "images" / "stale.txt").read_text(encoding="utf-8"),
                "keep me",
            )


if __name__ == "__main__":
    unittest.main()
