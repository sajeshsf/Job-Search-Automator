---
name: "application-review"
description: "Writes a recruiter analysis of a job and a review of the tailored resume, with interview questions. Use for \"analyse this job for me\", \"why is each line on my resume?\" or \"prepare me for this job\"."
---

# Application Review

Give the user two things to read before they apply or interview: an honest recruiter's **Analysis** of the CV against the job, and a **Resume Review** of the tailored resume (what changed, why each line is there, keyword audit, likely questions with answers from the CV).

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`. Score with `${CLAUDE_PLUGIN_ROOT}/references/fit-rubric.md`. Use the `best` model.

## Hard rules
- Use only facts from the CV, the tailored resume and the posting. Where the CV is silent, say so and ask.
- Never change the resume here, and never submit anything.

## In a chat
Write what the user asked for, in the layout of `references/analysis-template.md` or `references/resume-review-template.md`: the Analysis needs the CV and the posting; the Resume Review also needs the tailored resume. Keep it in the chat unless they want a document.

## In a sheet
**Which jobs:** the first `pipeline_n` rows of `Top jobs` (`${CLAUDE_PLUGIN_ROOT}/references/config.md`) that have a Final Resume link and lack an Analysis Link or a Resume Review. A job without a resume waits, so resumes always come first. In rank order, for each:
1. **JD:** if the field is blank, save the posting (`${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`) as a Google Doc `<Job Ref><Company> - <Role> - JD` in the job's day folder (`${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`): title, company, place, posted date and link at the top, then the text exactly as posted. Write its link in JD.
2. **Analysis:** about 2 pages, never more than 4, saved as `<Job Ref><Company> - <Role> - Analysis`. **Write its link in Analysis Link right away.** If an Analysis Doc for this Job Ref is already in the folder but the field is blank, link it instead of making another.
3. **Resume Review:** about 4 pages, never more than 6, saved as `<Job Ref><Company> - <Role> - Resume Review`. Write its link in Resume Review, and add it to the Analysis. Fill Final Resume Fit Score if it is blank. Very similar jobs that share a resume share one review (`${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`), and each keeps its own Analysis and JD.
4. Read the row back, then update the `Resumes` row of `Progress` (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`) before the next job. Keep one summary line per job and drop the rest.

Do every job on the list. Leave one undone only for a stop condition of `autopilot.md`, and name it. Return `Reviews: N of M`, with the links.
