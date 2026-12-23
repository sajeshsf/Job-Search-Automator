# score-jobs

Up: [skills](../README.md)

Reads and scores every `Unscored` job whose title matches, usually in the night run, until none is left or morning comes. It works from the full postings saved in the `Job Postings` sheet, scores batches at the same time with helper agents on a lighter model, and gives Job Refs to the jobs in `Top jobs`. Because it works from the sheet, it can also run alone, and picks up where a cut-off run stopped.

| File | What it holds |
|---|---|
| [SKILL.md](SKILL.md) | The skill's instructions and trigger description. |
| [references/scoring.md](references/scoring.md) | What to record per job, the dealbreaker checks, and how to score batches in parallel with helper agents. |
