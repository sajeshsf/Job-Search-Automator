# linkedin-daily-job-scan

Up: [skills](../README.md)

Sweeps the user's saved LinkedIn searches in their own Chrome (read-only), all searches together, asking only for jobs posted since the last run. It saves every new card to the master sheet's `All jobs` tab, saves the full posting of each job whose title fits, and archives old rows. The [score-jobs](../score-jobs/README.md) skill then reads and scores them all overnight.

| File | What it holds |
|---|---|
| [SKILL.md](SKILL.md) | The skill's instructions and trigger description. |
| [references/collector.js](references/collector.js) | Read-only in-page collector pasted into a LinkedIn tab: fetches result lists and job descriptions, all searches moving forward together, one request at a time, within a request budget. Also finds postings on companies' public job boards. |
| [references/fast-collector.md](references/fast-collector.md) | Which searches use `collector.js`, the steps to run it, its pace, and what to do if it fails. |
| [references/two-pass-scoring.md](references/two-pass-scoring.md) | Pass 1 quick score from the card alone, the pass 2 location check, and the total score (CV match plus freshness, visa and quick-to-apply points) that orders Top jobs. |
| [references/sponsor-lookup.md](references/sponsor-lookup.md) | How to look up a company's H-1B approvals and green card filings in public data, which companies count as sponsoring, and the `Sponsors` tab that keeps the results. |
| [references/sponsors.js](references/sponsors.js) | Read-only script for that lookup, pasted into a tab open on the USCIS data page. |
| [references/filings.js](references/filings.js) | Read-only script that counts a company's green card (PERM) filings in the public US Department of Labor data, and its positive LMIAs in the Government of Canada's list. |
| [references/sheet-and-notification.md](references/sheet-and-notification.md) | Columns of the `All jobs` tab and the `Top jobs`, `Applied` and `Expired` views, safe writing, closed postings, posted dates, repost matching, contacts, and the end-of-run notification. |
| [references/sheet-views.md](references/sheet-views.md) | The formulas behind the Total score column and the views, and how to install and check them. |
| [references/scheduled-runs.md](references/scheduled-runs.md) | How the scan runs inside the scheduled autopilot: daily schedule, the `Runs` tab, which runs repeat, and long runs. |
