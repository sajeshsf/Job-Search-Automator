---
name: "application-review"
description: "Makes a job's Metadata page: scores, activity log, recruiter analysis, resume and cover letter checks, interview questions. Use for \"analyse this job\", \"why is each line on my resume?\"."
---

# Application Review

Give the user one page to read before they apply or interview, the job's **Metadata page**: an honest recruiter's analysis of the CV against the job, the check of the tailored resume (what changed, why each line is there, keyword audit, likely questions with answers from the CV), the check of the cover letter, all scores, and a log of what happened.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-metadata.md` for the page, `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`. Score with `${CLAUDE_PLUGIN_ROOT}/references/fit-rubric.md`. Use the `best` model.

## Hard rules
- Use only facts from the CV, the tailored resume and the posting. Where the CV is silent, say so and ask.
- Never change the resume or the letter here, and never submit anything.

## In a chat
Write what the user asked for, in the layout of `references/analysis-template.md` or `references/resume-review-template.md`: the analysis needs the master CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`) and the posting; the resume check also needs the tailored resume. Keep it in the chat unless they want a document. "What happened with the Acme job?" is answered from the page's Activity log and the row.

## In a sheet
**Which jobs:** the first `pipeline_n` rows of `Top jobs` (`${CLAUDE_PLUGIN_ROOT}/references/config.md`) that have a Final Resume link and lack a Metadata Link or a Resume Review. A job without a resume waits, so resumes always come first. In rank order, for each:
1. **JD:** if the field is blank, save the posting (`${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`) as a Google Doc `<Job Ref><Company> - <Role> - JD` in the job's day folder (`${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`): title, company, place, posted date and link at the top, then the text exactly as posted. Write its link in JD.
2. **Look for a page** with this Job Ref in the folder. If there is one, link it and add only what it lacks. If there are older Analysis or Resume Review Docs, use their text as `job-metadata.md` says instead of writing new ones.
3. **Write the page** and save it whole:
   - Analysis: about 2 pages, never more than 4.
   - Resume check: about 4 pages, never more than 6. Very similar jobs that share a resume share the full check (`${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`).
   - Cover letter check: the result `score-cover-letter` gave in this run. If only the score is known (Final CL Fit Score), give that, and say that "score my cover letter" gives the details.
   - Scores, and an Activity log of what the row and the files show, ending with `Metadata page made.` and the marker.
4. **Write its link in Metadata Link right away,** and in Resume Review the page that has the full resume check: this one, or the lead job's. Fill Final Resume Fit Score if it is blank.
5. Read the row back, then update the `Resumes` row of `Progress` (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`) before the next job. Keep one summary line per job and drop the rest.

Do every job on the list. Leave one undone only for a stop condition of `autopilot.md`, and name it. Return `Metadata pages: N of M`, with the links.
