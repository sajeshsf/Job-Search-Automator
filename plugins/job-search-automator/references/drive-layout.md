# Drive layout

Every skill keeps the user's files in one folder in their My Drive:

```
Job Search Automator/
  Jobs                         ← master sheet: Top jobs, Applied, Expired, All jobs, Sponsors, Scoring
  Networking                   ← people at companies applied to, recruiters, connections
  Companies of Interest        ← employers whose openings are looked up first, edited by the user
  Config                       ← Settings, Runs, Progress, Weekly, and Postings (the full text of every posting read)
  Job Search Archive <YYYY>    ← old Quick, closed and rejected rows moved out of All jobs
  Master CV/                   ← only a CV the user uploaded as a file
  <YYYY>-W<ww> (<Mon d>-<d>)/  ← one folder per ISO week (Monday to Sunday), such as `2026-W51 (Dec 14-20)`
    Weekly job search review – <YYYY-MM-DD>  ← that week's Friday review (Google Doc)
    <YYYY-MM-DD>/              ← one folder per day a job entered Top jobs (the date in its Job Ref)
      <Job Ref><Company> - <Role>.pdf          ← tailored resume, formatted PDF, first `pipeline_n` (10) of Top jobs only
      <Job Ref><Company> - <Role>              ← the same resume as an editable Google Doc
      <Job Ref><Company> - <Role> - Cover letter(.pdf) ← cover letter, PDF and Google Doc, only for `Resume+CL` jobs or when asked for
      <Job Ref><Company> - <Role> - Metadata   ← one page per job: scores, activity log, analysis, resume and letter checks (Google Doc)
      <Job Ref><Company> - <Role> - JD         ← the job description as posted, for interview prep (Google Doc)
```

**Week folders (since v0.17.0).** Day folders and the Friday review sit in a folder for their ISO week: `<YYYY>-W<ww> (<Mon d>-<d>)`, with the ISO year and two-digit week number, then the Monday and Sunday dates (`2026-W51 (Dec 14-20)`, `2026-W01 (Dec 28-Jan 3)` across a month). Find a week folder by its `<YYYY>-W<ww>` prefix; create it when missing; never make a second one. The day folder for a Job Ref date goes in that date's week folder. A review goes in the folder of the week it covers. These names keep the ISO week also when the user has a `start_date`: project weeks appear only in the review and the `Weekly` tab, so no link breaks.

**One master sheet for every job (since v0.15.0).** Every job a search sees goes into the master sheet's `All jobs` tab, one row per job (`Pre-score` until its full posting has been read). Since v0.18.0 `Top jobs`, `Applied` and `Expired` are live formula views of it (Sam's rule: no job stored twice), so a job the user hasn't applied to yet stays in `Top jobs` on later days for as long as it ranks high enough and isn't marked closed, and moves to `Applied` or `Expired` the moment its Status changes. The user edits Status only in `All jobs`. Old rows move to the yearly archive sheet. Day folders hold only the per-job files; there is no day sheet any more. Use the sheet's own filter views or sorting to look at the tabs: never write a second copy of a tab.

**Older layouts.** Before v0.38.0 the sheets were `Job Search Master`, `Job Postings`, `Network Tracker` and `Recruiter Tracker` (`files.md` says what was where). Before v0.37.0 a job had an `- Analysis` and a `- Resume Review` Doc instead of the Metadata page; they stay where they are. Before v0.15.0 each day folder had a `<YYYY-MM-DD> Jobs` sheet; v0.15 and v0.16 had a `Jobs` tab with other columns; up to v0.16 day folders sat in the top folder and reviews in `Weekly reviews/`. The `tracker-sheet` skill moves them in once. After that, never write to the old day sheets and never delete them.

**Day folders.** A job's files go in the folder for the date in its Job Ref, whichever later day its resume is made. Look for the folder before creating it (in its week folder, and for older days also in the top folder); never make a second folder for a date.

**Shared resumes.** Very similar jobs at one company share one resume, saved under the lead job's Job Ref in its day folder and linked from every one of those jobs. Each job keeps its own JD and Metadata page.

Create any folder or file that is missing. Never delete or overwrite the user's files. Only a resume name that already exists gets ` (v2)`, ` (v3)` and so on.

## Job Ref
A job gets a **Job Ref** the first time it enters `Top jobs`, and keeps it for good, even if it later drops out:

`DDMMYYYYHHMMxx_`

- `DDMMYYYYHHMM` is the start time of the run in which the job entered `Top jobs`, in the user's time zone.
- `xx` is its rank in `Top jobs` at that moment, two digits: `01` is the best match (usually up to `25` with the default `top_n`).
- The underscore is part of the ref, so it can lead a file name.

Example: a job that entered at rank 3 in a run that started 8 December 2026 at 11:43 is `08122026114303_`, and its resume is `08122026114303_Acme - Head of Firmware`.

Write the Job Ref in the job's `All jobs` row (the views show it) and at the start of the resume, letter, Metadata and JD file names, so they can all be matched by searching for it. For a shared resume, the other jobs' `All jobs` rows link to the lead job's file.

## Tabs
Which file each is in: `files.md`.
- **Settings:** the user's settings and searches.
- **Runs:** one row per scan, score, contacts, resume, inbox, network, archive and migration run (the `run-log` skill has the columns).
- **Progress:** what is unfinished and where to pick it up.
- **Connections:** who the user knows at which company, so jobs there are marked for a referral request.
- **Postings:** the full text of every posting read. The `save-postings` skill fills it.
- **Scoring:** the weights of the Total score.
- **Weekly:** one row per Friday review.
- **All jobs:** every job, one row each, in the user's column order, with one Status per job. The only job tab anything writes to; the user marks applications here.
- **Top jobs** (view): the best `top_n` (25) open jobs from `All jobs`, sorted by total score, in ten columns. The first `pipeline_n` (10) have a tailored resume.
- **Applied** (view): the jobs the user applied to, kept current from Gmail by `inbox-status`.
- **Expired** (view): jobs whose posting closed or that the user doesn't want (Status `Expired`, Reason `Not interested`), duplicates, and closed postings of applied jobs.

The `tracker-sheet` skill has the columns, the view formulas and the archive rule. `People at companies` belongs to `network-tracker`, `Recruiters` to `recruiter-tracker`.
