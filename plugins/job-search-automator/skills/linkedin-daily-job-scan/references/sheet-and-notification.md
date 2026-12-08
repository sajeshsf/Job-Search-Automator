# Sheet layout and notification format

## Tracker tab columns
Write this header row when creating the tab, in this order (columns A to N). If the tab exists without the N header, add it. Only deep-scored jobs get a row; swept cards that were not deep-scored are not written.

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

Rules:
- Treat Job ID (column B) as the unique key. Never write a second row for an ID already present.
- Also skip reposts: never write a row whose repost key matches a row found in the last 60 days.

## Today tab
The user's daily top list, rewritten by every scan that finishes. Header row:

| Column | Header | Value |
|---|---|---|
| A | Rank | 1 to `top_n` |
| B | Fit score | Same as the tracker's column H |
| C | Title | |
| D | Company | |
| E | Location | |
| F | Posted | `YYYY-MM-DD` |
| G | URL | Job link |
| H | Top contact | First contact from column N, or blank |
| I | Date found | Run date |

Clear rows 2 and below (values only), then write the new rows. Never touch the header. Status lives in the tracker tab, not here, so the user's edits there are never lost.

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
- The user (and later skills such as an application tracker) may change Status and add columns to the right of M. Never overwrite or reorder columns A to N, and never touch columns after N. Column O (Application folder) belongs to the daily-application-pipeline skill.

## Contacts
For each of the top `contacts_n` jobs:
1. On its job page, read the "Meet the hiring team" section (or "People you can reach out to") if present: name, title, profile URL.
2. If that gives fewer than 3, open the company's LinkedIn People page with one keyword search for the role's function or for "recruiter" or "talent", and read the first results. One search per job at most.
3. Score each person 1–5 for outreach value: 5 job poster or hiring manager for this role; 4 recruiter or talent partner for this function; 3 likely manager of the team; 2 other recruiter at the company; 1 peer in the same function. Keep the top 3, breaking ties by seniority.
4. Write them in column N as `Name (Title) – score – profile URL`, separated by ` · `, or `None found`. Leave N blank for jobs outside the top `contacts_n`.

## Notification
One line, under 200 characters, no markdown:
```
LinkedIn scan: 25 ranked today from 2,140 jobs. Top: 84 Head of FW @ Acme; 79 Embedded Lead @ Beta; 71 FW Architect @ Gamma. <sheet url>
```
No new jobs:
```
LinkedIn scan: no new jobs today from 1,980 checked. <sheet url>
```
Stopped early:
```
LinkedIn scan stopped at "<search name>": LinkedIn asked for verification. Verify in Chrome, then run the scan again.
```

## Final message
```
| # | Score | Title | Company | Location | Top contact | Link |
```
Then: cards read, new cards, deep-scored, reposts skipped, JD unavailable, and the sheet link.
