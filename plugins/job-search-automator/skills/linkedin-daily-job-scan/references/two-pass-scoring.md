# Quick score (pass 1)

Score each job card from 0 to 100 using only the card's title, company, location and posted date, against the target profile taken from the CV. Be consistent: the same card always gets the same score.

The collector (`fast-collector.md`) computes this score as code from the profile patterns Claude gives it. Score by hand only for cards from page searches.

| Part | Points | How |
|---|---|---|
| Title match | 0–40 | 40 if the title names the same role family and function as the CV's current or target titles (for example "Head of Firmware" against "Firmware Engineering Manager"). 25 for an adjacent function (for example "Embedded Systems Architect"). 10 if only the domain word matches. 0 if it's unrelated. |
| Seniority match | 0–25 | 25 if the title's level matches the CV's level or one step up. 15 for one step down. 5 for two or more steps away. Read the level from words such as Intern, Junior, Senior, Staff, Principal, Lead, Manager, Head, Director, VP. |
| Domain words | 0–20 | Up to 20 for core domains or technologies from the CV that appear in the title, such as "embedded", "firmware", "payments" or "Kubernetes". |
| Location fit | 0–10 | 10 if it's in a location the user targets, or remote where they accept remote. 0 if it's clearly outside every target location. |
| Freshness | 0–5 | 5 if posted within 3 days, 3 within 7 days, otherwise 0. |

Profile dealbreakers visible on the card (for example a location or contract type the user rules out) set the quick score to 0.

Ties: prefer the more recent posting, then the search listed first in Settings.

The quick score is only for choosing which jobs to read in full. Never write it to the sheet as the fit score.
