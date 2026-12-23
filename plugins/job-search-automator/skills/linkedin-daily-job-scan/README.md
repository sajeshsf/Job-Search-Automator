# linkedin-daily-job-scan

Up: [skills](../README.md)

Sweeps the user's saved LinkedIn searches in their own Chrome (read-only), quick-scores every card, saves every new card to the master sheet's `All jobs` tab, deep-scores the most promising 75 with the alignment-review rubric, gives Job Refs to the jobs in the `Top jobs` view (a live view of `All jobs`), checks for closed postings, looks for other openings at the top companies, and archives old rows. It never applies, clicks Apply or messages anyone.

| File | What it holds |
|---|---|
| [SKILL.md](SKILL.md) | The skill's instructions and trigger description. |
| [references/collector.js](references/collector.js) | Read-only in-page collector pasted into a LinkedIn tab: fetches result lists and job descriptions, 2 searches at a time. |
| [references/fast-collector.md](references/fast-collector.md) | Which searches use `collector.js`, the steps to run it, its pace, and what to do if it fails. |
| [references/two-pass-scoring.md](references/two-pass-scoring.md) | Pass 1 quick score from the card alone, the pass 2 location check, and the rank score (fit plus freshness and visa bonuses) that orders Top jobs. |
| [references/sponsor-lookup.md](references/sponsor-lookup.md) | How to look up a company's H-1B approvals in the public USCIS data, and the `Sponsors` tab that keeps the results. |
| [references/sponsors.js](references/sponsors.js) | Read-only script for that lookup, pasted into a tab open on the USCIS data page. |
| [references/sheet-and-notification.md](references/sheet-and-notification.md) | Columns of the `All jobs` tab and the `Top jobs`, `Applied` and `Expired` views, safe writing, the expiry check, posted dates, repost matching, contacts, and the end-of-run notification. |
| [references/sheet-views.md](references/sheet-views.md) | The formulas behind the Rank score column and the three views, and how to install and check them. |
| [references/scheduled-runs.md](references/scheduled-runs.md) | How the scan runs inside the scheduled autopilot: daily schedule, the `Runs` tab, which runs repeat, and long runs. |
