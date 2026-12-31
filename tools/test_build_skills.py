import tempfile
import unittest
import zipfile
from pathlib import Path

from build_skills import build

HEAD = '---\nname: "{0}"\ndescription: "Does {0}."\n---\n'


class BuildTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.plugin = Path(folder.name).resolve() / "plugin"
        self.out = Path(folder.name).resolve() / "dist"

    def write(self, path, text):
        file = self.plugin / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)

    def run_build(self, skill):
        return build(self.plugin / "skills" / skill, self.plugin, self.out)

    def test_copies_linked_files_and_rewrites_links(self):
        self.write("skills/a/SKILL.md", HEAD.format("a") + "Read `${CLAUDE_PLUGIN_ROOT}/references/x.md`.")
        self.write("references/x.md", "See `files.md` and `~/other/config.json`.")
        self.write("references/files.md", "End.")
        report = self.run_build("a")
        self.assertEqual((report["errors"], report["warnings"], report["files"]), ([], [], 3))
        self.assertIn("Read `references/x.md`.", (self.out / "a/SKILL.md").read_text())
        self.assertIn("`references/files.md`", (self.out / "a/references/x.md").read_text())
        names = zipfile.ZipFile(self.out / "a.zip").namelist()
        self.assertEqual(sorted(names), ["a/SKILL.md", "a/references/files.md", "a/references/x.md"])

    def test_folder_mention_becomes_references(self):
        self.write("skills/a/SKILL.md", HEAD.format("a") + "In `${CLAUDE_PLUGIN_ROOT}/skills/b/references/`, or ${CLAUDE_PLUGIN_ROOT}/.")
        self.run_build("a")
        self.assertIn("In `references/`, or references/.", (self.out / "a/SKILL.md").read_text())

    def test_missing_file_is_an_error(self):
        self.write("skills/a/SKILL.md", HEAD.format("a") + "`${CLAUDE_PLUGIN_ROOT}/references/gone.md`")
        self.assertTrue(any("missing file" in e for e in self.run_build("a")["errors"]))

    def test_same_name_twice_is_an_error(self):
        self.write("skills/a/SKILL.md", HEAD.format("a") + "`references/x.md` `${CLAUDE_PLUGIN_ROOT}/references/x.md`")
        self.write("skills/a/references/x.md", "Own.")
        self.write("references/x.md", "Shared.")
        self.assertTrue(any("two different files" in e for e in self.run_build("a")["errors"]))

    def test_reaching_into_another_skill_is_a_warning(self):
        self.write("skills/a/SKILL.md", HEAD.format("a") + "`${CLAUDE_PLUGIN_ROOT}/skills/b/references/z.md`, `skills/b/SKILL.md`")
        self.write("skills/b/SKILL.md", HEAD.format("b"))
        self.write("skills/b/references/z.md", "Z.")
        warnings = self.run_build("a")["warnings"]
        self.assertIn("uses files of other skills: b", warnings)
        self.assertIn("opens other skills: b", warnings)

    def test_shared_file_pointing_to_another_is_a_warning(self):
        self.write("skills/a/SKILL.md", HEAD.format("a") + "`${CLAUDE_PLUGIN_ROOT}/references/x.md`")
        self.write("references/x.md", "See `y.md`.")
        self.write("references/y.md", "End.")
        self.assertTrue(any("x.md points to shared file y.md" in w for w in self.run_build("a")["warnings"]))

    def test_package_lists_only_the_settings_the_skill_uses(self):
        table = "| Setting | Value |\n|---|---|\n| `top_n` | Jobs |\n| `night_start`, `night_end` | Hours |\n| `day_batch` | Batch |\n\n## Reading\n"
        self.write("references/config.md", table)
        for skill in ("a", "tracker-sheet"):
            self.write(f"skills/{skill}/SKILL.md", HEAD.format(skill) + "`${CLAUDE_PLUGIN_ROOT}/references/config.md`: `night_end`.")
            self.run_build(skill)
        some = (self.out / "a/references/config.md").read_text()
        self.assertIn("`night_start`, `night_end`", some)
        self.assertNotIn("top_n", some)
        self.assertNotIn("day_batch", some)
        self.assertIn("day_batch", (self.out / "tracker-sheet/references/config.md").read_text())

    def test_wrong_name_is_an_error(self):
        self.write("skills/a/SKILL.md", HEAD.format("b"))
        self.assertTrue(self.run_build("a")["errors"])


if __name__ == "__main__":
    unittest.main()
