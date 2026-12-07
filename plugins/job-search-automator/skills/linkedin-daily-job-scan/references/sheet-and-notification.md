# Sheet layout and notification format

## Tracker tab columns
Write this header row when creating the tab, in this order (columns A to N). If the tab exists without the N header, add it.

| Column | Header | Value |
|---|---|---|
| A | Date found | Run date, `YYYY-MM-DD`, in the user's local time zone |
| B | Job ID | LinkedIn job ID (digits only, stored as text so it is not rounded) |
| C | Title | Job title as listed |
| D | Company | Company name |
| E | Location | Location as listed, including Remote / Hybrid if shown |
| F | Posted | Posted date as LinkedIn shows it, such as `2 days ago` |
| G | URL | `https://www.linkedin.com/jobs/view/<jobId>/` |
| H | Fit score | Overall score plus sub-scores, such as `72 (22/24/12/14)`; blank if JD unavailable |
| I | Strengths | Top 3, separated by ` · ` |
| J | Gaps | Top 3, separated by ` · `; or `JD unavailable` |
| K | Missing keywords | Comma-separated, at most 8 |
| L | Source search | The `name` of the search it came from |
| M | Status | `New` |
| N | Contacts | Up to 3 people to reach out to, for top-N jobs only: `Name (Title) – score – profile URL`, separated by ` · `; `None found` if none; blank for jobs outside the top N |

Rules:
- Treat Job ID (column B) as the unique key. Never write a second row for an ID already present.
- Put the bare number first in Fit score so the column sorts sensibly.
- The user (and later skills such as an application tracker) may change Status and add columns to the right of M. Never overwrite or reorder columns A to N, and never touch columns after N. Column O (Application folder) belongs to the daily-application-pipeline skill.

## Push notification
Push notifications are one line, under 200 characters, no markdown, so links to every job do not fit. Put the top matches (title, company, score) in the notification, then the sheet link. Shorten titles and drop matches from the end to stay under 200 characters, but always keep the sheet link. The full top-N with job links goes in the run's final message.

Normal run:
```
LinkedIn scan: 9 new. 84 Head of FW @ Acme; 79 Embedded Lead @ Beta; 71 FW Architect @ Gamma. Sheet: <url>
```

No new jobs:
```
LinkedIn scan: no new jobs today. Sheet: <url>
```

Stopped early:
```
LinkedIn scan stopped at "<search name>": LinkedIn asked for verification. Sign in or verify in Chrome, then re-run.
```

## Final message (top-N table)
```
| # | Score | Title | Company | Location | Top contact | Link |
```
Follow with: searches run, listings seen, new jobs scored, JD unavailable count, and the sheet link.
