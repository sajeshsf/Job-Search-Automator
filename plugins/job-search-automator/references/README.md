# references/ (shared)

Up: [plugin README](../README.md)

Rules that more than one skill follows. Skills point here instead of repeating them, and `tools/build_skills.py` copies what a skill needs into its own folder when it is packaged alone. A file here must make sense without the others: only the base files `files.md`, `job-record.md`, `profile.md` and the collector may be pointed to from another file here. If a skill needs one more file, its own SKILL.md names it. Detail for one skill lives in that skill's own `references/` folder (see [skills](../skills/README.md)).

| File | What it holds |
|---|---|
| [job-record.md](job-record.md) | What skills share about a job: its fields, which skill writes each, the Status moves and the limits every skill keeps. |
| [job-metadata.md](job-metadata.md) | The one page per job: its layout, the activity log and how a line is added. |
| [recipes.md](recipes.md) | Which skills each run starts, the full recipes and five ready-made ones. |
| [autopilot.md](autopilot.md) | Hands-free rules: run to the end, use defaults, ask once, when to stop, and what the `fast` and `best` models are for. |
| [config.md](config.md) | The private `Settings` and `Scoring` tabs: each setting and its default. |
| [files.md](files.md) | The four sheets, which tab is in which, and where things were before v0.38. |
| [referrals.md](referrals.md) | The `Connections` tab, how jobs are marked for a referral, and the one-day wait after asking. |
| [progress-log.md](progress-log.md) | The `Progress` tab: what is unfinished and how a later run picks it up. |
| [drive-layout.md](drive-layout.md) | The folder in Drive: sheets, week and day folders, Job Refs and file names. |
| [master-cv.md](master-cv.md) | How the master CV is stored as a link and read fresh each run. |
| [profile.md](profile.md) | Optional profile template. Placeholders only. |
| [running-in-chrome.md](running-in-chrome.md) | Working with only the browser, and the pace on LinkedIn. |
| [running-in-antigravity.md](running-in-antigravity.md) | Running all 32 skills in Google Antigravity with official Workspace CLIs (`gdrive`, `gsheets`, `gdocs`, `gmail`), `chrome-devtools-plugin`, bundled subagents, and committed `scripts/` helpers. |
| [job-rows.md](job-rows.md) | Writing to `All jobs` safely, adding a job, reposts, dates, closing a job. |
| [job-postings.md](job-postings.md) | The `Postings` tab: reading order and how a copy is saved. |
| [companies-of-interest.md](companies-of-interest.md) | The file of employers to watch: columns and its two groups. |
| [collector.md](collector.md) | How `collector.js` is run, step by step, and its pace. |
| [collector.js](collector.js) | Read-only script that reads job lists and postings in a browser tab, one request at a time. |
| [quick-score.md](quick-score.md) | The estimate from a search card that decides the reading order. |
| [fit-rubric.md](fit-rubric.md) | The 100-point CV fit rubric. |
| [dealbreakers.md](dealbreakers.md) | What rules a job out. |
| [total-score.md](total-score.md) | How CV match and the user's priorities make the Total score. |
| [company-groups.md](company-groups.md) | One shared resume for very similar jobs at one company. |
| [doc-and-pdf.md](doc-and-pdf.md) | From HTML to a Google Doc and PDF. |
| [job-mail.md](job-mail.md) | The Gmail searches for job mail and the types it is sorted into. |
