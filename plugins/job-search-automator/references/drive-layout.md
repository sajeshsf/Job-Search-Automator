# Drive layout

Every skill keeps the user's files in one folder in their My Drive:

```
Job Search Automator/
  Job Search Master            ← master sheet: Settings, Runs, Weekly, Jobs, Top jobs, Applied, Expired
  Master CV/                   ← only a CV the user uploaded as a file
  Weekly reviews/              ← one Google Doc per Friday review
  <YYYY-MM-DD>/                ← one folder per day a job entered Top jobs (the date in its Job Ref)
    <Job Ref><Company> - <Role>.pdf          ← tailored resume, formatted PDF, first `pipeline_n` (10) of Top jobs only
    <Job Ref><Company> - <Role>              ← the same resume as an editable Google Doc
    <Job Ref><Company> - <Role> - Analysis   ← recruiter analysis of the CV against the job (Google Doc)
    <Job Ref><Company> - <Role> - JD         ← the job description as posted, for interview prep (Google Doc)
    <Job Ref><Company> - <Role> - Resume Review ← the tailored resume against the job: why each line, keywords, interview Q&A (Google Doc)
```

**One master sheet for every job (since v0.15.0).** Every deep-scored job goes into the master sheet's `Jobs` tab, one row per job for good. `Top jobs` is rebuilt from it on every run, so a job the user hasn't applied to yet stays in the list on later days for as long as it ranks high enough and its posting is open. `Applied` and `Expired` hold the jobs that left the list for those reasons. Day folders hold only the per-job files; there is no day sheet any more. Use the sheet's own filter views or sorting to look at the tabs: never write a second copy of a tab.

**Older day sheets.** Before v0.15.0 each day folder had a `<YYYY-MM-DD> Jobs` sheet (tabs `All jobs` and `Top 10` or `Top jobs`). If the master sheet has no `Jobs` tab yet, move them in once as `migration-v0.15.md` describes. After that, read the old day sheets only for weeks before the move, never write to them and never delete them. An even older `All Jobs` tab in the master sheet (v0.8 or earlier) is left as it is: never write to it, never delete it. That is why the new tab is called `Jobs`: Sheets tab names ignore case, so `All jobs` would clash with it.

**Day folders.** A job's files go in the folder for the date in its Job Ref, whichever later day its resume is made. Look for the folder before creating it; never make a second folder for a date.

Create any folder or file that is missing. Never delete or overwrite the user's files. Only a resume name that already exists gets ` (v2)`, ` (v3)` and so on.

## Job Ref
A job gets a **Job Ref** the first time it enters `Top jobs`, and keeps it for good, even if it later drops out:

`DDMMYYYYHHMMxx_`

- `DDMMYYYYHHMM` is the start time of the run in which the job entered `Top jobs`, in the user's time zone.
- `xx` is its rank in `Top jobs` at that moment, two digits: `01` is the best match (up to `25` with the default `top_n`).
- The underscore is part of the ref, so it can lead a file name.

Example: a job that entered at rank 3 in a run that started 8 December 2026 at 11:43 is `08122026114303_`, and its resume is `08122026114303_Acme - Head of Firmware`.

Write the Job Ref in the job's `Jobs` row, in the `Top jobs` tab, and at the start of the resume, analysis, Resume Review and JD file names, so they can all be matched by searching for it.

## Master sheet tabs
- **Settings:** see `config.md`.
- **Runs:** one row per scan, resume, inbox and expiry run (see the scan skill's `references/scheduled-runs.md`).
- **Weekly:** one row per Friday review.
- **Jobs:** every deep-scored job, one row each, with its State (`Open`, `Applied`, `Expired`, `Dealbreaker`).
- **Top jobs:** the best `top_n` open jobs from `Jobs`, rebuilt every run. The user marks applications here.
- **Applied:** the jobs the user applied to, kept current from Gmail by the inbox-sweep skill.
- **Expired:** jobs whose posting closed or disappeared before the user applied, and closed postings of applied jobs.

Columns and rules for all four job tabs: the scan skill's `references/sheet-and-notification.md`.
