# skills/

Up: [plugin README](../README.md)

One folder per skill. Each holds a `SKILL.md` (the instructions Claude loads, with a `name` and trigger `description` in its frontmatter) and, where the skill needs long detail, a `references/` folder. Each folder's README lists its files.

| Skill | What it does |
|---|---|
| [setup-daily-scan](setup-daily-scan/README.md) | One-time onboarding: CV, location preference, LinkedIn searches built from the CV, Drive folder and master sheet, test scan, sample resumes, and the daily schedule. |
| [daily-autopilot](daily-autopilot/README.md) | The scheduled runs: an evening search that saves every matching posting, analysis overnight and in small daytime batches that scores them all and makes the top resumes, a daily housekeeping run for the inbox and network, and the refill after an application. |
| [linkedin-daily-job-scan](linkedin-daily-job-scan/README.md) | Runs all the user's LinkedIn searches together, read-only, and lists every new job in the master All jobs tab and saves the full posting of each one whose title fits. |
| [score-jobs](score-jobs/README.md) | Reads and scores every job whose title fits, mostly overnight, from the saved postings, several batches at once on a lighter model, and refreshes the Top jobs list. |
| [daily-application-pipeline](daily-application-pipeline/README.md) | For the first 10 Top jobs: tailored resume PDF and Doc and the JD Doc first, then the analysis and Resume Review Docs. |
| [find-contacts](find-contacts/README.md) | Finds the hiring manager and recruiter for each top job on LinkedIn and public web pages, read-only, into the Contacts column. |
| [network-tracker](network-tracker/README.md) | Lists 3 people at each company the user applied to, leaders first, with connection notes, in a separate Network Tracker sheet. |
| [resume-jd-alignment-review](resume-jd-alignment-review/README.md) | Recruiter-style scoring of a resume against one job description. Diagnosis only. |
| [tailor-application](tailor-application/README.md) | Tailored 1 or 2 page resume for one job from the master CV, plus a scored cover letter on request. |
| [weekly-search-review](weekly-search-review/README.md) | Friday Google Doc on missing skills, gaps, reasons for rejections and search strategy from the week's scored jobs. |

Shared rules that every skill follows live one level up in [`../references/`](../references/README.md).
