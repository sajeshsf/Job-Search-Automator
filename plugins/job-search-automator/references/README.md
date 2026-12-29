# references/ (shared)

Up: [plugin README](../README.md)

Rules and templates that every skill follows. Skills point here instead of repeating them. Skill-specific detail lives in each skill's own `references/` folder (see [skills](../skills/README.md)).

| File | What it holds |
|---|---|
| [autopilot.md](autopilot.md) | Hands-free rules: run to the end, use defaults, ask anything unknown once, when to stop, and which model does what. |
| [apply-forms.md](apply-forms.md) | Quick or long company-site applications: the marks in Apply type, which application systems are which, and how a job's form is looked up (`apply-forms.js`). |
| [company-groups.md](company-groups.md) | One shared resume for very similar jobs at one company: which jobs group, when to reuse a resume already sent, files and links. |
| [companies-of-interest.md](companies-of-interest.md) | The `Companies of Interest` file: employers whose openings are looked up first, its two groups (US sponsors, Canadian employers), how it is filled, and how their job boards and sites are searched. |
| [config.md](config.md) | The user's private `Settings` tab in the `Job Search Master` sheet: where it is, each setting and its default. |
| [job-postings.md](job-postings.md) | The `Job Postings` sheet: which jobs are read (every one whose title fits) and in what order, where their postings are looked for, and how each is saved once and reused by scoring, contacts and resumes. How closed postings are handled. |
| [drive-layout.md](drive-layout.md) | The `Job Search Automator/` folder in Drive: master sheet and archive, week and day folders, Job Refs and file names. |
| [migration-v0.17.md](migration-v0.17.md) | One-time move to the v0.17 All jobs columns and week folders. |
| [migration-v0.18.md](migration-v0.18.md) | One-time move to views: Top jobs, Applied and Expired become live views of All jobs, so no job is stored twice. |
| [migration-v0.19.md](migration-v0.19.md) | One-time update of the views so Top jobs, Applied and Expired start with the same columns A to Q as All jobs, and to install the sponsorship points. |
| [migration-v0.24.md](migration-v0.24.md) | One-time move to one Total score from 0 to 100, the `Unscored` status and no To score tab. Replaces the v0.22 and v0.23 updates. |
| [master-cv.md](master-cv.md) | How the master CV is taken from the chat, stored as a Drive link and fetched fresh each run. |
| [running-in-chrome.md](running-in-chrome.md) | How skills work inside a Claude in Chrome shortcut with only the browser: plugin files from raw GitHub, Sheets and Docs through the page. |
| [running-in-antigravity.md](running-in-antigravity.md) | How all 11 skills run natively in Google Antigravity using official Google Workspace CLIs (`gdrive`, `gsheets`, `gdocs`, `gmail`), `chrome-devtools-plugin`, bundled subagents, and Node.js helpers. |
| [profile.md](profile.md) | Optional candidate profile template (target roles, preferences, dealbreakers). Placeholders only. |
