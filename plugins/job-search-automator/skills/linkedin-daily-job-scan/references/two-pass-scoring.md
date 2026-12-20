# Quick score (pass 1)

Score each job card from 0 to 100 using only the card's title, company, location and posted date, against the target profile taken from the CV. Be consistent: the same card always gets the same score.

The collector (`fast-collector.md`) computes this score as code from the profile patterns Claude gives it. Score by hand only for cards from page searches.

| Part | Points | How |
|---|---|---|
| Title match | 0–40 | 40 if the title names the same role family and function as the CV's current or target titles (for example "Head of Firmware" against "Firmware Engineering Manager"). 25 for an adjacent function (for example "Embedded Systems Architect"). 10 if only the domain word matches. 0 if it's unrelated. |
| Seniority match | 0–25 | 25 if the title's level matches the CV's level or one step up. 15 for one step down. 5 for two or more steps away. Read the level from words such as Intern, Junior, Senior, Staff, Principal, Lead, Manager, Head, Director, VP. |
| Domain words | 0–20 | Up to 20 for core domains or technologies from the CV that appear in the title, such as "embedded", "firmware", "payments" or "Kubernetes". |
| Location fit | 0–10 | From the `locations`, `work_mode` and `relocation` settings (the CV's location only when `locations` is blank). 10 if it's in a target or relocation place, or remote where they accept remote. 0 if it's clearly outside all of them. |
| Freshness | 0–5 | 5 if posted within 3 days, 3 within 7 days, otherwise 0. |

Profile dealbreakers visible on the card (for example a location or contract type the user rules out) set the quick score to 0.

Ties: prefer the more recent posting, then the search listed first in Settings.

The quick score chooses which jobs to read in full. It is written to `All jobs` only on Quick rows, as `<score> (card)` with Score type `Quick`, and never ranks a job in `Top jobs`.

# Location check (pass 2)

After reading the JD, take the job's real place and work mode from the JD and LinkedIn's criteria, not only the card. It is a **location dealbreaker** if:
- it is hybrid or on-site, and its place is neither in `locations` nor a relocation place (with `relocation` `yes`, any place in the countries named in `locations`), or
- its work mode isn't in `work_mode` (for example on-site only, for a user who accepts only remote), or
- it is remote but only from a country the user can't work from.
Add `Dealbreaker: location (<place>, <mode>)` first in Gaps, cap the fit score at 40 and keep the job out of `Top jobs`, the same as a work-authorization dealbreaker. If the place or mode isn't clear, it's not a dealbreaker.

# Rank score (Top jobs order)

The fit score stays the pure CV-to-JD match. The `Top jobs` tab is ordered by **rank score** = fit score + bonus, where the bonus is:

| Bonus | Points |
|---|---|
| Freshness, from Posted, counted on the day of the ranking | +5 posted today or yesterday, +3 within 3 days, +1 within 7 days |
| Sponsorship | +5 when `work_authorization` says the user needs sponsorship and a JD `flags` line says the employer sponsors visas or H-1B, or accepts candidates who need sponsorship (for example "H-1B sponsorship available", "we sponsor visas", "open to transfer"). Never for a line that says it doesn't. |

Write the bonus in `All jobs` column Y as text, such as `fresh 5, visa 5`, `fresh 3` or blank. Never start it with `+` or `=`: Sheets reads that as a formula and shows `#ERROR!`. The rank score itself is column AI, a formula (see `sheet-views.md`) that recounts freshness from Posted every day and adds 5 when Y contains `visa`, so the run never has to recount it. Ties: higher fit score, then more recent posting.
