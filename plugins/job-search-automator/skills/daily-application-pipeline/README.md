# daily-application-pipeline

Up: [skills](../README.md)

Runs after each scoring. For the first `pipeline_n` (10) jobs in the master sheet's `Top jobs` view, it first makes every missing tailored resume (PDF plus editable Google Doc) and saves the JD, so they are ready to apply to, then saves a recruiter analysis and a Resume Review for each in that day's Drive folder, named with the job's Job Ref. Very similar jobs at the same company share one resume ([rules](../../references/company-groups.md)). It never applies.

| File | What it holds |
|---|---|
| [SKILL.md](SKILL.md) | The skill's instructions and trigger description. |
| [references/analysis-template.md](references/analysis-template.md) | Fixed layout of the `- Analysis` Doc (overall fit, section scores, gaps, verdict, contacts). About 2 pages, max 4. |
| [references/resume-review-template.md](references/resume-review-template.md) | Fixed layout of the `- Resume Review` Doc: revised fit and gap, CV content left out, why each line is on the resume, keyword audit, interview Q&A. About 4 pages, max 6. |
| [references/reports.md](references/reports.md) | What the pipeline writes per job, how files are named, and the sheet columns this skill owns. |
