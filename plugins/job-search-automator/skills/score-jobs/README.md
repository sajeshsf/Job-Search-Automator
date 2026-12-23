# score-jobs

Up: [skills](../README.md)

Runs after the search step and after each reported application. It counts the jobs ready to apply to; when fewer than 10 are, it takes the best `Unscored` jobs from the master sheet's `All jobs` tab, reads their descriptions once (from the company's own site or job board first, otherwise on LinkedIn, read-only), saves them to the `Job Postings` sheet, scores several at once against the CV, looks for other openings at the top companies, and gives Job Refs to the jobs in `Top jobs`. Because it works from the sheet, it can also run alone, and picks up where a cut-off run stopped.

| File | What it holds |
|---|---|
| [SKILL.md](SKILL.md) | The skill's instructions and trigger description. |
| [references/scoring.md](references/scoring.md) | What to record per job, the dealbreaker checks, and how to score batches in parallel with helper agents. |
