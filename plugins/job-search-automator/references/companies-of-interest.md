# Companies of Interest

A separate Google Sheet in the `Job Search Automator` folder that lists the employers whose openings are looked up first, every day, on the web (Sam, 2026-12-23). The user can add, remove or switch off companies at any time; each run reads the file fresh. For a user who needs a work permit it holds the companies that sponsor one. Anyone else can list the companies they want to work for; an empty or missing file just means this step has nothing to do.

## Layout
Spreadsheet name `Companies of Interest`, one tab `Companies`, header in row 1 (frozen), one row per company:

| Column | Header | Value |
|---|---|---|
| A | Company | As LinkedIn or its postings show it |
| B | Search | `yes` or `no`. Blank means yes. The user's: a run never changes it |
| C | H-1B filings | Approved or certified H-1B filings in the latest full fiscal year, from USCIS or the US Department of Labor |
| D | PERM filings | Certified green card filings in that year, from the Department of Labor: the step before most employer I-140s |
| E | US year | The fiscal year of C and D |
| F | Canada LMIAs | Positive LMIAs in the latest 4 quarters, all streams, from the Government of Canada |
| G | Global Talent Stream | How many of those are in the Global Talent Stream |
| H | Canada latest quarter | Such as `2026Q2` |
| I | Job board | `greenhouse/<name>`, `lever/<name>` or `ashby/<name>`, the link to its careers page, or `none` when it was looked for and has no public board. Blank when not looked for yet |
| J | Last searched | `YYYY-MM-DD`: the last look at its board or, for a company with `none` in I, the last web search |
| K | Notes | The user's: a run never writes it |
| L | Both countries | `yes` for an employer in the user's field that operates in the US and in Canada, which keeps a transfer inside the company open. Used only when the user looks in both. Worth 2 sponsorship levels (`rank-jobs`). The user can change it; a run fills only a blank cell of a company it adds, from what the company's own site or its counts show, and leaves it blank when unsure |

Find columns by their header, not their letter. "A company of interest" everywhere else means a row here whose Search isn't `no`. Match names as the company part of the repost key does.

## The two groups
The counts decide the group, so no column is needed for it. Group 1 always comes before group 2 (Sam, 2026-12-23):
1. **Group 1:** C and D both above 0 (sponsors H-1B and files for green cards), and every company the user added without counts.
2. **Group 2, Canada:** any other company with F or G above 0. It counts only for jobs in Canada: a job of such a company elsewhere is treated like any other job.

A company that qualifies for both is in group 1.

Who changes it: `employer-list` adds companies and counts, `job-board-search` fills Job board and Last searched. The user can change anything.
