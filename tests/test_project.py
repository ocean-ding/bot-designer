import re
import runpy
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from build import SKILL, build

shortlist = runpy.run_path(str(SKILL / "scripts/shortlist.py"))["shortlist"]


class PackageTests(unittest.TestCase):
    def test_portable_bundle(self):
        expected = {"LICENSE", "SKILL.md", "agents/openai.yaml", "references/learning.md",
                    "references/orca.md", "references/pocket.txt",
                    "references/creator.md", "references/examples.md", "scripts/shortlist.py"}
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "new"
            build(output)
            with ZipFile(output / "bot-designer.zip") as z:
                self.assertEqual(set(z.namelist()), {"bot-designer/" + k for k in expected})
                for name in expected:
                    source = SKILL.parent if name == "LICENSE" else SKILL
                    data = (source / name).read_bytes()
                    self.assertEqual(data, z.read("bot-designer/" + name))
                    self.assertEqual(data, (output / "bot-designer" / name).read_bytes())
            for name, ref in [("手机通用版.txt", "pocket.txt"), ("自媒体创作者底稿.md", "creator.md")]:
                self.assertEqual((output / name).read_bytes(), (SKILL / "references" / ref).read_bytes())
            with self.assertRaises(FileExistsError):
                build(output)

    def test_readme_examples(self):
        readme = (SKILL.parent / "README.md").read_text(encoding="utf-8")
        examples = (SKILL / "references/examples.md").read_text(encoding="utf-8")
        sections = examples.split("\n## ")[1:]
        self.assertTrue(sections)
        for section in sections:
            title = section.splitlines()[0]
            anchor = title.replace("·", "").replace(" ", "-")
            with self.subTest(title=title):
                self.assertIn("bot-designer/references/examples.md#" + anchor, readme)
                self.assertRegex(section, r"```text\n[^`]+\n```")
                self.assertGreaterEqual(section.count("**我**"), 2)

    def test_reference_links_are_local(self):
        for doc in SKILL.rglob("*.md"):
            for ref in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if ref.startswith("https://"):
                    continue
                path = (doc.parent / ref).resolve()
                self.assertIn(SKILL, path.parents)
                self.assertTrue(path.is_file(), ref)


class CandidateTests(unittest.TestCase):
    def test_only_same_scope_and_value(self):
        item = dict(scope="content_type", scope_value="短文", key="first", rule="先给例子",
                    occurrences=2, hard=True, confirmed=True)
        data = {"patterns": [item, dict(item, scope="global"), dict(item, scope="persona"),
                             dict(item, scope_value="长文"), dict(item, occurrences=False)]}
        self.assertEqual(shortlist(data, "content_type", "短文")["candidates_only"],
                         [dict(key="first", rule="先给例子", occurrences=2)])

    def test_reject_ambiguous_input(self):
        for scope, value in [("global", "全部"), ("column", "栏目"), ("persona", " ")]:
            with self.subTest(scope=scope), self.assertRaises(ValueError):
                shortlist({"patterns": []}, scope, value)


if __name__ == "__main__":
    unittest.main()
