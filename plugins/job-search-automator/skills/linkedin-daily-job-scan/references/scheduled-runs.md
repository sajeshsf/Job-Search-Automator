# Scheduled runs

The daily scan runs inside one scheduled job, the `daily-autopilot` skill, which runs the scan, then the resumes, then the inbox sweep, then the Friday review. It runs where Claude in Chrome reaches the user's own Chrome: a Claude in Chrome shortcut scheduled in the extension, or a scheduled task bound to a session that has Claude in Chrome tools. A fresh cloud session can't reach Chrome. Chrome has to be open at run time.

## Daily schedule
- **Default:** several times a day in the user's time zone (8 AM, 10 AM, noon, 3 PM), or the time the user says their computer is usually on.
- Every run adds that run's new jobs to the master `All jobs` tab and the `Top jobs` view updates by itself, so later runs catch jobs posted during the day. Later runs are short, because jobs already scored are skipped, and a run the browser cuts short is finished by the next one.

Setup schedules it. See the setup-daily-scan skill's `references/chrome-shortcuts.md`.

## Runs tab
A tab named `Runs` in the master sheet, one row per scan or resume run that gets past its once-a-day check. Header:

| Column | Header | Value |
|---|---|---|
| A | Date | `YYYY-MM-DD`, user's local time |
| B | Time | `HH:MM`, user's local time |
| C | Type | `Scan`, `Resumes`, `Inbox`, `Archive` or `Migration` |
| D | Result | `Success` or `Stopped: <reason>` |
| E | Jobs | Scan: rows added to the master `All jobs` tab. Resumes: resumes created. Inbox: applied rows updated or added |
| F | Notes | Cards read, new cards, deep-scored, reposts skipped, JD unavailable, or what the user must do |

## Which runs repeat
- **Scan:** runs every time it's triggered. Each run adds only jobs not yet in the master `All jobs` tab, checks which listed postings closed, and gives Job Refs to new jobs in the `Top jobs` view. If today already has a `Scan` row starting with `Stopped` for a LinkedIn checkpoint, end at once: the user must clear it in Chrome first, and runs it by hand after that.
- **Resumes:** runs after every successful scan, for jobs in the first `pipeline_n` rows of `Top jobs` that have no resume yet. With nothing to do, it ends without a Runs row.
- **Inbox:** every run, after the resumes, unless `inbox_sweep` is `off`. It reads only mail since the last `Inbox` row, so repeat runs are quick.
- **Review:** once a week, on Friday.

## Long runs
The collector sweeps `parallel_searches` searches at once (see `fast-collector.md`): 6 searches at 1,000 cards each take about 15 to 25 minutes, plus a few minutes for 75 JDs. Later runs of the day are much shorter, because they stop at cards already swept. If the extension ends a run early, the rows already written stay, and the next scheduled run skips those jobs and carries on. To shorten runs, lower `max_jobs_per_search` or `deep_score_n` in Settings.
