# Sheet layout and notification format

## All Jobs tab (master sheet)
Write this header row when creating the tab, in this order (columns A to P). If the tab exists without the later headers, add them. Only deep-scored jobs get a row; swept cards that were not deep-scored are not written.

| Column | Header | Value |
|---|---|---|
| A | Date found | Run date, `YYYY-MM-DD`, in the user's local time zone |
| B | Job ID | LinkedIn job ID (digits only, stored as text so it is not rounded) |
| C | Title | Job title as listed |
| D | Company | Company name |
| E | Location | Location as listed, including Remote / Hybrid if shown |
| F | Posted | Actual posted date, `YYYY-MM-DD`, worked out from the run date (see below). Never relative text like `2 days ago` |
| G | URL | `https://www.linkedin.com/jobs/view/<jobId>/` |
| H | Fit score | Overall score plus sub-scores, such as `72 (22/24/12/14)`; blank if JD unavailable |
| I | Strengths | Top 3, separated by ` · ` |
| J | Gaps | Top 3, separated by ` · `; or `JD unavailable` |
| K | Missing keywords | Comma-separated, at most 8 |
| L | Source search | The `name` of the search it came from |
| M | Status | `New` |
| N | Contacts | Up to 3 people to reach out to, for the top `contacts_n` jobs only (see Contacts): `Name (Title) – score – profile URL`, separated by ` · `; `None found` if none; blank for other jobs |
| O | Resume | Link to the tailored resume Doc, written by the daily-application-pipeline skill |
| P | Job Ref | The day's Job Ref (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`) for jobs in the day's top `top_n`; blank for others |

Rules:
- Treat Job ID (column B) as the unique key. Never write a second row for an ID already present.
- Also skip reposts: never write a row whose repost key matches a row found in the last 60 days.

## Daily Tracker (one sheet per day)
A Google Sheet named `<YYYY-MM-DD> Tracker` in that day's folder, holding the top `top_n` jobs, ranked. Header row:

| Column | Header | Value |
|---|---|---|
| A | Job Ref | `DDMMYYYYHHMMxx_`, see `drive-layout.md` |
| B | Rank | 1 to `top_n` |
| C | Fit score | Same as All Jobs column H |
| D | Title | |
| E | Company | |
| F | Location | |
| G | Posted | `YYYY-MM-DD` |
| H | Job link | `https://www.linkedin.com/jobs/view/<jobId>/` |
| I | Strengths | Same as All Jobs column I |
| J | Gaps | Same as All Jobs column J |
| K | Contacts | Same as All Jobs column N |
| L | Resume | Written later by the daily-application-pipeline skill: link to the tailored resume Doc |
| M | Score after | Written later by the pipeline: the tailored resume's fit score |
| N | Status | `New`. The user may change it, for example to `Applied` |

If the scan finds no new scored jobs, still create the folder and the sheet, with one row: `No new jobs on <date>`.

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

Two listings with the same key are the same role. The key is only compared with rows found in the last 60 days, so a role that genuinely reopens months later is scored again.
- Put the bare number first in Fit score so the column sorts sensibly.
- The user may change Status. Never overwrite or reorder columns A to P. Column O belongs to the daily-application-pipeline skill. Leave anything after P to the user.

## Contacts
For each of the top `contacts_n` jobs:
1. On its job page, read the "Meet the hiring team" section (or "People you can reach out to") if present: name, title, profile URL.
2. If that gives fewer than 3, open the company's LinkedIn People page with one keyword search for the role's function or for "recruiter" or "talent", and read the first results. One search per job at most.
3. Score each person 1–5 for outreach value: 5 job poster or hiring manager for this role; 4 recruiter or talent partner for this function; 3 likely manager of the team; 2 other recruiter at the company; 1 peer in the same function. Keep the top 3, breaking ties by seniority.
4. Write them in column N as `Name (Title) – score – profile URL`, separated by ` · `, or `None found`. Leave N blank for jobs outside the top `contacts_n`.

## Notification
One line, under 200 characters, no markdown:
```
LinkedIn scan: 25 ranked today from 2,140 jobs. Top: 84 Head of FW @ Acme; 79 Embedded Lead @ Beta; 71 FW Architect @ Gamma. <tracker url>
```
No new jobs:
```
LinkedIn scan: no new jobs today from 1,980 checked. <tracker url>
```
Stopped early:
```
LinkedIn scan stopped at "<search name>": LinkedIn asked for verification. Verify in Chrome, then run the scan again.
```

## Final message
```
| Job Ref | Score | Title | Company | Location | Top contact | Link |
```
Then: cards read, new cards, deep-scored, reposts skipped, JD unavailable, and links to the day's folder and Tracker.
