#!/usr/bin/env python3
"""Job Search Automator — Header-Aware Google Sheets Operations Helper (v0.38+).

Supports the v0.38 four-sheet layout (`Jobs`, `Networking`, `Companies of Interest`,
`Config`) as well as pre-v0.38 sheets (`Job Search Master`, `Job Postings`,
`Network Tracker`). Always looks up columns by row-1 header name (never hardcoded
column letters), refuses to overwrite formula columns (`Total score`, `Score
breakdown`), and never emits unsafe `copyPaste`, `repeatCell`, or `sortSpecs`.

Subcommands:
  unscored       List waiting `Pre-score` (or legacy `Unscored`) rows with blank Gaps
                 plus applied rows still at `Score type == Quick`.
  build-updates  Build (and optionally apply) a `gsheets mutate batch` JSON file from
                 row updates keyed by `job_id` or `job_link` and column header names.
  mark-referrals Implement `references/referrals.md`: match open `All jobs` rows to
                 `Networking -> Connections` by whole company name and emit batch ops.
  append-tsv     Safely append TSV rows in chunks via `gsheets mutate batch`.
  audit          Summarize status counts and missing links/scores on an `All jobs` CSV.
"""

import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

FORMULA_COLUMNS = {"total score", "score breakdown"}
OPEN_STATUSES = {"pre-score", "pending", "resume-ready", "unscored", "new", "resume ready"}
APPLIED_STATUSES = {"applied", "shortlisted", "rejected", "received", "assessment", "interview", "offer"}
RAW_COLUMNS = {"job ref", "job id", "posted date", "posted", "found date", "found", "applied date", "next follow-up", "expired on", "checked"}


def col_letter(idx_zero_based):
    n = idx_zero_based + 1
    out = []
    while n > 0:
        n, rem = divmod(n - 1, 26)
        out.append(chr(ord("A") + rem))
    return "".join(reversed(out))


def norm_url(url):
    return (url or "").strip().rstrip("/").lower()


def norm_company(name):
    return (name or "").strip().lower()


def read_csv_rows(csv_path):
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        return [], {}
    header = [h.strip() for h in rows[0]]
    col_map = {h.lower(): i for i, h in enumerate(header) if h}
    return rows, col_map


def cell(row, col_map, *names):
    for name in names:
        i = col_map.get(name.lower())
        if i is not None and i < len(row):
            return row[i].strip()
    return ""


def export_tab(sheet_id, tab, scratch_dir):
    Path(scratch_dir).mkdir(parents=True, exist_ok=True)
    out_csv = Path(scratch_dir) / f"jsa-{tab.lower().replace(' ', '-')}-{os.getpid()}.csv"
    subprocess.run(
        ["gsheets", "readonly", "export", sheet_id, str(out_csv), "--format", "csv", "--sheet", tab],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return out_csv


def apply_batch_ops(sheet_id, ops, scratch_dir):
    if not ops:
        return {"applied": 0}
    validate_ops(ops)
    Path(scratch_dir).mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".json", dir=scratch_dir, delete=False, encoding="utf-8") as tf:
        json.dump(ops, tf)
        ops_path = tf.name
    try:
        subprocess.run(
            ["gsheets", "mutate", "batch", sheet_id, "-f", ops_path],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
    finally:
        try:
            os.unlink(ops_path)
        except OSError:
            pass
    return {"applied": len(ops)}


def validate_ops(ops):
    if not isinstance(ops, list):
        raise ValueError("ops must be a JSON list")
    allowed = {"read", "write", "append"}
    for idx, op in enumerate(ops):
        if not isinstance(op, dict) or op.get("op") not in allowed:
            raise ValueError(f"op[{idx}] has forbidden or unknown op: {op}")
        if "values" in op:
            raise ValueError(f"op[{idx}] uses 'values' instead of 'data'")
        if op["op"] in ("write", "append") and not isinstance(op.get("data"), list):
            raise ValueError(f"op[{idx}] requires a 2D list in 'data'")


def cmd_unscored(args):
    csv_path = Path(args.csv) if args.csv else export_tab(args.sheet_id, args.tab, args.scratch)
    rows, cm = read_csv_rows(csv_path)
    waiting = []
    for r_num, row in enumerate(rows[1:], start=2):
        status = cell(row, cm, "Status")
        gaps = cell(row, cm, "Gaps")
        score_type = cell(row, cm, "Score type")
        s_low = status.lower()
        is_waiting = s_low in ("pre-score", "unscored") and not gaps
        is_applied_quick = s_low in APPLIED_STATUSES and score_type.lower() == "quick"
        if not (is_waiting or is_applied_quick):
            continue
        est_raw = cell(row, cm, "Estimate")
        try:
            est = float(est_raw) if est_raw else 0
        except ValueError:
            est = 0
        waiting.append(
            {
                "rowNumber": r_num,
                "jobId": cell(row, cm, "Job ID"),
                "status": status,
                "priorityApplied": is_applied_quick,
                "company": cell(row, cm, "Company"),
                "title": cell(row, cm, "Title"),
                "location": cell(row, cm, "Location"),
                "posted": cell(row, cm, "Posted Date", "Posted"),
                "link": cell(row, cm, "Job link"),
                "source": cell(row, cm, "Source search"),
                "found": cell(row, cm, "Found Date", "Found"),
                "estimate": est,
            }
        )
    res = {
        "ok": True,
        "csvPath": str(csv_path),
        "totalRows": max(0, len(rows) - 1),
        "waitingCount": len(waiting),
        "waiting": waiting,
    }
    if args.out:
        Path(args.out).write_text(json.dumps(res, indent=2), encoding="utf-8")
        print(json.dumps({"ok": True, "totalRows": res["totalRows"], "waitingCount": res["waitingCount"], "out": args.out}))
    else:
        print(json.dumps(res, indent=2))


def cmd_build_updates(args):
    rows, cm = read_csv_rows(args.csv)
    updates = json.loads(Path(args.updates).read_text(encoding="utf-8"))
    by_id = {}
    by_url = {}
    for r_num, row in enumerate(rows[1:], start=2):
        jid = cell(row, cm, "Job ID")
        url = norm_url(cell(row, cm, "Job link"))
        if jid:
            by_id[jid] = r_num
        if url:
            by_url[url] = r_num

    tab_ref = f"'{args.tab}'" if " " in args.tab else args.tab
    ops = []
    unmatched = []
    for item in updates:
        jid = str(item.get("job_id") or "").strip()
        url = norm_url(item.get("job_link") or "")
        row_num = by_id.get(jid) if jid else None
        if row_num is None and url:
            row_num = by_url.get(url)
        if row_num is None:
            unmatched.append({"job_id": jid, "job_link": url})
            continue
        fields = item.get("fields", {})
        for col_name, val in fields.items():
            key = col_name.strip().lower()
            if key in FORMULA_COLUMNS:
                raise ValueError(f"Refusing to overwrite formula column: {col_name}")
            col_idx = cm.get(key)
            if col_idx is None:
                raise ValueError(f"Column header not found in '{args.tab}': {col_name}")
            op = {
                "op": "write",
                "range": f"{tab_ref}!{col_letter(col_idx)}{row_num}",
                "data": [[val]],
            }
            if key in RAW_COLUMNS:
                op["value_input"] = "RAW"
            ops.append(op)

    validate_ops(ops)
    if args.out:
        Path(args.out).write_text(json.dumps(ops, indent=2), encoding="utf-8")
    applied = apply_batch_ops(args.apply, ops, args.scratch) if args.apply else None
    print(json.dumps({"ok": True, "opsCount": len(ops), "unmatched": unmatched, "applied": applied}))


def cmd_mark_referrals(args):
    """Implements `references/referrals.md`: whole-company matching on open rows."""
    job_rows, jcm = read_csv_rows(args.all_jobs)
    conn_rows, ccm = read_csv_rows(args.connections)

    connections = {}
    for row in conn_rows[1:]:
        co = norm_company(cell(row, ccm, "Company"))
        if not co:
            continue
        profile = cell(row, ccm, "LinkedIn profile")
        who = cell(row, ccm, "Who to ask")
        connections[co] = profile or who

    for required in ("Company", "Status", "Apply type", "Was", "Connection", "Gaps"):
        if required.lower() not in jcm:
            raise ValueError(f"Required v0.38 column missing from All jobs: {required}")

    tab_ref = f"'{args.tab}'" if " " in args.tab else args.tab
    c_apply = col_letter(jcm["apply type"])
    c_was = col_letter(jcm["was"])
    c_conn = col_letter(jcm["connection"])

    ops = []
    marked = []
    for r_num, row in enumerate(job_rows[1:], start=2):
        status = cell(row, jcm, "Status").lower()
        if status not in ("pre-score", "pending", "resume-ready"):
            continue
        gaps = cell(row, jcm, "Gaps")
        if "title not a match" in gaps.lower():
            continue
        apply_type = cell(row, jcm, "Apply type")
        if apply_type.lower() == "referral":
            continue
        co_raw = cell(row, jcm, "Company")
        co_key = norm_company(co_raw)
        if co_key not in connections:
            continue

        if apply_type:
            ops.append({"op": "write", "range": f"{tab_ref}!{c_was}{r_num}", "data": [[apply_type]]})
        ops.append({"op": "write", "range": f"{tab_ref}!{c_apply}{r_num}", "data": [["Referral"]]})
        existing_conn = cell(row, jcm, "Connection")
        if not existing_conn and connections[co_key]:
            ops.append({"op": "write", "range": f"{tab_ref}!{c_conn}{r_num}", "data": [[connections[co_key]]]})
        marked.append({"rowNumber": r_num, "company": co_raw, "title": cell(row, jcm, "Title"), "prevApplyType": apply_type})

    validate_ops(ops)
    if args.out:
        Path(args.out).write_text(json.dumps(ops, indent=2), encoding="utf-8")
    applied = apply_batch_ops(args.apply, ops, args.scratch) if args.apply else None
    print(json.dumps({"ok": True, "markedCount": len(marked), "opsCount": len(ops), "marked": marked, "applied": applied}))


def cmd_append_tsv(args):
    raw = Path(args.tsv).read_text(encoding="utf-8").strip()
    if not raw:
        print(json.dumps({"ok": True, "appended": 0, "batches": 0}))
        return
    rows = [line.split("\t") for line in raw.split("\n") if line]
    tab_ref = f"'{args.tab}'" if " " in args.tab else args.tab
    batches = 0
    for i in range(0, len(rows), args.batch_size):
        chunk = rows[i : i + args.batch_size]
        ops = [{"op": "append", "range": f"{tab_ref}!A1", "data": chunk, "value_input": args.value_input}]
        apply_batch_ops(args.sheet_id, ops, args.scratch)
        batches += 1
    print(json.dumps({"ok": True, "appended": len(rows), "batches": batches, "tab": args.tab}))


def cmd_audit(args):
    rows, cm = read_csv_rows(args.csv)
    statuses = Counter()
    apply_types = Counter()
    missing_apply_open = 0
    resume_ready_missing_metadata = 0
    for row in rows[1:]:
        st = cell(row, cm, "Status") or "(blank)"
        statuses[st] += 1
        at = cell(row, cm, "Apply type") or "(blank)"
        apply_types[at] += 1
        if st.lower() in ("pending", "resume-ready") and at == "(blank)":
            missing_apply_open += 1
        if st.lower() == "resume-ready" and not cell(row, cm, "Metadata Link", "Analysis Link"):
            resume_ready_missing_metadata += 1
    print(
        json.dumps(
            {
                "ok": True,
                "totalRows": max(0, len(rows) - 1),
                "statuses": dict(statuses),
                "applyTypes": dict(apply_types),
                "openMissingApplyType": missing_apply_open,
                "resumeReadyMissingMetadata": resume_ready_missing_metadata,
            },
            indent=2,
        )
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd")

    p_un = sub.add_parser("unscored")
    p_un.add_argument("--csv", help="Path to exported All jobs CSV")
    p_un.add_argument("--sheet-id", help="Google Spreadsheet ID (exports All jobs if --csv omitted)")
    p_un.add_argument("--tab", default="All jobs")
    p_un.add_argument("--scratch", default=tempfile.gettempdir())
    p_un.add_argument("--out", help="Write full JSON output to file")

    p_up = sub.add_parser("build-updates")
    p_up.add_argument("--csv", required=True)
    p_up.add_argument("--updates", required=True, help="JSON list of {job_id?, job_link?, fields: {...}}")
    p_up.add_argument("--tab", default="All jobs")
    p_up.add_argument("--out", help="Write gsheets batch ops JSON to file")
    p_up.add_argument("--apply", help="Optional Spreadsheet ID to apply ops via gsheets mutate batch")
    p_up.add_argument("--scratch", default=tempfile.gettempdir())

    p_ref = sub.add_parser("mark-referrals")
    p_ref.add_argument("--all-jobs", required=True, help="Exported All jobs CSV")
    p_ref.add_argument("--connections", required=True, help="Exported Networking -> Connections CSV")
    p_ref.add_argument("--tab", default="All jobs")
    p_ref.add_argument("--out", help="Write gsheets batch ops JSON to file")
    p_ref.add_argument("--apply", help="Optional Spreadsheet ID to apply ops via gsheets mutate batch")
    p_ref.add_argument("--scratch", default=tempfile.gettempdir())

    p_ap = sub.add_parser("append-tsv")
    p_ap.add_argument("--sheet-id", required=True)
    p_ap.add_argument("--tab", required=True)
    p_ap.add_argument("--tsv", required=True)
    p_ap.add_argument("--value-input", default="RAW", choices=["RAW", "USER_ENTERED"])
    p_ap.add_argument("--batch-size", type=int, default=150)
    p_ap.add_argument("--scratch", default=tempfile.gettempdir())

    p_au = sub.add_parser("audit")
    p_au.add_argument("--csv", required=True)

    args = parser.parse_args()
    if args.cmd == "unscored":
        if not args.csv and not args.sheet_id:
            p_un.error("Provide --csv or --sheet-id")
        cmd_unscored(args)
    elif args.cmd == "build-updates":
        cmd_build_updates(args)
    elif args.cmd == "mark-referrals":
        cmd_mark_referrals(args)
    elif args.cmd == "append-tsv":
        cmd_append_tsv(args)
    elif args.cmd == "audit":
        cmd_audit(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
