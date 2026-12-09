# Scheduled runs

The daily scan runs inside one scheduled job, the `daily-autopilot` skill, which runs the scan, then the resumes, then the Friday review. It runs where Claude in Chrome reaches the user's own Chrome: a Claude in Chrome shortcut scheduled in the extension, or a scheduled task bound to a session that has Claude in Chrome tools. A fresh cloud session can't reach Chrome. Chrome has to be open at run time.

## Daily schedule
- **Default:** several times a day in the user's time zone (8 AM, 10 AM, noon, 3 PM), or the time the user says their computer is usually on.
- Each part runs once a day: the scan's Step 0 and the pipeline's Step 0 end at once if today's work is done, so extra times cost almost nothing, and a run the browser cuts short is finished by the next one.

Setup schedules it. See the setup-daily-scan skill's `references/chrome-shortcuts.md`.

## Runs tab
A tab named `Runs` in the master sheet, one row per scan or resume run that gets past its once-a-day check. Header:

| Column | Header | Value |
|---|---|---|
| A | Date | `YYYY-MM-DD`, user's local time |
| B | Time | `HH:MM`, user's local time |
| C | Type | `Scan` or `Resumes` |
| D | Result | `Success` or `Stopped: <reason>` |
| E | Jobs | Scan: rows written to All Jobs. Resumes: resumes created |
| F | Notes | Cards read, new cards, deep-scored, reposts skipped, JD unavailable, or what the user must do |

## Today is done when
For each Type, today is done when today has a row of that Type whose Result is `Success` or starts with `Stopped`. A stop (LinkedIn checkpoint, unreadable CV, missing settings) counts as done, so a blocked run isn't retried every hour. The user fixes the cause and runs the shortcut by hand.

## Long runs
A full sweep of 3 searches can read about 3,000 cards and 75 job pages, which takes a while at a human pace. If the extension ends a run early, the next scheduled run starts over. To shorten runs, lower `max_jobs_per_search` or `deep_score_n` in Settings.
