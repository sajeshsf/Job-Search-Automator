# Sheet layout and notification format

Every job lives in one tab of the master sheet `Job Search Master`: `All jobs` (since v0.18.0, Sam 2026-12-20). `Top jobs`, `Applied` and `Expired` are **live, read-only views** of it, made by formulas, so no job is ever stored twice. Runs write only to `All jobs`; the user edits Status only in `All jobs`. The view formulas and how to install them are in `sheet-views.md`. Create a missing tab with its header row. Older layouts are moved in once: day sheets by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.15.md`, a v0.15 or v0.16 `Jobs` tab by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.17.md`, stored `Top jobs` / `Applied` / `Expired` rows by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.18.md`, and v0.18 view columns by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.19.md`. Every view starts with the same columns A to Q as `All jobs`, in the same order; its own extra columns come after Q.

## All jobs tab (master sheet)
Every new job card the sweep reads (since v0.17.0), one row per job, appended by each run. Most rows are **Quick** rows: only the card was read, and their Status is `Unscored`. The jobs read in full are **Deep** rows. Applications the user made elsewhere are **Manual** rows. Header row, columns A to AK, in exactly this order (the user's order, A to Q, then the run columns R to AK):

| Column | Header | Value |
|---|---|---|
| A | Job Ref | Set when the job first shows in `Top jobs`, or when an untracked application is added; blank for others. Never changed once set |
| B | Status | One value per job, see Status below. The only column the user changes day to day |
| C | Total score | The one score the user reads, 0 to 100 (since v0.24.0, Sam 2026-12-23). A formula in C1 fills the whole column (see `sheet-views.md`): CV match up to 80, sponsorship up to 10, Easy Apply 5, new posting up to 5. Blank until the job is scored. **Runs never write it** |
| D | Title | Job title as listed |
| E | Job link | `https://www.linkedin.com/jobs/view/<jobId>/`, or the company page for a Manual row |
| F | Final Resume link | Link to the tailored resume PDF, written by the daily-application-pipeline skill |
| G | Apply type | `Easy Apply` or `Company site`, from the job page (`apply` line of `JSA.jd`, or `JSA.applyTypes`), or from a search with the Easy Apply filter; blank if unknown |
| H | Company | Company name |
| I | Location | Location as listed, including Remote / Hybrid if shown |
| J | Contacts | Written by the `find-contacts` skill for the first `contacts_n` Top jobs: `Name (Title) – score – link – via <source>`, up to 3, or `None found <date>`; blank for others |
| K | Posted | Actual posted date, `YYYY-MM-DD` (see Posted date). Never relative text like `2 days ago` |
| L | Strengths | Deep only: top 3, separated by ` · ` |
| M | Gaps | Deep only: top 3, separated by ` · `; or `JD unavailable` |
| N | Missing keywords | Deep only: comma-separated, at most 8 |
| O | Source search | The `name` of the search the collector found it in (the card's own search, never a fixed value); `Company: <name>` for a job found by the company lookup; `Email` or `Manual` for a Manual row |
| P | Found | Run start when the job was first saved, `YYYY-MM-DD HH:MM`, user's local time |
| Q | Notes | The user's. A run only writes it for a row it adds itself (inbox sweep, migration) |
| R | Job ID | LinkedIn job ID (digits only, stored as text so it is not rounded); blank for a non-LinkedIn job |
| S | Score type | `Quick` (not scored yet: only the card was read), `Deep` (the whole description was scored) or `Manual`. A Quick row becomes `Deep` when it is read in full later |
| T | Analysis | Link to the recruiter analysis Doc (pipeline) |
| U | JD | Link to the saved job description Doc (pipeline) |
| V | Resume Doc | Link to the tailored resume's editable Google Doc (pipeline) |
| W | Resume Review | Link to the Resume Review Doc (pipeline) |
| X | CV fit after | The tailored resume's CV fit, a plain number from 0 to 100 (pipeline). Compare it with AI, not with the Total score |
| Y | Rank bonus | Deep only: text such as `fresh 5, visa 10 (posting)` or `visa 6 (57 approvals FY2026)`, or blank. Never start it with `+` or `=`, which Sheets reads as a formula (see `two-pass-scoring.md`) |
| Z | Checked | Date its posting was last checked as still open, `YYYY-MM-DD` (see Expiry check) |
| AA | Applied Date | `YYYY-MM-DD`. The user fills it, or a run fills it with that day's date when it first sees an applied Status |
| AB | Next follow-up | 7 days after Applied Date; moved by the inbox-sweep skill |
| AC | Last update | Date of the latest application email (inbox-sweep skill) |
| AD | Email | Link to that email (inbox-sweep skill) |
| AE | Posting | `Open` or `Closed <date>`, for applied jobs (expiry check) |
| AF | Expired on | Date the posting was found closed, or the user chose `Not interested` |
| AG | Reason | `No longer accepting applications`, `Posting removed`, `Posting closed` (an applied job) or `Not interested` |
| AH | Was | The Status it had before (`New`, `Resume ready`, `Applied` …) |
| AI | CV fit | How well the CV matches the full job description, a plain number from 0 to 100, written by the run that scores the job. Blank until then |
| AJ | Estimate | The quick score from the search card, a plain number. It only decides which unscored jobs are read first: never show it as a score, average it or count it |
| AK | Score breakdown | A formula in AK1 fills the whole column, such as `59 CV match (74%) + 10 sponsorship`. Runs never write it |

Group columns R to AK and collapse the group when creating the tab, so the user sees A to Q. Freeze row 1.

**Status** (B), one value per job:
- `Unscored`: open, only its card was read. Every new scanned row starts here (since v0.24.0). The run that scores it changes it to `New` or `Dealbreaker`, but only while it still says `Unscored`.
- `New`: open and scored, no resume yet.
- `Resume ready` or `Skipped: <reason>`: written by the pipeline.
- `Applied`, then `Received`, `Assessment`, `Interview`, `Offer` or `Rejected`: the user sets `Applied` here; the inbox-sweep skill moves it forward.
- `Not interested`: set by the user. The job never comes back.
- `Expired`: the posting closed or was removed (see Expiry check).
- `Dealbreaker`: a Deep row with a `Dealbreaker:` gap (work authorization, location and so on).

A job is **open** while its Status is `Unscored`, `New`, `Resume ready` or `Skipped: …`. Only open jobs with a Total score show in `Top jobs`.

Rules:
- Job ID is the unique key, and the job link for a row without one. Never write a second row for a job already in this tab or in the archive's (see Archive).
- Also skip reposts: never write a row whose repost key matches a row whose Found date is in the last 30 days. Older matches are saved again as new jobs.
- Write Quick rows for every new card the sweep read, as `fast-collector.md` describes (`JSA.rows`), except cards with quick score 0 (dealbreakers seen on the card). When the run reads a Quick row's JD, fill in its Deep values in place (B, G, L to N, S, Y, AI) instead of adding a row.
- Only append rows and fill cells in place. Never reorder rows; only the Archive step removes rows. The user may sort or filter the tab in the Sheets UI; always find a row by its Job ID or link, never by its position.
- **Writing safely** (the user often keeps a filter on this tab): write with the values API (`update_values`, `batch_clear_values`) or `updateCells`, never with `copyPaste`, `cutPaste` or `repeatCell`, which skip rows a filter hides and so land on the wrong job. Never set a filter or sort with `sortSpecs`: it sorts at once. **Keep the filter over every row:** after adding rows, if the tab has a basic filter that ends above the last filled row, set it again (`setBasicFilter`) with the same `criteria`, the same columns and no `endRowIndex`, and leave `sortSpecs` out. Otherwise the user's sorting and filtering miss the newest jobs. Without a connector, leave the filter and note it in the Runs row. Don't add a filter where there is none. Find the next free row by reading column E for the last filled row; don't use the values append call, because the C and AK formulas make it write after the last grid row. Write dates as `YYYY-MM-DD` text.

**Applied, every run:** for each row whose Status is `Applied` or later and whose Applied Date (AA) is blank, set AA to today and AB to today + 7. If its Job Ref (A) is blank, give it one (see Job Ref in `SKILL.md`).

**Not interested, every run:** for each `Not interested` row with a blank AF, set AF to today, AG to `Not interested` and AH to `Not interested`.

## Archive
So the sheet doesn't grow without limit, the first scan run of each week (Monday or later) moves old rows to a separate spreadsheet, `Job Search Archive <YYYY>` (the year of the run), in the `Job Search Automator/` folder, with one `All jobs` tab and the same header row (A to AK, with the values of C and AK, not their formulas). Create it when it's missing. Move:
- Quick rows found more than 30 days ago, and
- rows with Status `Expired`, `Not interested`, `Dealbreaker` or `Rejected` found more than 60 days ago.

Never move a row with a Job Ref and an open Status, or an `Applied` row still in progress. Append the rows to the archive first, read them back to confirm, then delete them from `All jobs` (delete by row, after checking each row's Job ID or link), at most 2,000 rows a run. Append a Runs row with Type `Archive`: date, time, `Success`, rows moved, and notes (Quick rows, closed or rejected rows, archive sheet link). At the start of each run, read the archive's Job ID column (R) once and add those IDs to the already-seen set, so archived jobs aren't saved again.

## Top jobs tab (view)
The best `top_n` (Settings, default 25) scored open jobs of `All jobs`, plus every other `Resume ready` job not applied to yet, in one list with the highest Total score first (see `two-pass-scoring.md`), then by CV fit, then the more recent posting. A formula in A2 makes it, so it is always current: jobs from earlier days stay until they are applied to, expire, or are outranked, and a `Resume ready` job stays even when outranked, so the list can be longer than `top_n`. Only the first `pipeline_n` (default 10) get resumes and documents. Columns (since v0.19.0, the same A to Q as `All jobs`, Sam 2026-12-23): A to Q = `Job Ref | Status | Total score | Title | Job link | Final Resume link | Apply type | Company | Location | Contacts | Posted | Strengths | Gaps | Missing keywords | Source search | Found | Notes`, then `Analysis Link | CV fit after | Days listed` (R to T, from All jobs T and X).

The run never writes this tab. At the end of each scoring run, read it back and, for each row with a blank Job Ref, write the Job Ref to that job's `All jobs` A (find it by link). That read is also the ranking the pipeline, contacts and final message use.

If the view is empty, it shows nothing; say `No open jobs yet` in the final message.

## Applied tab (view)
Every `All jobs` row with Status `Applied`, `Received`, `Assessment`, `Interview`, `Offer` or `Rejected`, newest Applied Date first. Columns: A to Q = `All jobs` A to Q in the same order, then `Analysis Link | CV fit after | Applied Date | Next follow-up | Last update | Email | Posting` (R to X, from All jobs T, X, AA, AB, AC, AD, AE). Nothing is written here: the inbox-sweep skill and the expiry check write those columns in `All jobs`.

## Expired tab (view)
Every `All jobs` row with Status `Expired` or `Not interested`, plus applied jobs whose posting closed (AF set), newest first. Columns: A to Q = `All jobs` A to Q in the same order, then `Expired on | Reason | Was` (R to T, from All jobs AF, AG, AH).

## Sponsors tab
Only when `work_authorization` names H-1B: one row per company looked up, so later runs don't look it up again. Columns: `Company | H-1B approvals | Transfers | New hires | Fiscal year | Matched names | Checked`. How to fill and reuse it is in `sponsor-lookup.md`. Runs write it; the user may correct a row, and a row whose Matched names starts with `User:` is never overwritten.

## Expiry check
Every `score-jobs` run, even one that finds no analysis is needed, checks whether postings are still open, as `fast-collector.md` describes (`JSA.checkOpen`), for:
- every row of `Top jobs`, and the next 25 open Deep rows of `All jobs` by Total score (so a closed job doesn't move up into the list),
- open Deep rows with a blank Apply type (G), best Total score first, because they miss the Easy Apply points until it is filled, and
- every applied row (Status `Applied` to `Interview`) whose Posting (AE) isn't already `Closed`,
skipping any whose Checked date (Z) is today. At most 150 checks a run, oldest Checked date first, with the blank Apply type rows last.

For each result, write to `All jobs` only:
- **open:** set Z to today (and AE to `Open` for an applied job). Fill a blank Apply type (G) from `JSA.applyTypes()`.
- **closed** (`No longer accepting applications`) or **removed** (the posting is gone): for an open job, set AH to its Status, then Status to `Expired`, AF to today and AG to the reason; it drops out of `Top jobs` by itself. For an applied job, keep its Status (a closed posting is not a rejection) and set AE to `Closed <date>`, AF to today, AG to `Posting closed` and AH to `Applied`.
- **unknown** (an error, or a page that is neither): change nothing; it is checked again next run.

Count the closed ones for the Runs notes and the final message.

## Posted date
LinkedIn shows relative times. Convert to a calendar date in the user's local time zone, counting back from the run date:
- minutes or hours ago → the run date
- `N days ago` → run date minus N days
- `N weeks ago` → run date minus 7×N days
- `N months ago` → run date minus 30×N days
- "Reposted N … ago" → the same rule, applied to the repost time
If the job page shows an exact date, use it instead. Store as `YYYY-MM-DD`.

## Repost key
A reposted job gets a new Job ID, so also match on company plus normalized title:
- **Company**: lowercase; drop trailing `inc`, `inc.`, `llc`, `ltd`, `limited`, `corp`, `corporation`, `co`, `gmbh`, `plc`; drop punctuation; collapse spaces.
- **Title**: lowercase; remove anything in parentheses or brackets; remove a trailing ` - <location or work type>` part (for example `- Remote`, `- Bay Area`); drop punctuation; collapse spaces.
- Key = `<company>|<title>`. For example, `Acme, Inc.` + `Head of Firmware (Remote)` → `acme|head of firmware`.

Two listings with the same key are the same role. The key is only compared with `All jobs` rows found in the last 30 days, so a role that reopens later is scored again.
- Total score holds only a number, so the column sorts and counts properly, and an unscored job has none.
- The user changes Status in `All jobs` only (the views are read-only), and owns Notes (Q). Columns F and T to X of `All jobs` belong to the daily-application-pipeline skill. Leave columns after AK to the user.

## Contacts
Column J is written by the `find-contacts` skill (since v0.19.0), which runs after the scoring and before the resumes in each autopilot run. The scan never writes it.

## Notification
One line, under 200 characters, no markdown:
```
LinkedIn scan: 18 new jobs scored, 3 expired. Top: 84 Head of FW @ Acme; 79 Embedded Lead @ Beta; 71 FW Architect @ Gamma (from 12-08). <Top jobs url>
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
