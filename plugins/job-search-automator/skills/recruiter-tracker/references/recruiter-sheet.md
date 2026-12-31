# The Recruiters tab

A tab of the Google Sheet `Networking` in the user's `Job Search Automator` folder (before v0.38: the separate file `Recruiter Tracker`). A person is listed here or in `People at companies`, never in both. If the tab exists with other columns, keep its columns and find them by header.

## Tab `Recruiters`: one row per person

| Column | Content |
|---|---|
| Send order | 1, 2, 3... by rating when added |
| Name | As the source gives it |
| Title | As the source gives it |
| Company | The employer or agency |
| Type | `In-house` or `Agency` |
| Area | The field and place they recruit for, as a page says. Blank when no page does |
| Rating | 0 to 100, the sum of the parts below |
| Why | One line |
| Connection note | Ready to paste |
| Link | Profile or page |
| Status | `To send` when added. The user changes it to `Sent`, `Connected`, `Replied` or `Skip` |
| Date sent, Follow up on | The user's |
| Check first | What to check before sending, such as an old source |
| Source | The page that names them |
| Found on | `YYYY-MM-DD` |

Then one column for each part of the rating.

## The rating
How likely this person is to lead to a job for this user. Six parts, 100 points in all:

| Part | Points | Full points when |
|---|---|---|
| Role match | 40 | they recruit for exactly the user's field and level. Half for the same field at another level, a quarter for engineering or the user's profession in general |
| Location | 20 | they recruit where the user wants to work, or for remote jobs the user can take |
| Openings now | 15 | their company has open jobs that fit the user, such as jobs in `Top jobs` |
| Company fit | 10 | the company's field is close to the user's work |
| Level | 10 | they place people at the user's level, such as leaders for a leader |
| Connection | 5 | a first-degree connection, or one in common that a page shows |

**When the user needs a work permit,** sponsorship comes first: give 30 points for a company with a public record of sponsoring (the counts in `Sponsors` or `Companies of Interest`), 15 for a small record, 0 when none is known, and scale the other six parts down to 70 in all. An agency gets sponsorship points only when a page says it places people who need a permit.

The user can change the parts: write the ones used in a second tab, `How it is rated`, and use those from then on. The rating is a judgement for ordering the list. Tell the user so.
