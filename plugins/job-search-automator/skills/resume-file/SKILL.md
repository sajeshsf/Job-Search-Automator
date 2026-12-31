---
name: "resume-file"
description: "Turns finished resume text into a formatted, full-page PDF and an editable Google Doc. Use for \"make this resume a PDF\", \"format my resume\" or \"change this line in my resume\". Never adds content."
---

# Resume File

Lay out a finished resume in the MIT career office's format, check that its pages are full, and save it as a Google Doc and a PDF.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, `references/resume-layout.md` for the format and length, and `${CLAUDE_PLUGIN_ROOT}/references/doc-and-pdf.md` for making the files. In a sheet, also `${CLAUDE_PLUGIN_ROOT}/references/config.md`.

## Hard rules
- Change no facts and add none. To fill or trim a page, use only the spare lines that came with the text, or lines from the master CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`), most relevant first.
- One full page or two full pages, judged on the exported PDF.
- Never delete or overwrite an earlier resume.

## Steps
1. Take the text from `tailor-resume`, from the chat, or from the Doc the user names. If it has no contact details or dates, ask once, or in a run take them from the CV.
2. Make the Doc and the PDF, check the length, and look at the pages once.
3. **Name and folder:** a job with a Job Ref: `<Job Ref><Company> - <Role>`, in the folder of its Job Ref's date (`${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). Otherwise `<Company> - <Role> - Resume`, in `Job Search Automator/Applications/`. A shared resume is named as `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md` says. If the name exists, add ` (v2)`, ` (v3)` and so on. Without Drive, give the file in the chat.
4. **In a sheet,** right away for each open job that uses it (`${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`): Final Resume link = the PDF, Resume Doc = the Doc, and Status `Resume-Ready` if it still says `Pending`. Clear a `Skipped:` in Reason. If the job has a Metadata page, add `Resume saved.` (or `Resume changed (v2): <what>.`) and the resume's links to its Activity log (`${CLAUDE_PLUGIN_ROOT}/references/job-metadata.md`). If the file couldn't be made, write `Skipped: <reason>` there instead.
5. When the run's last resume is done, append a `Runs` row with Type `Resumes`: resumes made as `N of M`, shared ones, skipped ones with reasons. Keep the `Resumes` row of `Progress` right (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`).

To change a saved resume, follow the last section of `references/resume-layout.md`.

End with the links, how full the last page is, and a reminder that nothing was submitted.
