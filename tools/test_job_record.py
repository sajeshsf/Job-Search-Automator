"""The job record, recipes, settings, packs and READMEs must agree with the skills that exist."""
import csv
import json
import re
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugins/job-search-automator"
RECORD = (PLUGIN / "references/job-record.md").read_text(encoding="utf-8")
LAYOUT = (PLUGIN / "skills/tracker-sheet/references/sheet-layout.md").read_text(encoding="utf-8")
STATUSES = ["Pre-score", "Pending", "Resume-Ready", "Applied", "Shortlisted", "Rejected", "Deal-breaker", "Expired"]

SKILLS = {f.parent.name for f in PLUGIN.glob("skills/*/SKILL.md")}


def section(text, heading):
    return text.split(f"\n## {heading}", 1)[1].split("\n## ", 1)[0]


class JobRecordTest(unittest.TestCase):
    def test_fields_match_the_sheet_in_order(self):
        rows = re.findall(r"^\| ([^|]+) \|", section(RECORD, "Fields"), re.M)
        columns = re.findall(r"^\| [A-Z]{1,2} \| ([^|]+) \|", section(LAYOUT, "All jobs tab"), re.M)
        self.assertEqual([r for r in rows if r != "Field"], columns)

    def test_statuses_match_the_sheet(self):
        moves = section(RECORD, "Status")
        self.assertEqual(re.findall(r"^\| `([^`]+)` \|", section(LAYOUT, "All jobs tab"), re.M), STATUSES)
        self.assertEqual(set(re.findall(r"`([A-Z][A-Za-z-]+)`", moves)), set(STATUSES))

    def test_record_names_only_skills_that_exist(self):
        names = set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", RECORD))
        self.assertEqual(names - SKILLS, set())

    def test_rubric_is_the_same_in_the_review_and_the_shared_file(self):
        points = r"^- .+: /\d+$"
        review = (PLUGIN / "skills/resume-jd-alignment-review/SKILL.md").read_text(encoding="utf-8")
        shared = (PLUGIN / "references/fit-rubric.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(points, review, re.M), re.findall(points, shared, re.M))
        self.assertEqual(len(re.findall(points, shared, re.M)), 4)


class RecipesTest(unittest.TestCase):
    def test_recipes_match_the_example_settings_and_the_skills(self):
        text = (PLUGIN / "references/recipes.md").read_text(encoding="utf-8")
        table = dict(re.findall(r"^\| `(recipe_\w+)` \| [^|]+ \| `([^`]+)` \|", text, re.M))
        with open(PLUGIN / "config/settings.example.csv", encoding="utf-8") as file:
            settings = {row[0]: row[1] for row in csv.reader(file)}
        self.assertEqual(table, {k: v for k, v in settings.items() if k.startswith("recipe_")})
        self.assertEqual(len(table), 6)
        used = {name.strip() for recipe in re.findall(r"`([a-z-]+(?:; [a-z-]+)+)`", text) for name in recipe.split(";")}
        self.assertEqual(used - SKILLS, set())

    def test_every_example_setting_is_explained(self):
        config = (PLUGIN / "references/config.md").read_text(encoding="utf-8")
        with open(PLUGIN / "config/settings.example.csv", encoding="utf-8") as file:
            names = {row[0] for row in csv.reader(file)} - {"Setting"}
        self.assertEqual({n for n in names if f"`{n}`" not in config}, set())

    def test_linkedin_is_off_in_the_example(self):
        self.assertIn("\nlinkedin_search,off,", (PLUGIN / "config/settings.example.csv").read_text(encoding="utf-8"))


class PacksTest(unittest.TestCase):
    def test_every_skill_is_in_one_pack_and_in_the_readmes(self):
        packs = json.loads((PLUGIN.parent.parent / "tools/packs.json").read_text(encoding="utf-8"))
        listed = [skill for skills in packs.values() for skill in skills]
        self.assertEqual(sorted(listed), sorted(SKILLS))
        for readme in (PLUGIN / "README.md", PLUGIN / "skills/README.md"):
            text = readme.read_text(encoding="utf-8")
            rows = re.findall(r"^\| (?:\[)?([a-z]+(?:-[a-z]+)+)\b", text, re.M)
            self.assertEqual(sorted(rows), sorted(SKILLS), readme)


if __name__ == "__main__":
    unittest.main()
