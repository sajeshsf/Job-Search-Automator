# Drive layout

Every skill keeps the user's files in one folder in their My Drive:

```
Job Search Automator/
  Job Search Master            ← master sheet: Settings, Runs, Weekly, Applied (no scan rows)
  Master CV/                   ← only a CV the user uploaded as a file
  Weekly reviews/              ← one Google Doc per Friday review
  <YYYY-MM-DD>/                ← one folder per day
    <YYYY-MM-DD> Jobs          ← the day's ONE sheet: tabs "All jobs" and "Top jobs"
    <Job Ref><Company> - <Role>.pdf          ← tailored resume, formatted PDF, first `pipeline_n` (10) of Top jobs only
    <Job Ref><Company> - <Role>              ← the same resume as an editable Google Doc
    <Job Ref><Company> - <Role> - Analysis   ← recruiter analysis of the CV against the job (Google Doc)
    <Job Ref><Company> - <Role> - JD         ← the job description as posted, for interview prep (Google Doc)
    <Job Ref><Company> - <Role> - Resume Review ← the tailored resume against the job: why each line, keywords, interview Q&A (Google Doc)
```

**Top jobs tab.** Until v0.12 this tab was called `Top 10`. Rename an existing day sheet's `Top 10` tab to `Top jobs` the first time a run writes to it, and accept either name when reading older days' sheets.

**One sheet per day.** However many runs happen in a day, they all use the same `<YYYY-MM-DD> Jobs` sheet. Before creating it, look for it in the day's folder (and for the folder in `Job Search Automator/`); create it only if it isn't there. Never create a second sheet, a `(v2)` copy or another file for the same day.

**The master sheet stays small.** It holds settings, the run log, the weekly summary and the jobs the user applied to. Never write scanned jobs to it. An older `All Jobs` tab from v0.8 or earlier is left as it is: never write to it, never delete it.

Create any folder or file that is missing. Never delete or overwrite the user's files. Only a resume name that already exists gets ` (v2)`, ` (v3)` and so on.

## Job Ref
A job gets a **Job Ref** the first time it enters the day's top list, and keeps it for good, even if it later drops out:

`DDMMYYYYHHMMxx_`

- `DDMMYYYYHHMM` is the start time of the run in which the job entered the top list, in the user's time zone.
- `xx` is its rank in the top list at that moment, two digits: `01` is the best match (up to `25` with the default `top_n`).
- The underscore is part of the ref, so it can lead a file name.

Example: a job that entered at rank 3 in a run that started 8 December 2026 at 11:43 is `08122026114303_`, and its resume is `08122026114303_Acme - Head of Firmware`.

Write the Job Ref in the job's `All jobs` row, in the `Top jobs` tab, and at the start of the resume, analysis, Resume Review and JD file names, so they can all be matched by searching for it.

## Master sheet tabs
- **Settings:** see `config.md`.
- **Runs:** one row per scan and per resume run (see the scan skill's `references/scheduled-runs.md`).
- **Weekly:** one row per Friday review.
- **Applied:** the jobs the user applied to (see the scan skill's `references/sheet-and-notification.md`), kept current from Gmail by the inbox-sweep skill.
