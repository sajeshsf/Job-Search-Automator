# Quick score

Score each job card from 0 to 100 using only the card's title, company, location and posted date, against the target profile taken from the CV. Be consistent: the same card always gets the same score.

The collector (`collector.md`) computes this score as code from the profile patterns Claude gives it. Score by hand only for cards from page searches.

| Part | Points | How |
|---|---|---|
| Title match | 0–40 | 40 if the title names the same role family and function as the CV's current titles or the roles in the user's `search` rows that the CV supports (for example "Head of Firmware" against "Firmware Engineering Manager"). 25 for an adjacent function (for example "Embedded Systems Architect"). 10 if only the domain word matches. 0 if it's unrelated. |
| Seniority match | 0–25 | 25 for any level the user is looking for: from the lowest to the highest among the CV's level and the titles in the `search` rows, all worth the same. If the searches name no level, the CV's level or one step up. 15 for one step below that range. 5 for anything else. Read the level from words such as Intern, Junior, Senior, Staff, Principal, Lead, Manager, Head, Director, VP. |
| Domain words | 0–20 | Up to 20 for core domains or technologies from the CV that appear in the title, such as "embedded", "firmware", "payments" or "Kubernetes". |
| Location fit | 0–10 | From the `locations`, `work_mode` and `relocation` settings (the CV's location only when `locations` is blank). 10 if it's in a target or relocation place, or remote where they accept remote. 0 if it's clearly outside all of them. |
| Freshness | 0–5 | 5 if posted within 3 days, 3 within 7 days, otherwise 0. |

Only a title that is clearly not wanted (an internship, another field) sets the quick score to 0. A company, a place or sponsorship never does: those are judged from the full posting.

Ties: prefer the more recent posting, then the search listed first in Settings.

The quick score only helps set the reading order: every job whose title matches is read in full, whatever its quick score (`${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`). It is written only to the Estimate column (AL) of `All jobs`, never to a score column, and never ranks a job in `Top jobs`.
