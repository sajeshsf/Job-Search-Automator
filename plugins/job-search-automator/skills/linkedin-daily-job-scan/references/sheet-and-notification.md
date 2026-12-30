# Sheet layout and notification format

Every job lives in one tab of the master sheet `Job Search Master`: `All jobs` (since v0.18.0, Sam 2026-12-20). `Top jobs`, `Applied` and `Expired` are **live, read-only views** of it, made by formulas, so no job is ever stored twice. Runs write only to `All jobs`; the user edits Status only in `All jobs`. The view formulas and how to install them are in `sheet-views.md`. Create a missing tab with its header row. Older layouts are moved in once: day sheets by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.15.md`, a v0.15 or v0.16 `Jobs` tab by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.17.md`, stored `Top jobs` / `Applied` / `Expired` rows by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.18.md`, v0.18 view columns by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.19.md`, and the columns, statuses and apply types from before v0.34.0 by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.34.md`.

## All jobs tab (master sheet)
Every new job card the sweep reads (since v0.17.0), one row per job, appended by each run. Most rows are **Quick** rows: only the card was read, and their Status is `Pre-score`. The jobs read in full are **Deep** rows. Applications the user made elsewhere are **Manual** rows. Header row, columns A to AO, in exactly this order: A to J are the ten columns of `Top jobs`, K to U the user's other columns (Sam, 2026-12-30), V to AO the run columns, of which Applied Date (AC) and Last Update Date (AE) stay in sight too:

| Column | Header | Value |
|---|---|---|
| A | Job Ref | Set when the job first shows in `Top jobs`, or when an untracked application is added; blank for others. Never changed once set |
| B | Company | Company name |
| C | Title | Job title as listed |
| D | Total score | The one score the user reads, 0 to 100. A formula in D1 fills the whole column (see `sheet-views.md`): CV match, sponsorship, remote, leadership, near home, quick to apply and new posting, each with its points in Settings. Blank until the job is scored. **Runs never write it** |
| E | Status | One value per job, see Status below. The only column the user changes day to day |
| F | Apply type | How the job is applied to: `Resume Only`, `Resume+CL`, `Referral`, `Long` or `Company site`; blank when not known yet. Meaning and lookup: `${CLAUDE_PLUGIN_ROOT}/references/apply-forms.md` |
| G | Job link | `https://www.linkedin.com/jobs/view/<jobId>/`, or the company page for another job |
| H | Final Resume link | Link to the tailored resume PDF, written by the daily-application-pipeline skill |
| I | Final CL link | Link to the cover letter PDF, only for jobs that have one (Apply type `Resume+CL`, or a letter the user asked for) |
| J | Connection | LinkedIn profile link of a first-degree connection of the user who works at the company, written by the `find-contacts` skill; blank when there is none. Never someone the user isn't connected to: those go in Contacts (AN) |
| K | Location | Location as listed, including Remote / Hybrid if shown |
| L | Strengths | Deep only: top 3, separated by ` · ` |
| M | Gaps | Deep: top 3, separated by ` · `. On a `Pre-score` row: `Title not a match` or `JD unavailable <date>`, which keep it from being read; blank means it is waiting. Clear the cell to have the job read |
| N | Missing keywords | Deep only: comma-separated, at most 8 |
| O | Notes | The user's. A run only writes it for a row it adds itself (inbox sweep, migration), or `Apply here: <link>` in a blank cell when `apply_first` is on |
| P | Source search | The `name` of the search the collector found it in (the card's own search, never a fixed value); `Company: <name>` for a job found by the company lookup; `Companies of Interest`, or `Companies of Interest (Canada)` for group 2, for an opening found on such a company's own board or site; `Email` or `Manual` for a Manual row |
| Q | Posted Date | Actual posted date, `YYYY-MM-DD` (see Posted date). Never relative text like `2 days ago` |
| R | Found Date | Run start when the job was first saved, `YYYY-MM-DD HH:MM`, user's local time |
| S | Analysis Link | Link to the recruiter analysis Doc, written as soon as that Doc is saved, whichever skill made it |
| T | Final Resume Fit Score | The tailored resume's CV fit, a plain number from 0 to 100 (pipeline). Compare it with AK, not with the Total score |
| U | Final CL Fit Score | The cover letter's score, a plain number from 0 to 100 (tailor-application skill, `references/cover-letter-scoring.md`), only for jobs with a letter |
| V | Job ID | LinkedIn job ID (digits only, stored as text so it is not rounded), or `<site>/<board>/<posting id>` for an opening found on a company's own board or site (`${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md`); blank for other non-LinkedIn jobs |
| W | Score type | `Quick` (not scored yet: only the card was read), `Deep` (the whole description was scored) or `Manual`. A Quick row becomes `Deep` when it is read in full later |
| X | JD | Link to the saved job description Doc (pipeline) |
| Y | Resume Doc | Link to the tailored resume's editable Google Doc (pipeline) |
| Z | Resume Review | Link to the Resume Review Doc (pipeline) |
| AA | Rank bonus | Deep only: text such as `fresh 5, visa 10 (posting)` or `visa 6 (57 approvals FY2026), remote (posting)`, or blank. `not remote` when the posting rules it out. Never start it with `+` or `=`, which Sheets reads as a formula (see `two-pass-scoring.md`) |
| AB | Checked | Date its posting was last seen open, `YYYY-MM-DD` (see Closed postings) |
| AC | Applied Date | `YYYY-MM-DD`. The user fills it, or a run fills it with that day's date when it first sees an applied Status |
| AD | Next follow-up | 7 days after Applied Date; moved by the inbox-sweep skill |
| AE | Last Update Date | Date and one line of the latest application email (inbox-sweep skill) |
| AF | Email | Link to that email (inbox-sweep skill) |
| AG | Posting | `Open` or `Closed <date>`, for applied jobs, when known (see Closed postings) |
| AH | Expired on | Date the job became `Expired`, or the date an applied job's posting closed |
| AI | Reason | Why: `No longer accepting applications`, `Posting removed`, `Posting closed` (an applied job), `Not interested`, `Withdrawn` or `Duplicate of <Job ID or Job Ref>`. On a `Pending` row, `Skipped: <reason>` means the pipeline couldn't make its resume |
| AJ | Was | The Status it had before (`Pending`, `Resume-Ready`, `Applied` …) |
| AK | CV fit | How well the CV matches the full job description, a plain number from 0 to 100, written by the run that scores the job. Blank until then |
| AL | Estimate | The quick score from the search card, a plain number. It only decides which unscored jobs are read first: never show it as a score, average it or count it |
| AM | Score breakdown | A formula in AM1 fills the whole column, such as `59 CV match (74%) + 10 sponsorship`. Runs never write it |
| AN | Contacts | Written by the `find-contacts` skill for the first `contacts_n` Top jobs: `Name (Title) – score – link – via <source>`, up to 3, or `None found <date>`; blank for others |
| AO | Stage | The detail behind Status: `Received`, `Details asked`, `Assessment`, `Interview` or `Offer`, written by the inbox-sweep skill; `Referral` while a referral has been asked for. It stays when the job is rejected, so it shows how far the application got |

Group columns V to AB, AD, and AF to AO, and collapse the groups when creating the tab, so the user sees A to U, Applied Date (AC) and Last Update Date (AE): the columns Sam listed (2026-12-30). Freeze row 1. Add a dropdown on E with the eight statuses and one on F with the five apply types, both only as a warning (`strict` false), below the header row.

**Header names from v0.34.0:** where row 1 still says `Posted`, `Found` or `Last update`, write `Posted Date`, `Found Date` and `Last Update Date` in Q1, R1 and AE1, install the `Applied` and `Expired` formulas of `sheet-views.md` again, and show AC and AE. Nothing else moves.

**Check the header before every write.** A run looks up each column by its header name in row 1. If E1 isn't `Status`, the sheet has an older layout: write nothing and run `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.34.md` first.

**Status** (E), one of eight values (Sam, 2026-12-30):
| Status | Meaning | Set by |
|---|---|---|
| `Pre-score` | Open, only its card was read. Every new scanned row starts here, and stays here when its title is no match or its description can't be found | search |
| `Pending` | Open and scored, no resume yet | scoring, only from `Pre-score` |
| `Resume-Ready` | Its tailored resume is made: ready to apply to | pipeline |
| `Applied` | The user applied, whether or not the employer has confirmed it (Stage `Received`) | user, or inbox sweep |
| `Shortlisted` | The employer came back: asked for details, sent an assessment, invited to an interview or made an offer (Stage says which) | inbox sweep, or user |
| `Rejected` | The employer said no | inbox sweep, or user |
| `Deal-breaker` | A Deep row whose Gaps start with `Dealbreaker:` (work authorization, clearance, location and so on) | scoring |
| `Expired` | Closed, removed, a duplicate, or the user doesn't want it. Reason (AI) says which. The job never comes back | run, or user |

A job is **open** while its Status is `Pre-score`, `Pending` or `Resume-Ready`. Only open jobs with a Total score, and open referrals, show in `Top jobs`. The **applied statuses** are `Applied`, `Shortlisted` and `Rejected`. Never write any other value; more detail goes in Stage, Reason or Last Update Date.

Rules:
- Job ID is the unique key, and the job link for a row without one. Never write a second row for a job already in this tab or in the archive's (see Archive).
- Also skip reposts: never write a row whose repost key matches a row whose Found date is in the last 30 days. Older matches are saved again as new jobs.
- Write Quick rows for every new card the sweep read, as `fast-collector.md` describes (`JSA.rows`), except cards with quick score 0 (titles the profile excludes). When the run reads a Quick row's JD, fill in its Deep values in place (E, F, L to N, W, AA, AK) instead of adding a row.
- Only append rows and fill cells in place. Never reorder rows, except for the sort by Total score at the end of a scoring run (`sheet-views.md`, Sorting All jobs); only the Archive step removes rows. The user may sort or filter the tab in the Sheets UI; always find a row by its Job ID or link, never by its position.
- **Writing safely** (the user often keeps a filter on this tab): write with the values API (`update_values`, `batch_clear_values`) or `updateCells`, never with `copyPaste`, `cutPaste` or `repeatCell`, which skip rows a filter hides and so land on the wrong job. Never set a filter or sort with `sortSpecs`: it sorts at once. **Keep the filter over every row:** after adding rows, if the tab has a basic filter that ends above the last filled row, set it again (`setBasicFilter`) with the same `criteria`, the same columns and no `endRowIndex`, and leave `sortSpecs` out. Otherwise the user's sorting and filtering miss the newest jobs. Without a connector, leave the filter and note it in the Runs row. Don't add a filter where there is none. Find the next free row by reading column G (Job link) for the last filled row; don't use the values append call, because the D and AM formulas make it write after the last grid row. Write dates as `YYYY-MM-DD` text.

**Applied, every run:** for each row with an applied status whose Applied Date (AC) is blank, set AC to today and AD to today + 7. If its Job Ref (A) is blank, give it one (see Job Ref in `SKILL.md`).

**Expired by the user, every run:** for each `Expired` row with a blank Expired on (AH), set AH to today, and AI to `Not interested` if it is blank.

**A status in other words:** the user may type an old or different word. Change `New` to `Pending`, `Resume ready` to `Resume-Ready`, `Interview`, `Assessment` or `Offer` to `Shortlisted` with that word in Stage, `Received` to `Applied` with Stage `Received`, `Not interested` or `Withdrawn` to `Expired` with that word in Reason. Leave anything you can't place, and name it in the final message.

## Archive
So the sheet doesn't grow without limit, the first scan run of each week (Monday or later) moves old rows to a separate spreadsheet, `Job Search Archive <YYYY>` (the year of the run), in the `Job Search Automator/` folder, with one `All jobs` tab and the same header row (A to AO, with the values of D and AM, not their formulas). If last year's or this year's archive still has an older header row, look its columns up by name and append in its own order. Create it when it's missing. Move:
- Quick rows with something in Gaps (`Title not a match`, `JD unavailable`) found more than 30 days ago. A blank one is still waiting to be read, so it stays, and
- rows with Status `Expired`, `Deal-breaker` or `Rejected` found more than 60 days ago.

Never move a row with a Job Ref and an open Status, or an `Applied` or `Shortlisted` row. Append the rows to the archive first, read them back to confirm, then delete them from `All jobs` (delete by row, after checking each row's Job ID or link), at most 2,000 rows a run. Append a Runs row with Type `Archive`: date, time, `Success`, rows moved, and notes (Quick rows, closed or rejected rows, archive sheet link). At the start of each run, read the archive's Job ID column (find it by its header) once and add those IDs to the already-seen set, so archived jobs aren't saved again.

## Top jobs tab (view)
The best `top_n` (Settings, default 25) scored open jobs of `All jobs`, plus every `Resume-Ready` job and open referral further down, so a finished resume stays in sight until the user applies even when the list grows past 25 (Sam, 2026-12-23), in one list with the highest Total score first (see `two-pass-scoring.md`), then by CV fit, then the more recent posting. A formula in A1 makes it, header row included, so it is always current: jobs from earlier days stay until they are applied to, expire, or are outranked. Only the first `pipeline_n` (default 10) get resumes and documents.

It has **exactly these ten columns, in this order** (Sam, 2026-12-30): `Job Ref | Company | Title | Total score | Status | Apply type | Job link | Final Resume link | Final CL link | Connection`. Never add another column to it. Everything else about a job is in `All jobs`.

The run never writes this tab. At the end of each scoring run, read it back and, for each row with a blank Job Ref, write the Job Ref to that job's `All jobs` A (find it by link). That read is also the ranking the pipeline, contacts and final message use.

If the view is empty, it shows nothing; say `No open jobs yet` in the final message.

## Applied tab (view)
Every `All jobs` row with Status `Applied`, `Shortlisted` or `Rejected`, highest Total score first, then the newest Applied Date. Columns: A to U = `All jobs` A to U in the same order, then `Stage | Applied Date | Next follow-up | Last Update Date | Email | Posting` (V to AA, from All jobs AO, AC, AD, AE, AF, AG). Nothing is written here: the inbox-sweep skill and the Closed postings rules write those columns in `All jobs`.

## Expired tab (view)
Every `All jobs` row with Status `Expired`, plus applied jobs whose posting closed (AH set), highest Total score first. Columns: A to U = `All jobs` A to U in the same order, then `Expired on | Reason | Was` (V to X, from All jobs AH, AI, AJ).

## Sponsors tab
Only when the user needs a work permit for the US or Canada: one row per company looked up, so later runs don't look it up again. Columns: `Company | H-1B approvals | Transfers | New hires | Fiscal year | Matched names | Checked | PERM filings | PERM year | Canada LMIAs | Global Talent Stream | Canada latest quarter` (H to L since v0.28.0; add the headers when missing). How to fill and reuse it is in `sponsor-lookup.md`. Runs write it; the user may correct a row, and a row whose Matched names starts with `User:` is never overwritten.

## Closed postings
No run checks routinely whether postings are still open (Sam, 2026-12-23; see `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`). A job is marked closed when its State is `closed` the one time its posting is read, when the user reports it, or when the user asks for a check of certain jobs with `JSA.checkOpen` (`fast-collector.md`, step 8). Write to `All jobs` only:
- **An open job:** re-read its row, then set AJ to its Status, Status to `Expired`, AH to today and AI to the reason (`No longer accepting applications`, or `Posting removed` when it is gone). It drops out of `Top jobs` by itself.
- **An applied job:** keep its Status (a closed posting is not a rejection) and set AG to `Closed <date>`, AH to today, AI to `Posting closed` and AJ to its Status.
- **A check that gives `unknown`:** change nothing.

When a posting is read or checked and is open, set AB to today and fill a blank Apply type (F) as `${CLAUDE_PLUGIN_ROOT}/references/apply-forms.md` describes.

## Posted date
LinkedIn shows relative times. Convert to a calendar date in the user's local time zone, counting back from the run date:
- minutes or hours ago → the run date
- `N days ago` → run date minus N days
- `N weeks ago` → run date minus 7×N days
- `N months ago` → run date minus 30×N days
- "Reposted N … ago" → the same rule, applied to the repost time
If the job page shows an exact date, use it instead. Store as `YYYY-MM-DD`.

## Repost key
A reposted job gets a new Job ID, so also match on company, title and place:
- **Company**: lowercase; drop trailing `inc`, `inc.`, `llc`, `ltd`, `limited`, `corp`, `corporation`, `co`, `gmbh`, `plc`; drop punctuation; collapse spaces.
- **Title**: lowercase; replace everything except letters, digits, `+` and `#` with a space; drop the words `remote`, `hybrid`, `onsite` and `on-site`; collapse spaces. Keep the part after a dash and in parentheses: `Engineering Manager - Firmware` and `Engineering Manager - Web` are different jobs.
- **Place**: the location as listed, the same way (without dropping words). The same title in another city is another job (Sam, 2026-12-23: only exact duplicates may be skipped).
- Key = `<company>|<title>|<place>`. For example, `Acme, Inc.` + `Head of Firmware (Remote)` + `Austin, TX` → `acme|head of firmware|austin tx`.

Two listings with the same key are the same role. The key is only compared with `All jobs` rows found in the last 30 days, so a role that reopens later is read and scored again.
- Total score holds only a number, so the column sorts and counts properly, and an unscored job has none.
- The user changes Status in `All jobs` only (the views are read-only), and owns Notes (O). Columns H, I, S to U and X to Z of `All jobs` belong to the daily-application-pipeline and tailor-application skills. Leave columns after AO to the user.

## Contacts
Contacts (AN) and Connection (J) are written by the `find-contacts` skill (since v0.19.0), which runs after the scoring and before the resumes in each analysis run and refill. The scan never writes it.

## Notification
One line, under 200 characters, no markdown:
```
LinkedIn scan: 214 new jobs, 120 match by title, 96 postings saved. Scored tonight from 23:00. <Top jobs url>
```
No new jobs:
```
LinkedIn scan: no new jobs this run from 1,980 checked. <Top jobs url>
```
Stopped early:
```
LinkedIn scan stopped at "<search name>": LinkedIn asked for verification. Verify in Chrome, then run the scan again.
```

## Final message
```
| Job Ref | Score | Title | Company | Location | Top contact | Link |
```
The table is the first 10 of `Top jobs` after this run (mark a job carried over from an earlier day with its Found date), then one line with how many more are in the tab. Then: cards read, new cards, deep-scored, reposts skipped, JD unavailable, postings found closed, new applications seen, and links to the master sheet's `Top jobs` tab and today's folder.
