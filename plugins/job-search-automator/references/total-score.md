# Total score

Every scored job has one **Total score** from 0 to 100 (Sam, 2026-12-23), and `Top jobs` is ordered by it. Its parts:

| Part | Points |
|---|---|
| CV match | The CV fit (0 to 100, the pure CV-to-JD match) scaled to the `cv_points` setting, default 80. With 60, a CV fit of 74 gives 44 points |
| Sponsorship | Only when `work_authorization` says the user needs sponsorship. The run writes a **level** from 0 to 10 after `visa` in AA; the formula scales it to `sponsorship_points` (default 10, so the level is the points). The levels come from the `visa_points` setting (default `10; 6; 3`; the settings list says how to read an older value or a date), the highest one that applies: **10** the posting says it sponsors or accepts candidates who need it; **6** the posting is silent and the company had 10 or more H-1B approvals in the latest fiscal year; **3** the same with 1 to 9 approvals. Jobs in Canada have their own levels, below. **+2** on a company-record level (never on a posting level) for a company with `yes` under `Both countries` in `Companies of Interest` |
| Remote | `remote_points` (default 0) for a job that can be done fully from home in the country the user prefers |
| Leadership | `leadership_points`, two numbers (default none): head, director, VP, chief or manager titles; lead, founding or supervisor titles |
| Near home | `near_points`, two numbers (default none), for a place in `near_places` or `near_places_2`. Not added to a remote job |
| Quick to apply | `easy_apply_points` setting (default 5, `0` for off) when Apply type (F) is `Resume Only`. Use `0` for a user who applies on company sites first. A blank Apply type gets none, so fill it for every job read |
| New posting, from Posted, counted today, or on the Applied Date for a job applied to | +5 posted today or yesterday, +3 within 3 days, +1 within 7 days |

The user's priorities decide the settings, the most important one getting the most points, and all the parts together should add up to 100. Example for "visa first, then remote, then leadership, then near home": `cv_points` 60, `sponsorship_points` 18, `remote_points` 10, `leadership_points` `7; 4`, `near_points` `4; 2`, `easy_apply_points` 0, and 5 for a new posting (remote and near home are never both given). A user with no such priorities keeps the defaults. Never change these settings without the user asking for it. A search's place in Settings never adds points, and travel the user accepts is never a gap.

How to choose the sponsorship level:
- **Posting:** a JD `flags` line that clearly says yes, such as "H-1B sponsorship available", "we sponsor visas" or "H-1B transfers welcome". A line that asks "will you need sponsorship?", or says it depends, is neither yes nor no: use the company's record. A line that says no is a `Dealbreaker: work authorization`, whatever the company's record.
- **Company record:** take it from `Sponsors` or the `Companies of Interest` file, or look it up, with the `sponsor-lookup` skill. It covers H-1B only, so use it only when `work_authorization` names H-1B, and only for a job located in the US (or remote in the US). For any other visa or country, only the posting level counts.
- **Jobs in Canada**, when the user would need a work permit there: **10** the posting offers a permit or relocation with sponsorship; **6** the employer has approvals in the Global Talent Stream (two-week processing, used by established tech employers); **3** it has other positive LMIAs, or 10 or more H-1B filings in the US (a large international employer). Take the counts from `Companies of Interest`. Write `visa 6 (5 Global Talent Stream approvals)`.
- **Both countries:** an employer in the user's field that operates in the US and Canada keeps a later transfer inside the company open. Write `visa 8 (655 filings FY2026, both countries)`.
- **No record found** means unknown, not "doesn't sponsor": no points and no penalty.
- These are signs that a company sponsors, not a promise that it will for this job. Say so if you describe them to the user.

**Remote mark:** for every job read in full, when its location or its text mentions remote work, add `remote (posting)` or `not remote` at the end of AA. It is remote only when the posting says the role itself is remote, or remote is one of the choices, in the country the user prefers. Hybrid, days in an office, "remote-friendly company", or a remote flag on the job board with a city office in the text are `not remote`. Nothing about remote: no mark.

Write the bonus in Rank bonus (column AA of `All jobs`) as text, such as `fresh 5, visa 10 (posting)`, `visa 6 (57 approvals FY2026), remote (posting)`, `not remote` or blank. Leadership, near-home and quick-to-apply points are not written there: the formula takes them from the title, the location and Apply type. Keep the marks that are there when you rewrite it. Always write `visa`, one space, then the points. Never start it with `+` or `=`: Sheets reads that as a formula and shows `#ERROR!`. The Total score itself is column D, a formula that the `tracker-sheet` skill installs. It scales the CV fit in AK, recounts freshness from Posted every day, and adds the other parts, so a skill never writes or recounts it. Ties: higher CV fit, then more recent posting.

**Without a sheet,** work the same parts out by hand for each job and show the table `Rank | Job | CV match | Bonus points | Total`, naming what each bonus is for. Leave out the parts the user hasn't said they care about, and scale the CV match so the best possible total stays 100.
