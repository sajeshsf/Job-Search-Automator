# Sheet layout and notification format

The day's sheet is `<YYYY-MM-DD> Jobs` in the day's folder, with two tabs. Find it before creating it: every run of the day uses the same sheet (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`).

## All jobs tab (day's sheet)
Every job deep-scored that day, appended by each run. Swept cards that were not deep-scored are not written. Write this header row when creating the tab (columns A to T; add T to an older tab that stops at S):

| Column | Header | Value |
|---|---|---|
| A | Found | Run start, `YYYY-MM-DD HH:MM`, user's local time |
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
| L | Source search | The `name` of the search it came from |
| M | Contacts | For jobs that reached the top list only (see Contacts); blank for others |
| N | Job Ref | Set when the job first enters the top list; blank for others. Never changed once set |
| O | Resume | Link to the tailored resume PDF, written by the daily-application-pipeline skill |
| P | Analysis | Link to the recruiter analysis Doc, written by the daily-application-pipeline skill |
| Q | JD | Link to the saved job description Doc, written by the daily-application-pipeline skill |
| R | Resume Doc | Link to the tailored resume's editable Google Doc, written by the daily-application-pipeline skill |
| S | Resume Review | Link to the Resume Review Doc (the tailored resume judged against the JD, with interview prep), written by the daily-application-pipeline skill |
| T | Rank bonus | Freshness and sponsorship points added to the fit score for ranking, such as `+10 (fresh +5, visa +5)` or `0` (see `two-pass-scoring.md`) |

Rules:
- Job ID is the unique key. Never write a second row for an ID already in this tab, or in the `All jobs` tab of any of the last 7 days' sheets.
- Also skip reposts: never write a row whose repost key matches a row in those same tabs.
- Only append rows, and only fill M to T in place. Never reorder or delete rows.

## Top jobs tab (day's sheet)
Called `Top 10` before v0.13.0: rename it to `Top jobs` when a run first writes to it, and read either name.

The best `top_n` (default 25) of everything in today's `All jobs` with no `Dealbreaker:` gap, ranked by rank score (fit score + bonus, see `two-pass-scoring.md`), best first, topped up from the previous day on a slim day (see the skill's Step 7). Only the first `pipeline_n` (default 10) get resumes. Rebuilt at the end of every run. Write the columns in exactly this order, with these headers:

| Column | Header | Value |
|---|---|---|
| A | Job Ref | All jobs N |
| B | Status | `New`. Then `Resume ready` or `Skipped: <reason>` (pipeline). The user may change it, for example to `Applied` |
| C | Fit score | All jobs H |
| D | Title | |
| E | Company | |
| F | Location | |
| G | Job link | All jobs G |
| H | Analysis Link | All jobs P: the recruiter analysis Doc, written by the pipeline. The saved JD Doc is linked at the top of it |
| I | Resume Link | All jobs O: the tailored resume PDF, written by the pipeline |
| J | Score after | Written by the pipeline: the tailored resume's fit score |
| K | PostedDate | `YYYY-MM-DD` |
| L | Applied Date | Blank. The user fills it, or a run fills it with that day's date when it first sees Status `Applied` |
| M | Rank score | Fit score + All jobs T, such as `82 (72 +10)` |
| N | Found | Today's jobs: blank. A job carried over on a slim day: `From <YYYY-MM-DD>`, the day of its sheet |

Strengths, gaps, keywords and contacts stay in `All jobs` and in the analysis Doc.

**Rebuilding without losing anything:** before rewriting, read the current tab and keep, by job link, each row's Status, Score after and Applied Date. Then write the new ranking over rows 2 to `top_n`+1, clear any rows below that left from an older, longer list (only columns A to N), and put those kept values back for jobs still in the list. A job that drops out keeps its Job Ref, Analysis and Resume links in `All jobs`. If a job the user marked (Status other than `New`, `Resume ready` or `Skipped: …`) would drop out, add it to the master `Applied` tab first, as described below.

If no job has been scored today yet, write one row: `No new jobs yet on <date>`.

## Applied tab (master sheet)
The only job rows in the master sheet. Same columns as `Top jobs`, in the same order, then four more: `Job Ref | Status | Fit score | Title | Company | Location | Job link | Analysis Link | Resume Link | Score after | PostedDate | Applied Date | Next follow-up | Notes | Last update | Email`. Last update (O) and Email (P) are written by the inbox-sweep skill; add them to the header if an older tab lacks them.

At the start of every scan run, look at the `Top jobs` tabs of the last 7 days' sheets. For each row whose Status the user set to `Applied` (or anything other than `New`, `Resume ready` or `Skipped: …`): if Applied Date is blank, fill it with today's date in that `Top jobs` row. If its Job Ref isn't in `Applied` yet, and no `Applied` row has the same job link or repost key (the inbox-sweep skill may have added it from an email, without a Job Ref), append it with Next follow-up 7 days after Applied Date. If such a row exists without a Job Ref, fill in its Job Ref, Fit score, Analysis Link and Resume Link instead. Never edit other cells of rows in `Applied`: after a row is added, only the user and the inbox-sweep skill (Status forward, Next follow-up, Last update, Email) change it.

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

Two listings with the same key are the same role. The key is only compared with the last 7 days' sheets, the same window as the searches, so a role that reopens later is scored again.
- Put the bare number first in Fit score so the column sorts sensibly.
- The user may change Status in `Top jobs`. Columns O to S of `All jobs` and columns H, I and J of `Top jobs` belong to the daily-application-pipeline skill. Leave columns after the last header to the user.

## Contacts
For each job in the top list (up to `contacts_n`) whose Contacts are still blank:
1. On its job page, read the "Meet the hiring team" section (or "People you can reach out to") if present: name, title, profile URL.
2. If that gives fewer than 3, open the company's LinkedIn People page with one keyword search for the role's function or for "recruiter" or "talent", and read the first results. One search per job at most.
3. Score each person 1–5 for outreach value: 5 job poster or hiring manager for this role; 4 recruiter or talent partner for this function; 3 likely manager of the team; 2 other recruiter at the company; 1 peer in the same function. Keep the top 3, breaking ties by seniority.
4. Write them in All jobs column M as `Name (Title) – score – profile URL`, separated by ` · `, or `None found`.

## Notification
One line, under 200 characters, no markdown:
```
LinkedIn scan: 18 new jobs scored (61 today). Top: 84 Head of FW @ Acme; 79 Embedded Lead @ Beta; 71 FW Architect @ Gamma. <sheet url>
```
No new jobs:
```
LinkedIn scan: no new jobs this run from 1,980 checked. <sheet url>
```
Stopped early:
```
LinkedIn scan stopped at "<search name>": LinkedIn asked for verification. Verify in Chrome, then run the scan again.
```

## Final message
```
| Job Ref | Score | Title | Company | Location | Top contact | Link |
```
The table is the first 10 of `Top jobs` after this run, then one line with how many more are in the tab. Then: cards read, new cards, deep-scored, reposts skipped, JD unavailable, and links to the day's folder and sheet.
