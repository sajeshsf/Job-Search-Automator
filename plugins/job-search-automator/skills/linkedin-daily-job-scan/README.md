# linkedin-daily-job-scan

Up: [skills](../README.md)

Sweeps the user's saved LinkedIn searches in their own Chrome (read-only), all searches together, asking only for jobs posted since the last run. It quick-scores every card, saves every new one to the master sheet's `All jobs` tab, and archives old rows. The [score-jobs](../score-jobs/README.md) skill then reads and scores the best of them, using the reference files here. It never applies, clicks Apply or messages anyone.

| File | What it holds |
|---|---|
| [SKILL.md](SKILL.md) | The skill's instructions and trigger description. |
| [references/collector.js](references/collector.js) | Read-only in-page collector pasted into a LinkedIn tab: fetches result lists and job descriptions, all searches moving forward together with 2 requests at once and a request budget. |
| [references/fast-collector.md](references/fast-collector.md) | Which searches use `collector.js`, the steps to run it, its pace, and what to do if it fails. |
| [references/two-pass-scoring.md](references/two-pass-scoring.md) | Pass 1 quick score from the card alone, the pass 2 location check, and the rank score (fit plus freshness, visa and Easy Apply bonuses) that orders Top jobs. |
| [references/sponsor-lookup.md](references/sponsor-lookup.md) | How to look up a company's H-1B approvals in the public USCIS data, and the `Sponsors` tab that keeps the results. |
| [references/sponsors.js](references/sponsors.js) | Read-only script for that lookup, pasted into a tab open on the USCIS data page. |
| [references/sheet-and-notification.md](references/sheet-and-notification.md) | Columns of the `All jobs` tab and the `Top jobs`, `Applied`, `Expired` and `To score` views, safe writing, the expiry check, posted dates, repost matching, contacts, and the end-of-run notification. |
| [references/sheet-views.md](references/sheet-views.md) | The formulas behind the Rank score column and the views, and how to install and check them. |
| [references/scheduled-runs.md](references/scheduled-runs.md) | How the scan runs inside the scheduled autopilot: daily schedule, the `Runs` tab, which runs repeat, and long runs. |
