# Sheet layout and notification format

Every job lives in the master sheet `Job Search Master` (since v0.15.0), in four tabs: `Jobs`, `Top jobs`, `Applied` and `Expired`. Create a missing tab with its header row. There is no day sheet any more (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`; older day sheets are moved in once by `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.15.md`).

## Jobs tab (master sheet)
Every job deep-scored on any day, one row per job, appended by each run. Swept cards that were not deep-scored are not written. Header row, columns A to V:

| Column | Header | Value |
|---|---|---|
| A | Found | Run start when the job was first scored, `YYYY-MM-DD HH:MM`, user's local time |
| B | Job ID | LinkedIn job ID (digits only, stored as text so it is not rounded) |
| C | Title | Job title as listed |
| D | Company | Company name |
| E | Location | Location as listed, including Remote / Hybrid if shown |
| F | Posted | Actual posted date, `YYYY-MM-DD` (see Posted date). Never relative text like `2 days ago` |
| G | URL | `https://www.linkedin.com/jobs/view/<jobId>/` |
| H | Fit score | Overall score plus sub-scores, such as `72 (22/24/12/14)`; blank if JD unavailable |
| I | Strengths | Top 3, separated by ` · ` |
| J | Gaps | Top 3, separated by ` · `; or `JD unavailable` |
| K | Missing keywords | Comma-separated, at most 8 |
| L | Source search | The `name` of the search the collector found it in (the card's own search, never a fixed value) |
| M | Contacts | For jobs that reached `Top jobs` only (see Contacts); blank for others |
| N | Job Ref | Set when the job first enters `Top jobs`; blank for others. Never changed once set |
| O | Resume | Link to the tailored resume PDF, written by the daily-application-pipeline skill |
| P | Analysis | Link to the recruiter analysis Doc, written by the daily-application-pipeline skill |
| Q | JD | Link to the saved job description Doc, written by the daily-application-pipeline skill |
| R | Resume Doc | Link to the tailored resume's editable Google Doc, written by the daily-application-pipeline skill |
| S | Resume Review | Link to the Resume Review Doc, written by the daily-application-pipeline skill |
| T | Rank bonus | Freshness and sponsorship points added to the fit score for ranking, such as `+10 (fresh +5, visa +5)` or `0` (see `two-pass-scoring.md`) |
| U | State | `Open`, `Applied`, `Expired` or `Dealbreaker`. A job with a `Dealbreaker:` gap starts as `Dealbreaker`; every other job starts as `Open` |
| V | Checked | Date its posting was last checked as still open, `YYYY-MM-DD` (see Expiry check) |

Rules:
- Job ID is the unique key. Never write a second row for an ID already in this tab.
- Also skip reposts: never write a row whose repost key matches a row whose Found date is in the last 30 days. Older matches are scored again as new jobs.
- Only append rows, and only fill M to V in place. Never reorder or delete rows. The user may sort or filter the tab in the Sheets UI; always find a row by its Job ID, never by its position.

## Top jobs tab (master sheet)
The best `top_n` (default 25) rows of `Jobs` with State `Open`, ranked by rank score (fit score + bonus, see `two-pass-scoring.md`, freshness counted as of today), best first, ties to the more recent posting. It is rebuilt at the end of every run, so jobs from earlier days stay until they are applied to, expire, or are outranked. Only the first `pipeline_n` (default 10) get resumes. Columns, in exactly this order:

| Column | Header | Value |
|---|---|---|
| A | Job Ref | Jobs N |
| B | Status | `New`. Then `Resume ready` or `Skipped: <reason>` (pipeline). The user changes it to `Applied` (or `Not interested`) |
| C | Fit score | Jobs H |
| D | Title | |
| E | Company | |
| F | Location | |
| G | Job link | Jobs G |
| H | Analysis Link | Jobs P: the recruiter analysis Doc, written by the pipeline. The saved JD Doc is linked at the top of it |
| I | Resume Link | Jobs O: the tailored resume PDF, written by the pipeline |
| J | Score after | Written by the pipeline: the tailored resume's fit score |
| K | PostedDate | `YYYY-MM-DD` |
| L | Applied Date | Blank. The user fills it, or a run fills it with that day's date when it first sees Status `Applied` |
| M | Rank score | Fit score + Jobs T, such as `82 (72 +10)` |
| N | Found | Jobs A, date only: the day the job was first scored |
| O | Days listed | Days since Found, so the user sees which jobs are carried over from earlier days |

Strengths, gaps, keywords and contacts stay in `Jobs` and in the analysis Doc.

**Before rebuilding,** read the current tab and act on what the user changed:
1. **Applied:** for each row whose Status is `Applied` (or anything other than `New`, `Resume ready`, `Skipped: …` or `Not interested`), fill a blank Applied Date with today's date, add the job to `Applied` (below), and set its `Jobs` State to `Applied`.
2. **Not interested:** set its `Jobs` State to `Expired` and add it to `Expired` with Reason `Not interested`, so it never comes back.
3. Keep, by job link, each remaining row's Status and Score after.

Then write the new ranking over rows 2 to `top_n`+1, clear any rows below that left from an older, longer list (columns A to O only), and put the kept values back. A job that drops out keeps its Job Ref and links in `Jobs`, stays `Open`, and comes back if it ranks high enough again.

If `Jobs` has no open job yet, write one row: `No open jobs yet`.

## Applied tab (master sheet)
Columns A to L of `Top jobs`, in the same order, then five more: `Job Ref | Status | Fit score | Title | Company | Location | Job link | Analysis Link | Resume Link | Score after | PostedDate | Applied Date | Next follow-up | Notes | Last update | Email | Posting`. Last update (O) and Email (P) are written by the inbox-sweep skill. Posting (Q) is written by the expiry check: `Open (checked <date>)` or `Closed <date>`. Add missing headers to an older tab.

When a job is marked applied in `Top jobs`: if its Job Ref isn't in `Applied` yet, and no `Applied` row has the same job link or repost key (the inbox-sweep skill may have added it from an email, without a Job Ref), append it with Next follow-up 7 days after Applied Date. If such a row exists without a Job Ref, fill in its Job Ref, Fit score, Analysis Link and Resume Link instead. Never edit other cells of rows in `Applied`: after a row is added, only the user, the inbox-sweep skill (Status forward, Next follow-up, Last update, Email) and the expiry check (Posting) change it.

A row the user adds to `Applied` by hand counts too: if its job link matches a `Jobs` row, set that row's State to `Applied`.

## Expired tab (master sheet)
Jobs that left the list because their posting closed, or because the user marked them `Not interested`, Only append. Columns: `Job Ref | Title | Company | Job link | Fit score | Found | Expired on | Reason | Was`. Reason is `No longer accepting applications`, `Posting removed` or `Not interested`. Was is the Status it had (`New`, `Resume ready`, `Applied` …).

## Expiry check
Every scan run checks whether postings are still open, as `fast-collector.md` describes (`JSA.checkOpen`), for:
- every row of `Top jobs`, and the next 25 open rows of `Jobs` by rank score (so a closed job doesn't move up into the list), and
- every `Applied` row whose Status isn't `Rejected` or `Offer` and whose Posting isn't already `Closed`,
skipping any whose `Jobs` Checked date (V) is today. At most 150 checks a run, oldest Checked date first.

For each result:
- **open:** set `Jobs` V to today (and `Applied` Q to `Open (checked <date>)`).
- **closed** (`No longer accepting applications`) or **removed** (the posting is gone): for an `Open` job, set its State to `Expired`, append it to `Expired`, and leave it out of the rebuilt `Top jobs`. For an applied job, keep its State and Status (a closed posting is not a rejection), set `Applied` Q to `Closed <date>`, and append it to `Expired` with Was `Applied`.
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

Two listings with the same key are the same role. The key is only compared with `Jobs` rows found in the last 30 days, so a role that reopens later is scored again.
- Put the bare number first in Fit score so the column sorts sensibly.
- The user may change Status in `Top jobs`. Columns O to S of `Jobs` and columns H, I and J of `Top jobs` belong to the daily-application-pipeline skill. Leave columns after the last header to the user.

## Contacts
For each of the first `contacts_n` jobs in `Top jobs` whose Contacts are still blank:
1. On its job page, read the "Meet the hiring team" section (or "People you can reach out to") if present: name, title, profile URL.
2. If that gives fewer than 3, open the company's LinkedIn People page with one keyword search for the role's function or for "recruiter" or "talent", and read the first results. One search per job at most.
3. Score each person 1–5 for outreach value: 5 job poster or hiring manager for this role; 4 recruiter or talent partner for this function; 3 likely manager of the team; 2 other recruiter at the company; 1 peer in the same function. Keep the top 3, breaking ties by seniority.
4. Write them in `Jobs` column M as `Name (Title) – score – profile URL`, separated by ` · `, or `None found`.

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
