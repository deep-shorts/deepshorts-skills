"""Each thing `check.py` refuses, made wrong in a copy of a good plugin."""

import json
import tempfile
import unittest
from pathlib import Path

import check
import stamp

GUIDE = "---\nname: image\ndescription: Making images.\nmetadata:\n  version: \"1\"\n---\n\n# Images\n\nSee `references/models.md`.\n"
ENTRY = "---\nname: deepshorts\ndescription: Start here.\n---\n\n# DeepShorts\n\nVersion 0.0.0.\n\n| `image` | x |\n"


class Checks(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.root = Path(self.dir.name)
        self.write("skills/deepshorts/SKILL.md", ENTRY)
        self.write("skills/deepshorts/VERSION", "0.0.0\n")
        self.write("skills/deepshorts/image/GUIDE.md", GUIDE)
        self.write("skills/deepshorts/image/references/models.md", "# Models\n")
        for path in stamp.VERSIONED:
            self.write(path, json.dumps({"name": "deepshorts", "version": "0.0.0"}))
        stamp.stamp(self.root, "2.0.1")

    def write(self, path: str, text: str) -> None:
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)

    def edit(self, path: str, old: str, new: str) -> None:
        text = (self.root / path).read_text()
        assert old in text
        self.write(path, text.replace(old, new))

    def refuses(self, words: str) -> None:
        found = check.problems(self.root)
        self.assertTrue(any(words in line for line in found), found)

    def test_a_good_plugin_has_no_problems(self) -> None:
        self.assertEqual(check.problems(self.root), [])

    def test_stamp_writes_every_version(self) -> None:
        stamp.stamp(self.root, "2.0.2")
        self.assertIn("Version 2.0.2.", (self.root / "skills/deepshorts/SKILL.md").read_text())
        self.assertEqual(check.problems(self.root), [])

    def test_name_is_the_folder(self) -> None:
        self.edit("skills/deepshorts/image/GUIDE.md", "name: image", "name: images")
        self.refuses("name")

    def test_long_description(self) -> None:
        self.edit("skills/deepshorts/image/GUIDE.md", "Making images.", "a" * 1025)
        self.refuses("1024")

    def test_a_second_skill(self) -> None:
        self.write("skills/deepshorts/image/SKILL.md", GUIDE)
        self.refuses("one SKILL.md")

    def test_a_missing_reference(self) -> None:
        (self.root / "skills/deepshorts/image/references/models.md").unlink()
        self.refuses("references/models.md")

    def test_another_guides_reference(self) -> None:
        self.write("skills/deepshorts/video/GUIDE.md", GUIDE.replace("image", "video"))
        self.edit("skills/deepshorts/SKILL.md", "`image` | x", "`image` | x | `video`")
        self.assertEqual(check.problems(self.root), [])

    def test_a_guide_the_entry_does_not_name(self) -> None:
        self.write("skills/deepshorts/video/GUIDE.md", GUIDE.replace("image", "video").replace("See `references/models.md`.", ""))
        self.refuses("video")

    def test_a_folder_without_its_guide(self) -> None:
        (self.root / "skills/deepshorts/image/GUIDE.md").unlink()
        self.refuses("GUIDE.md")

    def test_versions_out_of_step(self) -> None:
        self.write("skills/deepshorts/VERSION", "2.0.9\n")
        self.refuses("version")

    def test_a_big_file(self) -> None:
        self.write("skills/deepshorts/image/references/models.md", "a" * (256 * 1024 + 1))
        self.refuses("256")

    def test_a_file_that_is_not_text(self) -> None:
        (self.root / "skills/deepshorts/image/a.pdf").write_bytes(b"%PDF\xff\xfe")
        self.refuses("not text")

    def test_what_never_ships(self) -> None:
        for bad in ("http://localhost:8000", "https://dev.deepshorts.ai", "123456789012", "AKIA" + "A" * 16, "sk-" + "a" * 24):
            with self.subTest(bad):
                self.write("skills/deepshorts/image/references/models.md", f"# Models\n{bad}\n")
                self.refuses("never ships")


if __name__ == "__main__":
    unittest.main()
