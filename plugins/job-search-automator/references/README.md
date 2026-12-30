# references/ (shared)

Up: [plugin README](../README.md)

Rules and templates that every skill follows. Skills point here instead of repeating them. Skill-specific detail lives in each skill's own `references/` folder (see [skills](../skills/README.md)).

| File | What it holds |
|---|---|
| [autopilot.md](autopilot.md) | Hands-free rules: run to the end, use defaults, ask anything unknown once, when to stop, and which model does what. |
| [apply-forms.md](apply-forms.md) | The five apply types (Resume Only, Resume+CL, Referral, Long, Company site): which application systems are which, whether a form takes a cover letter, and how a job's form is looked up (`apply-forms.js`). |
| [company-groups.md](company-groups.md) | One shared resume for very similar jobs at one company: which jobs group, when to reuse a resume already sent, files and links. |
| [companies-of-interest.md](companies-of-interest.md) | The `Companies of Interest` file: employers whose openings are looked up first, its two groups (US sponsors, Canadian employers), how it is filled, and how their job boards and sites are searched. |
| [config.md](config.md) | The user's private `Settings` tab in the `Job Search Master` sheet: where it is, each setting and its default. |
| [job-postings.md](job-postings.md) | The `Job Postings` sheet: which jobs are read (every one whose title fits) and in what order, where their postings are looked for, and how each is saved once and reused by scoring, contacts and resumes. How closed postings are handled. |
| [drive-layout.md](drive-layout.md) | The `Job Search Automator/` folder in Drive: master sheet and archive, week and day folders, Job Refs and file names. |
| [migration-v0.17.md](migration-v0.17.md) | One-time move to the v0.17 All jobs columns and week folders. |
| [migration-v0.18.md](migration-v0.18.md) | One-time move to views: Top jobs, Applied and Expired become live views of All jobs, so no job is stored twice. |
| [migration-v0.19.md](migration-v0.19.md) | One-time update of the views so Top jobs, Applied and Expired start with the same columns A to Q as All jobs, and to install the sponsorship points. |
| [job-record.md](job-record.md) | What skills share about a job: its fields, which skill writes each, the Status moves and the limits every skill keeps. Written for the small skills the plugin is being split into, so it uses their names. |
| [progress-log.md](progress-log.md) | The `Progress` tab: how every run records what is unfinished, and how a later run picks it up. |
| [migration-v0.34.md](migration-v0.34.md) | One-time move to the v0.34 columns, eight statuses, five apply types, ten-column Top jobs and the Progress tab. |
| [migration-v0.24.md](migration-v0.24.md) | One-time move to one Total score from 0 to 100, the `Pre-score` status and no To score tab. Replaces the v0.22 and v0.23 updates. |
| [master-cv.md](master-cv.md) | How the master CV is taken from the chat, stored as a Drive link and fetched fresh each run. |
| [running-in-chrome.md](running-in-chrome.md) | How skills work inside a Claude in Chrome shortcut with only the browser: plugin files from raw GitHub, Sheets and Docs through the page. |
| [profile.md](profile.md) | Optional candidate profile template (target roles, preferences, dealbreakers). Placeholders only. |
