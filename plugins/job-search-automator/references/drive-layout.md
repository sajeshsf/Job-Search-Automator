# Drive layout

Every skill keeps the user's files in one folder in their My Drive:

```
Job Search Automator/
  Job Search Master            ← master sheet: Settings, All Jobs, Runs, Weekly
  Master CV/                   ← only a CV the user uploaded as a file
  Weekly reviews/              ← one Google Doc per Friday review
  <YYYY-MM-DD>/                ← one folder per daily scan
    <YYYY-MM-DD> Tracker       ← that day's ranked list (Google Sheet)
    <Job Ref>_<Company> - <Role>   ← tailored resume (Google Doc), top jobs only
```

Create any folder or file that is missing. Never delete or overwrite the user's files. If a name already exists, add ` (v2)`, ` (v3)` and so on.

## Job Ref
Each job in a day's ranked list gets a **Job Ref** after ranking:

`DDMMYYYYHHMMxx_`

- `DDMMYYYYHHMM` is the date and time the scan started, in the user's time zone.
- `xx` is the job's rank that day, two digits: `01` is the best match.
- The underscore is part of the ref, so it can lead a file name.

Example: the 3rd-ranked job from a scan that started 8 December 2026 at 08:00 is `08122026080003_`, and its resume is `08122026080003_Acme - Head of Firmware`.

Write the Job Ref in the master sheet's All Jobs row (column P), in the day's Tracker, and at the start of the resume's file name, so all three can be matched by searching for it.

## Master sheet tabs
- **Settings:** see `config.md`.
- **All Jobs:** every deep-scored job ever, one row each (columns in the scan skill's `references/sheet-and-notification.md`).
- **Runs:** one row per scan and per resume run (see the scan skill's `references/scheduled-runs.md`).
- **Weekly:** one row per Friday review.
