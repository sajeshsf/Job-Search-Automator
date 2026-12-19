# Sheet layout and notification format

Every job lives in the master sheet `Job Search Master` (since v0.15.0), in four tabs: `All jobs`, `Top jobs`, `Applied` and `Expired`. Create a missing tab with its header row. There is no day sheet any more (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). Older layouts are moved in once: day sheets by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.15.md`, a v0.15 or v0.16 `Jobs` tab by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.17.md`.

## All jobs tab (master sheet)
Every new job card the sweep reads (since v0.17.0), one row per job, appended by each run. Most rows are **Quick** rows, scored from the card only. The jobs read in full are **Deep** rows. Header row, columns A to Z, in exactly this order (the user's order, A to Q, then the run columns R to Z):

| Column | Header | Value |
|---|---|---|
| A | Job Ref | Set when the job first enters `Top jobs`; blank for others. Never changed once set |
| B | Status | One value per job, see Status below |
| C | Fit score | Deep: overall score plus sub-scores, such as `72 (22/24/12/14)`; blank if JD unavailable. Quick: the card score and `(card)`, such as `58 (card)` |
| D | Title | Job title as listed |
| E | Job link | `https://www.linkedin.com/jobs/view/<jobId>/` |
| F | Final Resume link | Link to the tailored resume PDF, written by the daily-application-pipeline skill |
| G | Apply type | `Easy Apply` or `Company site`, from the job page (`apply` line of `JSA.jd`, or `JSA.applyTypes`); blank if unknown |
| H | Company | Company name |
| I | Location | Location as listed, including Remote / Hybrid if shown |
| J | Contacts | For jobs that reached `Top jobs` only (see Contacts); blank for others |
| K | Posted | Actual posted date, `YYYY-MM-DD` (see Posted date). Never relative text like `2 days ago` |
| L | Strengths | Deep only: top 3, separated by ` · ` |
| M | Gaps | Deep only: top 3, separated by ` · `; or `JD unavailable` |
| N | Missing keywords | Deep only: comma-separated, at most 8 |
| O | Source search | The `name` of the search the collector found it in (the card's own search, never a fixed value) |
| P | Found | Run start when the job was first saved, `YYYY-MM-DD HH:MM`, user's local time |
| Q | Notes | The user's. Never written by a run |
| R | Job ID | LinkedIn job ID (digits only, stored as text so it is not rounded) |
| S | Score type | `Quick` or `Deep`. A Quick row becomes `Deep` when it is read in full later |
| T | Analysis | Link to the recruiter analysis Doc (pipeline) |
| U | JD | Link to the saved job description Doc (pipeline) |
| V | Resume Doc | Link to the tailored resume's editable Google Doc (pipeline) |
| W | Resume Review | Link to the Resume Review Doc (pipeline) |
| X | Score after | The tailored resume's fit score (pipeline), kept here so `Top jobs` can be rebuilt |
| Y | Rank bonus | Deep only: freshness and sponsorship points for ranking, such as `+10 (fresh +5, visa +5)` or `0` (see `two-pass-scoring.md`) |
| Z | Checked | Date its posting was last checked as still open, `YYYY-MM-DD` (see Expiry check) |

Group columns R to Z and collapse the group when creating the tab, so the user sees A to Q. Freeze row 1.

**Status** (B), one value per job:
- `New`: open, no resume yet. Every new row starts here, Quick or Deep.
- `Resume ready` or `Skipped: <reason>`: written by the pipeline.
- `Applied`, then `Received`, `Assessment`, `Interview`, `Offer` or `Rejected`: the user marks `Applied` (in `Top jobs` or here); the inbox-sweep skill moves it forward, the same as in `Applied`.
- `Not interested`: set by the user. The job never comes back.
- `Expired`: the posting closed or was removed (see Expiry check).
- `Dealbreaker`: a Deep row with a `Dealbreaker:` gap (work authorization, location and so on).

A job is **open** while its Status is `New`, `Resume ready` or `Skipped: …`. Only open Deep rows go into `Top jobs`.

Rules:
- Job ID is the unique key. Never write a second row for an ID already in this tab or in the archive's (see Archive).
- Also skip reposts: never write a row whose repost key matches a row whose Found date is in the last 30 days. Older matches are saved again as new jobs.
- Write Quick rows for every new card the sweep read, as `fast-collector.md` describes (`JSA.rows`), except cards with quick score 0 (dealbreakers seen on the card). When the run reads a Quick row's JD, fill in its Deep values in place (C, G, L to N, S, Y) instead of adding a row.
- Only append rows and fill cells in place. Never reorder rows; only the Archive step removes rows. The user may sort or filter the tab in the Sheets UI; always find a row by its Job ID, never by its position.

## Archive
So the sheet doesn't grow without limit, the first scan run of each week (Monday or later) moves old rows to a separate spreadsheet, `Job Search Archive <YYYY>` (the year of the run), in the `Job Search Automator/` folder, with one `All jobs` tab and the same header row. Create it when it's missing. Move:
- Quick rows found more than 30 days ago, and
- rows with Status `Expired`, `Not interested`, `Dealbreaker` or `Rejected` found more than 60 days ago.

Never move a row with a Job Ref and an open Status, or an `Applied` row still in progress. Append the rows to the archive first, read them back to confirm, then delete them from `All jobs`, at most 2,000 rows a run. Append a Runs row with Type `Archive`: date, time, `Success`, rows moved, and notes (Quick rows, closed or rejected rows, archive sheet link). At the start of each run, read the archive's Job ID column (R) once and add those IDs to the already-seen set, so archived jobs aren't saved again.

## Top jobs tab (master sheet)
The best `top_n` (default 25) open Deep rows of `All jobs` (Score type `Deep`, Status `New`, `Resume ready` or `Skipped: …`), ranked by rank score (fit score + bonus, see `two-pass-scoring.md`, freshness counted as of today), best first, ties to the more recent posting. It is rebuilt at the end of every run, so jobs from earlier days stay until they are applied to, expire, or are outranked. Only the first `pipeline_n` (default 10) get resumes. Columns, in exactly this order:

| Column | Header | Value |
|---|---|---|
| A | Job Ref | All jobs A |
| B | Status | All jobs B: `New`, `Resume ready` or `Skipped: <reason>`. The user changes it to `Applied` (or `Not interested`) |
| C | Fit score | All jobs C |
| D | Title | |
| E | Company | |
| F | Location | |
| G | Job link | All jobs E |
| H | Analysis Link | All jobs T: the recruiter analysis Doc, written by the pipeline. The saved JD Doc is linked at the top of it |
| I | Resume Link | All jobs F: the tailored resume PDF, written by the pipeline |
| J | Score after | All jobs X: the tailored resume's fit score (pipeline) |
| K | PostedDate | `YYYY-MM-DD` |
| L | Applied Date | Blank. The user fills it, or a run fills it with that day's date when it first sees Status `Applied` |
| M | Rank score | Fit score + All jobs Y, such as `82 (72 +10)` |
| N | Found | All jobs P, date only: the day the job was first scored |
| O | Days listed | Days since Found, so the user sees which jobs are carried over from earlier days |

Strengths, gaps, keywords and contacts stay in `All jobs` and in the analysis Doc.

**Before rebuilding,** read the current tab and act on what the user changed:
1. **Applied:** for each row whose Status is `Applied` (or anything other than `New`, `Resume ready`, `Skipped: …` or `Not interested`), fill a blank Applied Date with today's date, add the job to `Applied` (below), and set its `All jobs` Status to `Applied`. A Status of `Applied` (or later) or `Not interested` that the user set directly in `All jobs` counts the same.
2. **Not interested:** set its `All jobs` Status to `Not interested` and add it to `Expired` with Reason `Not interested`, so it never comes back.
3. Status and Score after already live in `All jobs` (B and X), so nothing else needs keeping.

Then write the new ranking over rows 2 to `top_n`+1 and clear any rows below that left from an older, longer list (columns A to O only). A job that drops out keeps its Job Ref and links in `All jobs`, stays open, and comes back if it ranks high enough again.

If `All jobs` has no open Deep row yet, write one row: `No open jobs yet`.

## Applied tab (master sheet)
Columns A to L of `Top jobs`, in the same order, then five more: `Job Ref | Status | Fit score | Title | Company | Location | Job link | Analysis Link | Resume Link | Score after | PostedDate | Applied Date | Next follow-up | Notes | Last update | Email | Posting`. Last update (O) and Email (P) are written by the inbox-sweep skill. Posting (Q) is written by the expiry check: `Open (checked <date>)` or `Closed <date>`. Add missing headers to an older tab.

When a job is marked applied in `Top jobs`: if its Job Ref isn't in `Applied` yet, and no `Applied` row has the same job link or repost key (the inbox-sweep skill may have added it from an email, without a Job Ref), append it with Next follow-up 7 days after Applied Date. If such a row exists without a Job Ref, fill in its Job Ref, Fit score, Analysis Link and Resume Link instead. Never edit other cells of rows in `Applied`: after a row is added, only the user, the inbox-sweep skill (Status forward, Next follow-up, Last update, Email) and the expiry check (Posting) change it.

A row the user adds to `Applied` by hand counts too: if its job link matches an `All jobs` row, set that row's Status to `Applied`.

## Expired tab (master sheet)
Jobs that left the list because their posting closed, or because the user marked them `Not interested`, Only append. Columns: `Job Ref | Title | Company | Job link | Fit score | Found | Expired on | Reason | Was`. Reason is `No longer accepting applications`, `Posting removed` or `Not interested`. Was is the Status it had (`New`, `Resume ready`, `Applied` …).

## Expiry check
Every scan run checks whether postings are still open, as `fast-collector.md` describes (`JSA.checkOpen`), for:
- every row of `Top jobs`, and the next 25 open Deep rows of `All jobs` by rank score (so a closed job doesn't move up into the list), and
- every `Applied` row whose Status isn't `Rejected` or `Offer` and whose Posting isn't already `Closed`,
skipping any whose `All jobs` Checked date (Z) is today. At most 150 checks a run, oldest Checked date first.

For each result:
- **open:** set `All jobs` Z to today (and `Applied` Q to `Open (checked <date>)`). Fill a blank Apply type (G) from `JSA.applyTypes()`.
- **closed** (`No longer accepting applications`) or **removed** (the posting is gone): for an open job, set its `All jobs` Status to `Expired`, append it to `Expired`, and leave it out of the rebuilt `Top jobs`. For an applied job, keep its Status (a closed posting is not a rejection), set `Applied` Q to `Closed <date>`, and append it to `Expired` with Was `Applied`.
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
- Put the bare number first in Fit score so the column sorts sensibly.
- The user may change Status in `Top jobs` or `All jobs`, and owns `All jobs` Notes (Q). Columns F and T to X of `All jobs` and columns H, I and J of `Top jobs` belong to the daily-application-pipeline skill. Leave columns after the last header to the user.

## Contacts
For each of the first `contacts_n` jobs in `Top jobs` whose Contacts are still blank:
1. On its job page, read the "Meet the hiring team" section (or "People you can reach out to") if present: name, title, profile URL.
2. If that gives fewer than 3, open the company's LinkedIn People page with one keyword search for the role's function or for "recruiter" or "talent", and read the first results. One search per job at most.
3. Score each person 1–5 for outreach value: 5 job poster or hiring manager for this role; 4 recruiter or talent partner for this function; 3 likely manager of the team; 2 other recruiter at the company; 1 peer in the same function. Keep the top 3, breaking ties by seniority.
4. Write them in `All jobs` column J as `Name (Title) – score – profile URL`, separated by ` · `, or `None found`.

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
The table is the first 10 of `Top jobs` after this run (mark a job carried over from an earlier day with its Found date), then one line with how many more are in the tab. Then: cards read, new cards, deep-scored, reposts skipped, JD unavailable, postings found closed, jobs moved to Applied, and links to the master sheet's `Top jobs` tab and today's folder.
