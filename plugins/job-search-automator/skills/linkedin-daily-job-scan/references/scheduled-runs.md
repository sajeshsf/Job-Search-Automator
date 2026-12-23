# Scheduled runs

The daily scan runs inside one scheduled job, the `daily-autopilot` skill, which runs the search, then the scoring (`score-jobs`), the contacts, the resumes, the inbox sweep and the Friday review. It runs where Claude in Chrome reaches the user's own Chrome: a Claude in Chrome shortcut scheduled in the extension, or a scheduled task bound to a session that has Claude in Chrome tools. A fresh cloud session can't reach Chrome. Chrome has to be open at run time.

## Daily schedule
- **Default:** once a day at a fixed time in the user's time zone: the time they say their computer is usually on, or noon.
- **Search and record come first.** Analysis follows only when fewer than `pipeline_n` jobs are ready to apply to, then resumes for the first `pipeline_n` rows of `Top jobs`. Between runs, each application the user reports starts the same check without a search (Refill in the `daily-autopilot` skill).
- Every run adds that run's new jobs to the master `All jobs` tab and the `Top jobs` view updates by itself, so later runs catch jobs posted during the day. Later runs are short, because the searches ask only for newer jobs, and a run the browser cuts short is finished by the next one.

Setup schedules it. See the setup-daily-scan skill's `references/chrome-shortcuts.md`.

## Runs tab
A tab named `Runs` in the master sheet, one row per scan or resume run that gets past its once-a-day check. Header:

| Column | Header | Value |
|---|---|---|
| A | Date | `YYYY-MM-DD`, user's local time |
| B | Time | `HH:MM`, user's local time |
| C | Type | `Scan`, `Score`, `Contacts`, `Resumes`, `Inbox`, `Network`, `Archive` or `Migration`. Before v0.21.0 a `Scan` row covered the scoring too |
| D | Result | `Success` or `Stopped: <reason>` |
| E | Jobs | Scan: rows added to the master `All jobs` tab. Score: jobs read and scored. Resumes: resumes created. Inbox: applied rows updated or added |
| F | Notes | Scan: searches run, cards read, reposts skipped. Score: jobs ready, or `analysis not needed`, jobs left to score, dealbreakers, JD unavailable, postings closed. Or what the user must do |

## Which runs repeat
- **Scan:** runs every time it's triggered. Each run adds only jobs not yet in the master `All jobs` tab. If today already has a `Scan` row starting with `Stopped` for a LinkedIn checkpoint, end at once: the user must clear it in Chrome first, and runs it by hand after that.
- **Score:** starts after every scan and in every refill. It scores the most promising unscored jobs, from any run in the last 7 days, only when fewer than `pipeline_n` jobs are ready. It also checks which listed postings closed and gives Job Refs to new jobs in `Top jobs`.
- **Resumes:** runs after every successful scoring, for jobs in the first `pipeline_n` rows of `Top jobs` whose resume or documents are missing. With nothing to do, it ends without a Runs row.
- **Inbox:** every run, after the resumes, unless `inbox_sweep` is `off`. It reads only mail since the last `Inbox` row, so repeat runs are quick.
- **Review:** once a week, on Friday.

## Long runs
The collector moves all the searches forward together, with at most `parallel_searches` requests open at once (see `fast-collector.md`): about 1.5 seconds per 10 cards, so a full budget of 250 requests (2,500 cards) takes about 7 minutes. Only the first run of a new search reads its whole period; after that a run asks for jobs posted since the last one.

Each part saves its work before the next one starts: the search lists every new job in the sheet, and the scoring works from that list. If a run is cut short, the next one carries on from the sheet. To shorten runs, lower `max_linkedin_requests`, `min_cards_per_day` or `deep_score_n` in Settings.
