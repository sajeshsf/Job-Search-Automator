"""project-setup/: every placeholder has an example, and it names only skills that exist."""
import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SETUP = REPO / "project-setup"
TEXT = {f.name: f.read_text(encoding="utf-8") for f in SETUP.glob("*.md")}


class ProjectSetupTest(unittest.TestCase):
    def test_placeholders_match_the_example_values(self):
        used = {name for text in TEXT.values() for name in re.findall(r"\{\{(\w+)\}\}", text)} - {"name"}
        self.assertEqual(used, set(json.loads((SETUP / "values.example.json").read_text(encoding="utf-8"))))

    def test_schedule_and_run_rules_have_the_same_steps(self):
        steps = re.findall(r"^\| `(\w+)` \|", TEXT["schedules.md"], re.M)
        prompts = re.findall(r"^\*\*(\w+):\*\*", TEXT["schedules.md"], re.M)
        owners = TEXT["run-rules.md"].split("## Who owns what", 1)[1].split("\n## ", 1)[0]
        self.assertEqual(steps, prompts)
        self.assertEqual(set(steps), set(re.findall(r"`(\w+)`", owners)))

    def test_skills_exist(self):
        skills = {f.parent.name for f in REPO.glob("plugins/job-search-automator/skills/*/SKILL.md")}
        named = {n for text in TEXT.values() for n in re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text)}
        self.assertEqual(named - skills - {"project-setup"}, set())

    def test_readme_lists_every_file(self):
        self.assertEqual({f.name for f in SETUP.iterdir()} - {"README.md"}, set(re.findall(r"\]\(([\w.-]+)\)", TEXT["README.md"])))


if __name__ == "__main__":
    unittest.main()
