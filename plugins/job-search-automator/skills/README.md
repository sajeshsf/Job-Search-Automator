# skills/

Up: [plugin README](../README.md)

One folder per skill. Each holds a `SKILL.md` (the instructions Claude loads, with a `name` and trigger `description` in its frontmatter) and, where the skill needs long detail, a `references/` folder. Each folder's README lists its files.

| Skill | What it does |
|---|---|
| [setup-daily-scan](setup-daily-scan/README.md) | One-time onboarding: CV, location preference, LinkedIn searches built from the CV, Drive folder and master sheet, test scan, sample resumes, and the daily schedule. |
| [daily-autopilot](daily-autopilot/README.md) | The single scheduled run: scan, resumes for the top jobs, Friday review, one notification. |
| [linkedin-daily-job-scan](linkedin-daily-job-scan/README.md) | Sweeps the user's LinkedIn searches read-only, scores the jobs against the CV, and keeps the master All jobs tab and its Top jobs list up to date. |
| [daily-application-pipeline](daily-application-pipeline/README.md) | For the first 10 Top jobs: analysis Doc, JD Doc, tailored resume PDF and Doc, and Resume Review Doc. |
| [find-contacts](find-contacts/README.md) | Finds the hiring manager and recruiter for each top job on LinkedIn and public web pages, read-only, into the Contacts column. |
| [resume-jd-alignment-review](resume-jd-alignment-review/README.md) | Recruiter-style scoring of a resume against one job description. Diagnosis only. |
| [tailor-application](tailor-application/README.md) | Tailored 1 or 2 page resume for one job from the master CV, plus a cover letter on request. |
| [weekly-search-review](weekly-search-review/README.md) | Friday Google Doc on missing skills, gaps and search strategy from the week's scored jobs. |

Shared rules that every skill follows live one level up in [`../references/`](../references/README.md).
