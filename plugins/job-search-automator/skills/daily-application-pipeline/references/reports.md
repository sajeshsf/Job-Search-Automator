# What the pipeline writes

Per job in the first `pipeline_n` rows of `Top jobs`, all in the job's day folder (the date in its Job Ref) and named with the job's Job Ref (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`):
- `<Job Ref><Company> - <Role> - JD`: the full job description exactly as posted, with title, company, location, posted date and job link at the top, kept for interview prep.
- `<Job Ref><Company> - <Role> - Analysis`: the analysis for the user to read, in the layout of `analysis-template.md` (JD link at the top, overall fit, seniority calibration, a 7-row section scores table, gap report, verdict and the rest). About 2 pages, never more than 4. The section table's column widths are set after import so it fits the page. Sections 9 and 10 of earlier versions (resume changes, interview prep) now live in the Resume Review.
- `<Job Ref><Company> - <Role>.pdf`: the tailored resume as a PDF in MIT CAPD format, one full page or two full pages. This is what the user reviews and uploads.
- `<Job Ref><Company> - <Role>`: the same resume as a Google Doc, the editable source for changes the user asks for in chat.
- `<Job Ref><Company> - <Role> - Cover letter` (Google Doc and PDF): only for a job with Apply type `Resume+CL`, in the layout of the tailor-application skill's `references/cover-letter-guide.md`.
- `<Job Ref><Company> - <Role> - Resume Review`: the tailored resume judged against the JD, in the layout of `resume-review-template.md` (revised fit and gap, CV content left out, why each line is on the resume, keyword audit, interview readiness). About 4 pages, never more than 6. Linked from the Analysis Doc.

Very similar jobs at one company share one resume and one Resume Review, saved under the lead job's Job Ref; each keeps its own JD and Analysis (see `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`).

No separate tailoring report: the Resume Review is it.

## Columns this skill owns
All in the master sheet's `All jobs` tab, the only tab it writes (`Top jobs` is a live view of it, since v0.18.0). Never add, move or delete rows.

**`All jobs` tab** (find the row by Job ID, column V, or by job link):
- E, Status: `Resume-Ready`. Only set it if it still says `Pending` (or leave `Resume-Ready` as it is), because the user may have changed it; re-read it just before writing.
- AI, Reason: `Skipped: <reason>` when the resume couldn't be made; clear it once it is made
- H, Final Resume link: link to the resume PDF
- I, Final CL link: link to the cover letter PDF, only for a job with a letter
- S, Analysis Link: link to the analysis Doc, written the moment the Doc is saved
- U, Final CL Fit Score: the letter's score, a plain number, only with a letter
- X, JD: link to the JD Doc
- Y, Resume Doc: link to the resume's Google Doc
- Z, Resume Review: link to the Resume Review Doc
- T, Final Resume Fit Score: the tailored resume's CV fit, a plain number such as `88` (the Resume Review has the sub-scores)
Jobs that share a resume have the same H, Y and Z, and their own I, S, T, U and X.
These keep the links for good, even if the job later drops out of the top list. `Top jobs` shows H and I by itself; the rest is in `All jobs`.

Write with the values API or `updateCells` only, never `copyPaste` or `repeatCell` (they skip rows the user's filter hides). Never change any other cell.
