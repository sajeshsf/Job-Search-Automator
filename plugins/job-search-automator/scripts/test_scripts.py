#!/usr/bin/env python3
"""Unit tests for all committed Antigravity helper scripts (Python + Node.js)."""

import csv
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def run_cmd(cmd, stdin_text=None):
    return subprocess.run(
        cmd,
        input=stdin_text,
        text=True,
        capture_output=True,
        check=True,
    )


class SafetyGuardTest(unittest.TestCase):
    def _check(self, command_line, cwd="/tmp"):
        payload = json.dumps({"toolCall": {"name": "run_command", "args": {"CommandLine": command_line}}, "cwd": cwd})
        out = run_cmd(["node", str(SCRIPTS / "safety-guard.mjs")], stdin_text=payload).stdout
        return json.loads(out)["decision"]

    def test_denies_forbidden_gmail_and_destructive_ops(self):
        forbidden = [
            "gmail mutate send --to a@example.com --subject x --body y",
            "gmail mutate reply --message 123 --body ok",
            "gmail mutate forward 123 a@example.com",
            "gmail mutate send-draft 123",
            "gmail mutate send-with-attachment --to a@example.com --subject x --body y --file f.pdf",
            "gmail mutate trash 123",
            "gmail mutate archive 123",
            "gmail mutate delete-draft 123",
            "gmail mutate thread-modify 123 --remove INBOX",
            "gdrive mutate empty-trash --confirm",
            "gdocs mutate delete-doc abc123",
            "gsheets mutate delete-sheet abc --sheet-id 1",
            "gsheets mutate clear abc 'All jobs'!A1:AO99",
        ]
        for cmd in forbidden:
            with self.subTest(cmd=cmd):
                self.assertEqual(self._check(cmd), "deny")

    def test_allows_safe_ops(self):
        safe = [
            "gmail mutate create-draft --to a@example.com --subject x --body-file /tmp/d.txt",
            "gmail mutate add-label 123 Label_1",
            "gsheets mutate batch abc -f /tmp/ops.json",
            "gdrive readonly download 123 --out /tmp/master-cv.pdf",
        ]
        for cmd in safe:
            with self.subTest(cmd=cmd):
                self.assertEqual(self._check(cmd), "allow")

    def test_asks_on_private_file_written_into_repo(self):
        repo_cmd = "gdrive readonly download 123 --out /home/user/job-search-automator/master-cv.pdf"
        self.assertEqual(self._check(repo_cmd), "ask")


class NodeWrappersTest(unittest.TestCase):
    def test_fetch_boards_loads_v038_collector(self):
        out = json.loads(run_cmd(["node", str(SCRIPTS / "fetch-boards.mjs"), "self-test"]).stdout)
        self.assertTrue(out["ok"])
        self.assertTrue(out["collector"].endswith("references/collector.js"))

    def test_lookup_filings_loads_v038_filings(self):
        out = json.loads(run_cmd(["node", str(SCRIPTS / "lookup-filings.mjs"), "self-test"]).stdout)
        self.assertTrue(out["ok"])
        self.assertTrue(out["filings"].endswith("skills/sponsor-lookup/references/filings.js"))


class BuildDocTest(unittest.TestCase):
    def test_self_test_generates_valid_resume_and_cover_letter_docx(self):
        out = json.loads(run_cmd(["python3", str(SCRIPTS / "build_doc.py"), "self-test"]).stdout)
        self.assertTrue(out["ok"])
        self.assertGreater(out["resume_bytes"], 1000)
        self.assertGreater(out["cover_letter_bytes"], 1000)


class SheetOpsTest(unittest.TestCase):
    def _write_csv(self, path, rows):
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(rows)

    def test_unscored_updates_referrals_and_formula_guard(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            jobs_csv = td / "all_jobs.csv"
            conn_csv = td / "connections.csv"
            header = [
                "Job Ref", "Company", "Title", "Total score", "Status", "Apply type",
                "Job link", "Final Resume link", "Final CL link", "Connection", "Location",
                "Strengths", "Gaps", "Missing keywords", "Notes", "Source search",
                "Posted Date", "Found Date", "Metadata Link", "Final Resume Fit Score",
                "Final CL Fit Score", "Job ID", "Score type", "Was", "Estimate",
            ]
            rows = [
                header,
                ["", "Acme", "Data Manager", "", "Pre-score", "Resume Only", "https://example.com/1", "", "", "", "Seattle, WA", "", "", "", "", "Board", "2026-12-30", "2026-12-30 20:00", "", "", "", "1001", "Quick", "", "80"],
                ["", "Acme Bank", "Data Lead", "", "Pre-score", "Resume Only", "https://example.com/2", "", "", "", "Remote", "", "Title not a match", "", "", "Board", "2026-12-30", "2026-12-30 20:00", "", "", "", "1002", "Quick", "", "10"],
                ["", "Beta", "Director FW", "", "Applied", "Company site", "https://example.com/3", "", "", "", "Austin, TX", "", "", "", "", "Board", "2026-12-28", "2026-12-28 20:00", "", "", "", "1003", "Quick", "", "75"],
            ]
            self._write_csv(jobs_csv, rows)
            self._write_csv(conn_csv, [["Company", "Who to ask", "LinkedIn profile", "Notes"], ["Acme", "Jordan", "https://linkedin.com/in/example", ""]])

            # 1. unscored picks Pre-score (blank Gaps) + Applied Quick, skips Title not a match
            un = json.loads(run_cmd(["python3", str(SCRIPTS / "sheet_ops.py"), "unscored", "--csv", str(jobs_csv)]).stdout)
            self.assertEqual([w["jobId"] for w in un["waiting"]], ["1001", "1003"])

            # 2. mark-referrals matches exact whole company "Acme", NOT "Acme Bank"
            ref_ops = td / "ref_ops.json"
            ref = json.loads(
                run_cmd([
                    "python3", str(SCRIPTS / "sheet_ops.py"), "mark-referrals",
                    "--all-jobs", str(jobs_csv), "--connections", str(conn_csv), "--out", str(ref_ops),
                ]).stdout
            )
            self.assertEqual(ref["markedCount"], 1)
            ops = json.loads(ref_ops.read_text(encoding="utf-8"))
            self.assertEqual(len(ops), 3)  # Was, Apply type, Connection

            # 3. build-updates refuses to overwrite formula column "Total score"
            bad_upd = td / "bad.json"
            bad_upd.write_text(json.dumps([{"job_id": "1001", "fields": {"Total score": "99"}}]), encoding="utf-8")
            proc = subprocess.run(
                ["python3", str(SCRIPTS / "sheet_ops.py"), "build-updates", "--csv", str(jobs_csv), "--updates", str(bad_upd)],
                text=True, capture_output=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("formula column", proc.stderr)


class PrepareBatchesTest(unittest.TestCase):
    def test_clearance_vs_fda_clearance_and_batch_split(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            postings_csv = td / "postings.csv"
            with open(postings_csv, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["Job ID", "Saved on", "Title", "Company", "Location", "Posted", "Apply type", "State", "Criteria", "Work authorization lines", "Experience lines", "Hiring contact", "Description"])
                w.writerow(["2001", "2026-12-30", "Med FW", "MedCo", "Boston", "2026-12-29", "Company site", "open", "", "", "", "", "Experience with 5+ years experience in medical devices and FDA clearance required."])
                w.writerow(["2002", "2026-12-30", "Def FW", "DefCo", "DC", "2026-12-29", "Company site", "open", "", "", "", "", "Must be able to obtain a Secret clearance. No visa sponsorship available."])

            flags = json.loads(run_cmd(["python3", str(SCRIPTS / "prepare_batches.py"), "check-flags", "--input", str(postings_csv)]).stdout)
            self.assertEqual([x["jobId"] for x in flags["flagged"]], ["2002"])
            self.assertTrue(flags["flagged"][0]["clearance"])
            self.assertTrue(flags["flagged"][0]["auth"])

            queue_json = td / "queue.json"
            queue_json.write_text(json.dumps({"waiting": [{"jobId": "2001"}, {"jobId": "2002"}]}), encoding="utf-8")
            out_dir = td / "batches"
            split = json.loads(
                run_cmd([
                    "python3", str(SCRIPTS / "prepare_batches.py"), "split-batches",
                    "--postings", str(postings_csv), "--queue", str(queue_json),
                    "--out-dir", str(out_dir), "--batch-size", "1",
                ]).stdout
            )
            self.assertEqual(split["batchCount"], 2)
            self.assertIn("### 2002", (out_dir / "batch-02.txt").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
