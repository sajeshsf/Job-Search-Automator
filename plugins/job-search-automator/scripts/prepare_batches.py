#!/usr/bin/env python3
"""Job Search Automator — Dealbreaker Flag Scanner & Scoring Batch Splitter (v0.38+).

Implements `references/dealbreakers.md` flag extraction (work authorization, ITAR,
export control, and strict security clearance excluding safety/FDA/mechanical
clearances) and splits saved postings (`Config -> Postings` CSV or JSON) into
25-job batch files (`### <job ID>`) for parallel `job-scorer` subagents.

Usage:
  python3 prepare_batches.py check-flags --input <postings.csv|json> [--out <flags.json>]
  python3 prepare_batches.py split-batches --postings <postings.csv|json> --queue <unscored.json> --out-dir <dir> [--batch-size 25]
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

AUTH_RE = re.compile(
    r"(?:"
    r"no\s+(?:visa\s+)?sponsor|unable\s+to\s+sponsor|not\s+(?:offer|provide|able\s+to)\s+(?:visa\s+)?sponsor|"
    r"without\s+(?:requiring\s+)?(?:visa\s+)?sponsor|sponsorship\s+(?:is\s+)?not\s+available|"
    r"h-?1b|u\.?s\.?\s*citizen(?:ship)?|u\.?s\.?\s*person|itar|\bear\b.*export|export\s+control|"
    r"permanent\s+resident|green\s+card|visa\s+sponsorship"
    r")",
    re.I,
)

CLEARANCE_RE = re.compile(
    r"(?:"
    r"security\s+clearance|active\s+(?:secret|top\s+secret|ts/sci|dod|doe|q|l)\s+clearance|"
    r"(?:secret|top\s+secret|ts/sci)\s+clearance|"
    r"(?:must\s+be\s+able\s+to\s+obtain|ability\s+to\s+obtain|eligible\s+to\s+obtain|eligible\s+for)[^.\n]{0,40}clearance|"
    r"government\s+(?:background|suitability)\s+(?:check|investigation|clearance)|public\s+trust\s+clearance"
    r")",
    re.I,
)

NON_SECURITY_CLEARANCE_RE = re.compile(
    r"\b(?:safety|fda|mechanical|ground|overhead|thermal|electrical|creepage|pcb)\s+clearance\b",
    re.I,
)

YEARS_RE = re.compile(
    r"\b\d{1,2}\+?\s*(?:to|-|–)?\s*(?:\d{1,2}\+?)?\s*years?\s+(?:of\s+)?(?:relevant\s+|professional\s+|industry\s+|hands-on\s+)?experience\b",
    re.I,
)


def split_sentences(text):
    normalized = (text or "").replace(" ¶ ", "\n").replace("\r\n", "\n")
    parts = []
    for line in normalized.split("\n"):
        line = line.strip()
        if not line:
            continue
        for seg in re.split(r"(?<=[.!?])\s+", line):
            seg = seg.strip()
            if seg:
                parts.append(seg)
    return parts


def extract_flags(text):
    auth_lines = []
    clearance_lines = []
    years_lines = []
    for seg in split_sentences(text):
        clipped = seg[:260]
        if AUTH_RE.search(seg):
            auth_lines.append(clipped)
        if CLEARANCE_RE.search(seg) and not NON_SECURITY_CLEARANCE_RE.search(seg):
            clearance_lines.append(clipped)
        if YEARS_RE.search(seg):
            years_lines.append(clipped)
    return {
        "auth": list(dict.fromkeys(auth_lines))[:10],
        "clearance": list(dict.fromkeys(clearance_lines))[:10],
        "years": list(dict.fromkeys(years_lines))[:8],
    }


def load_postings(path):
    p = Path(path)
    if p.suffix.lower() == ".json":
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return data
        return {str(item.get("jobId") or item.get("id") or ""): item for item in data}

    with open(p, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        return {}
    header = [h.strip().lower() for h in rows[0]]
    cm = {h: i for i, h in enumerate(header) if h}

    def get(row, *names):
        for n in names:
            i = cm.get(n.lower())
            if i is not None and i < len(row):
                return row[i].strip()
        return ""

    out = {}
    for row in rows[1:]:
        jid = get(row, "Job ID", "id")
        if not jid:
            continue
        desc = get(row, "Description", "text", "full").replace(" ¶ ", "\n")
        out[jid] = {
            "jobId": jid,
            "title": get(row, "Title"),
            "company": get(row, "Company"),
            "location": get(row, "Location"),
            "posted": get(row, "Posted"),
            "apply": get(row, "Apply type"),
            "state": get(row, "State") or "open",
            "criteria": get(row, "Criteria"),
            "flags_col": get(row, "Work authorization lines"),
            "years_col": get(row, "Experience lines"),
            "description": desc,
        }
    return out


def cmd_check_flags(args):
    postings = load_postings(args.input)
    results = []
    for jid, item in postings.items():
        text = item.get("description") or item.get("text") or ""
        found = extract_flags(text)
        if found["auth"] or found["clearance"]:
            results.append(
                {
                    "jobId": jid,
                    "company": item.get("company", ""),
                    "title": item.get("title", ""),
                    "auth": found["auth"],
                    "clearance": found["clearance"],
                }
            )
    payload = {"ok": True, "totalPostings": len(postings), "flaggedCount": len(results), "flagged": results}
    if args.out:
        Path(args.out).write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(json.dumps({"ok": True, "totalPostings": payload["totalPostings"], "flaggedCount": payload["flaggedCount"], "out": args.out}))
    else:
        print(json.dumps(payload, indent=2))


def cmd_split_batches(args):
    postings = load_postings(args.postings)
    q_data = json.loads(Path(args.queue).read_text(encoding="utf-8"))
    queue = q_data.get("waiting", q_data) if isinstance(q_data, dict) else q_data

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    ready = []
    missing_postings = []
    closed_postings = []

    for item in queue:
        jid = str(item.get("jobId") or item.get("job_id") or "").strip()
        if not jid or jid not in postings:
            missing_postings.append(jid)
            continue
        p = postings[jid]
        if str(p.get("state", "open")).lower() == "closed":
            closed_postings.append(jid)
            continue
        desc = p.get("description") or p.get("text") or ""
        scanned = extract_flags(desc)
        flags_all = list(dict.fromkeys(scanned["auth"] + scanned["clearance"]))
        if p.get("flags_col"):
            flags_all = list(dict.fromkeys([p["flags_col"]] + flags_all))
        years_all = scanned["years"] or ([p["years_col"]] if p.get("years_col") else [])
        block = "\n".join(
            [
                f"### {jid}",
                f"company: {p.get('company') or item.get('company', '')}",
                f"title: {p.get('title') or item.get('title', '')}",
                f"location: {p.get('location') or item.get('location', '')}",
                f"criteria: {p.get('criteria', '')}",
                f"state: {p.get('state', 'open')}",
                f"apply: {p.get('apply', '') or 'unknown'}",
                f"flags: {' || '.join(flags_all) if flags_all else 'none'}",
                f"years: {' || '.join(years_all) if years_all else 'none'}",
                desc[: args.max_chars],
            ]
        )
        ready.append((jid, block))

    batch_files = []
    for i in range(0, len(ready), args.batch_size):
        chunk = ready[i : i + args.batch_size]
        b_path = out_dir / f"batch-{len(batch_files) + 1:02d}.txt"
        b_path.write_text("\n\n".join(b for _, b in chunk) + "\n", encoding="utf-8")
        batch_files.append({"file": str(b_path), "count": len(chunk), "jobIds": [j for j, _ in chunk]})

    print(
        json.dumps(
            {
                "ok": True,
                "readyCount": len(ready),
                "batchCount": len(batch_files),
                "missingPostingsCount": len(missing_postings),
                "closedPostingsCount": len(closed_postings),
                "batches": batch_files,
            },
            indent=2,
        )
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd")

    p_f = sub.add_parser("check-flags")
    p_f.add_argument("--input", required=True)
    p_f.add_argument("--out")

    p_s = sub.add_parser("split-batches")
    p_s.add_argument("--postings", required=True)
    p_s.add_argument("--queue", required=True)
    p_s.add_argument("--out-dir", required=True)
    p_s.add_argument("--batch-size", type=int, default=25)
    p_s.add_argument("--max-chars", type=int, default=4500)

    args = parser.parse_args()
    if args.cmd == "check-flags":
        cmd_check_flags(args)
    elif args.cmd == "split-batches":
        cmd_split_batches(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
