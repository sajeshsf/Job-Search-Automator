"""The job record must name exactly the columns the sheet has, and only known skills."""
import re
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugins/job-search-automator"
RECORD = (PLUGIN / "references/job-record.md").read_text(encoding="utf-8")
LAYOUT = (PLUGIN / "skills/linkedin-daily-job-scan/references/sheet-and-notification.md").read_text(encoding="utf-8")
STATUSES = ["Pre-score", "Pending", "Resume-Ready", "Applied", "Shortlisted", "Rejected", "Deal-breaker", "Expired"]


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


if __name__ == "__main__":
    unittest.main()
