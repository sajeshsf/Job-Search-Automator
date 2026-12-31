# Sheet layout

Every job lives in one tab of the master sheet `Job Search Master`: `All jobs` (since v0.18.0, Sam 2026-12-20). `Top jobs`, `Applied` and `Expired` are **live, read-only views** of it, made by formulas, so no job is ever stored twice. Runs write only to `All jobs`; the user edits Status only in `All jobs`. The view formulas and how to install them are in `sheet-views.md`. Create a missing tab with its header row. Older layouts are moved in once: `migrations-before-v0.34.md`, then the v0.34 part of `migrations.md`; SKILL.md says which parts.

## All jobs tab (master sheet)
Every new job card the sweep reads (since v0.17.0), one row per job, appended by each run. Most rows are **Quick** rows: only the card was read, and their Status is `Pre-score`. The jobs read in full are **Deep** rows. Applications the user made elsewhere are **Manual** rows. Header row, columns A to AO, in exactly this order: A to J are the ten columns of `Top jobs`, K to U the user's other columns (Sam, 2026-12-30), V to AO the run columns, of which Applied Date (AC) and Last Update Date (AE) stay in sight too:

| Column | Header | Value |
|---|---|---|
| A | Job Ref | Set when the job first shows in `Top jobs`, or when an untracked application is added; blank for others. Never changed once set |
| B | Company | Company name |
| C | Title | Job title as listed |
| D | Total score | The one score the user reads, 0 to 100. A formula in D1 fills the whole column (see `sheet-views.md`): CV match, sponsorship, remote, leadership, near home, quick to apply and new posting, each with its points in Settings. Blank until the job is scored. **Runs never write it** |
| E | Status | One value per job, see Status below. The only column the user changes day to day |
| F | Apply type | How the job is applied to: `Resume Only`, `Resume+CL`, `Referral`, `Long` or `Company site`; blank when not known yet. Written by `apply-type` |
| G | Job link | `https://www.linkedin.com/jobs/view/<jobId>/`, or the company page for another job |
| H | Final Resume link | Link to the tailored resume PDF, written by `resume-file` |
| I | Final CL link | Link to the cover letter PDF, only for jobs that have one (Apply type `Resume+CL`, or a letter the user asked for) |
| J | Connection | A friend or first-degree connection of the user who works at the company: their LinkedIn profile link, or their name until the link is known (`${CLAUDE_PLUGIN_ROOT}/references/referrals.md`); blank when there is none. Never someone the user isn't connected to: those go in Contacts (AN) |
| K | Location | Location as listed, including Remote / Hybrid if shown |
| L | Strengths | Deep only: top 3, separated by ` · ` |
| M | Gaps | Deep: top 3, separated by ` · `. On a `Pre-score` row: `Title not a match` or `JD unavailable <date>`, which keep it from being read; blank means it is waiting. Clear the cell to have the job read |
| N | Missing keywords | Deep only: comma-separated, at most 8 |
| O | Notes | The user's. A run only writes it for a row it adds itself (`inbox-status`, a migration), or `Apply here: <link>` in a blank cell when `apply_first` is on |
| P | Source search | The `name` of the search the collector found it in (the card's own search, never a fixed value); `Company: <name>` for a job found by the company lookup; `Companies of Interest`, or `Companies of Interest (Canada)` for group 2, for an opening found on such a company's own board or site; `Email` or `Manual` for a Manual row |
| Q | Posted Date | Actual posted date, `YYYY-MM-DD` (see `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`). Never relative text like `2 days ago` |
| R | Found Date | Run start when the job was first saved, `YYYY-MM-DD HH:MM`, user's local time |
| S | Metadata Link | Link to the job's Metadata page (`${CLAUDE_PLUGIN_ROOT}/references/job-metadata.md`), written as soon as the page is saved. Called `Analysis Link` before v0.37; an older job may still link to its Analysis Doc |
| T | Final Resume Fit Score | The tailored resume's CV fit, a plain number from 0 to 100. Compare it with AK, not with the Total score |
| U | Final CL Fit Score | The cover letter's score, a plain number from 0 to 100 (`score-cover-letter`), only for jobs with a letter |
| V | Job ID | LinkedIn job ID (digits only, stored as text so it is not rounded), or `<site>/<board>/<posting id>` for an opening found on a company's own board or site; blank for other non-LinkedIn jobs |
| W | Score type | `Quick` (not scored yet: only the card was read), `Deep` (the whole description was scored) or `Manual`. A Quick row becomes `Deep` when it is read in full later |
| X | JD | Link to the saved job description Doc |
| Y | Resume Doc | Link to the tailored resume's editable Google Doc |
| Z | Resume Review | Link to the page with the full Resume check: the job's own Metadata page, or the lead job's for a shared resume. An older job links to its Resume Review Doc |
| AA | Rank bonus | Deep only: text such as `fresh 5, visa 10 (posting)` or `visa 6 (57 approvals FY2026), remote (posting)`, or blank. `not remote` when the posting rules it out. Never start it with `+` or `=`, which Sheets reads as a formula (see `${CLAUDE_PLUGIN_ROOT}/references/total-score.md`) |
| AB | Checked | Date its posting was last seen open, `YYYY-MM-DD` |
| AC | Applied Date | `YYYY-MM-DD`. The user fills it, or a run fills it with that day's date when it first sees an applied Status |
| AD | Next follow-up | 7 days after Applied Date; moved by `inbox-status` |
| AE | Last Update Date | Date and one line of the latest application email (`inbox-status`) |
| AF | Email | Link to that email (`inbox-status`) |
| AG | Posting | `Open` or `Closed <date>`, for applied jobs, when known |
| AH | Expired on | Date the job became `Expired`, or the date an applied job's posting closed |
| AI | Reason | Why: `No longer accepting applications`, `Posting removed`, `Posting closed` (an applied job), `Not interested`, `Withdrawn` or `Duplicate of <Job ID or Job Ref>`. On a `Pending` row, `Skipped: <reason>` means its resume couldn't be made |
| AJ | Was | For an expired job, the Status it had before (`Pending`, `Resume-Ready`, `Applied` …). For an open `Referral` job, the Apply type it had before |
| AK | CV fit | How well the CV matches the full job description, a plain number from 0 to 100, written by the run that scores the job. Blank until then |
| AL | Estimate | The quick score from the search card, a plain number. It only decides which unscored jobs are read first: never show it as a score, average it or count it |
| AM | Score breakdown | A formula in AM1 fills the whole column, such as `59 CV match (74%) + 10 sponsorship`. Runs never write it |
| AN | Contacts | Written by the `find-contacts` skill for the first `contacts_n` Top jobs: `Name (Title) – score – link – via <source>`, up to 3, or `None found <date>`; blank for others |
| AO | Stage | The detail behind Status: `Received`, `Details asked`, `Assessment`, `Interview` or `Offer`, written by `inbox-status`; `Referral asked <date>` or `Referred <date>` before the application, with the day the wait ends in Next follow-up (`${CLAUDE_PLUGIN_ROOT}/references/referrals.md`). It stays when the job is rejected, so it shows how far the application got |

Group columns V to AB, AD, and AF to AO, and collapse the groups when creating the tab, so the user sees A to U, Applied Date (AC) and Last Update Date (AE): the columns Sam listed (2026-12-30). Freeze row 1. Add a dropdown on E with the eight statuses and one on F with the five apply types, both only as a warning (`strict` false), below the header row.

**Header names from v0.34.0:** where row 1 still says `Posted`, `Found` or `Last update`, write `Posted Date`, `Found Date` and `Last Update Date` in Q1, R1 and AE1, install the `Applied` and `Expired` formulas of `sheet-views.md` again, and show AC and AE. Nothing else moves.

**Referral requests from v0.36.0:** where the `Top jobs` formula still contains `="Referral")>0`, install it again from `sheet-views.md` before any job is marked from the `Connections` tab, or the view fills up with every marked job. An open job whose Stage is only `Referral` gets a blank Stage, because the day of the request isn't known, and a Status `Referral` becomes `Resume-Ready` when it has a resume, else `Pending`.

**Check the header before every write.** A run looks up each column by its header name in row 1. If E1 isn't `Status`, the sheet has an older layout: write nothing and run the v0.34 part of `migrations.md` first.

**Status** (E), one of eight values (Sam, 2026-12-30):
| Status | Meaning | Set by |
|---|---|---|
| `Pre-score` | Open, only its card was read. Every new scanned row starts here, and stays here when its title is no match or its description can't be found | the skill that adds the job |
| `Pending` | Open and scored, no resume yet | `score-jobs`, only from `Pre-score` |
| `Resume-Ready` | Its tailored resume is made: ready to apply to | `resume-file` |
| `Applied` | The user applied, whether or not the employer has confirmed it (Stage `Received`) | user, `log-application`, or `inbox-status` |
| `Shortlisted` | The employer came back: asked for details, sent an assessment, invited to an interview or made an offer (Stage says which) | `inbox-status`, or user |
| `Rejected` | The employer said no | `inbox-status`, or user |
| `Deal-breaker` | A Deep row whose Gaps start with `Dealbreaker:` (work authorization, clearance, location and so on) | `check-dealbreakers`, `score-jobs` |
| `Expired` | Closed, removed, a duplicate, or the user doesn't want it. Reason (AI) says which. The job never comes back | run, or user |

A job is **open** while its Status is `Pre-score`, `Pending` or `Resume-Ready`. Only open jobs with a Total score, and `Resume-Ready` ones, show in `Top jobs`. The **applied statuses** are `Applied`, `Shortlisted` and `Rejected`. Never write any other value; more detail goes in Stage, Reason or Last Update Date.

How rows are written, added and closed: `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`.

## Archive
So the sheet doesn't grow without limit, the first scan run of each week (Monday or later) moves old rows to a separate spreadsheet, `Job Search Archive <YYYY>` (the year of the run), in the `Job Search Automator/` folder, with one `All jobs` tab and the same header row (A to AO, with the values of D and AM, not their formulas). If last year's or this year's archive still has an older header row, look its columns up by name and append in its own order. Create it when it's missing. Move:
- Quick rows with something in Gaps (`Title not a match`, `JD unavailable`) found more than 30 days ago. A blank one is still waiting to be read, so it stays, and
- rows with Status `Expired`, `Deal-breaker` or `Rejected` found more than 60 days ago.

Never move a row with a Job Ref and an open Status, or an `Applied` or `Shortlisted` row. Append the rows to the archive first, read them back to confirm, then delete them from `All jobs` (delete by row, after checking each row's Job ID or link), at most 2,000 rows a run. Append a Runs row with Type `Archive`: date, time, `Success`, rows moved, and notes (Quick rows, closed or rejected rows, archive sheet link). At the start of each run, read the archive's Job ID column (find it by its header) once and add those IDs to the already-seen set, so archived jobs aren't saved again.

## Top jobs tab (view)
The best `top_n` (Scoring, default 25) scored open jobs of `All jobs`, plus every `Resume-Ready` job and every job a referral was asked for further down, so a finished resume stays in sight until the user applies even when the list grows past 25 (Sam, 2026-12-23), in one list with the highest Total score first (see `${CLAUDE_PLUGIN_ROOT}/references/total-score.md`), then by CV fit, then the more recent posting. A formula in A1 makes it, header row included, so it is always current: jobs from earlier days stay until they are applied to, expire, or are outranked. Only the first `pipeline_n` (default 10) get resumes and documents.

It has **exactly these ten columns, in this order** (Sam, 2026-12-30): `Job Ref | Company | Title | Total score | Status | Apply type | Job link | Final Resume link | Final CL link | Connection`. Never add another column to it. Everything else about a job is in `All jobs`.

The run never writes this tab. At the end of each scoring run, read it back and, for each row with a blank Job Ref, write the Job Ref to that job's `All jobs` A (find it by link). That read is also the ranking the later skills use.

If the view is empty, it shows nothing; say `No open jobs yet` in the final message.

## Applied tab (view)
Every `All jobs` row with Status `Applied`, `Shortlisted` or `Rejected`, highest Total score first, then the newest Applied Date. Columns: A to U = `All jobs` A to U in the same order, then `Stage | Applied Date | Next follow-up | Last Update Date | Email | Posting` (V to AA, from All jobs AO, AC, AD, AE, AF, AG). Nothing is written here: `inbox-status`, `log-application` and `save-postings` write those columns in `All jobs`.

## Expired tab (view)
Every `All jobs` row with Status `Expired`, plus applied jobs whose posting closed (AH set), highest Total score first. Columns: A to U = `All jobs` A to U in the same order, then `Expired on | Reason | Was` (V to X, from All jobs AH, AI, AJ).

## Connections tab (in `Networking`)
Who the user knows at which company: `Company | Who to ask | LinkedIn profile | Notes`. Jobs at these companies get Apply type `Referral`. See `${CLAUDE_PLUGIN_ROOT}/references/referrals.md`.

## Sponsors tab
Only when the user needs a work permit for the US or Canada: one row per company looked up, so later runs don't look it up again. Columns: `Company | H-1B approvals | Transfers | New hires | Fiscal year | Matched names | Checked | PERM filings | PERM year | Canada LMIAs | Global Talent Stream | Canada latest quarter` (H to L since v0.28.0; add the headers when missing). The `sponsor-lookup` skill fills and reuses it. Runs write it; the user may correct a row, and a row whose Matched names starts with `User:` is never overwritten.

Leave columns after AO to the user.
