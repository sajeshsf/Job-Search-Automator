# What the pipeline writes

Per job in the first `pipeline_n` rows of `Top jobs`, all in the job's day folder (the date in its Job Ref) and named with the job's Job Ref (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`):
- `<Job Ref><Company> - <Role> - JD`: the full job description exactly as posted, with title, company, location, posted date and job link at the top, kept for interview prep.
- `<Job Ref><Company> - <Role> - Analysis`: the analysis for the user to read, in the layout of `analysis-template.md` (JD link at the top, overall fit, seniority calibration, a 7-row section scores table, gap report, verdict and the rest). About 2 pages, never more than 4. The section table's column widths are set after import so it fits the page. Sections 9 and 10 of earlier versions (resume changes, interview prep) now live in the Resume Review.
- `<Job Ref><Company> - <Role>.pdf`: the tailored resume as a PDF in MIT CAPD format, one full page or two full pages. This is what the user reviews and uploads.
- `<Job Ref><Company> - <Role>`: the same resume as a Google Doc, the editable source for changes the user asks for in chat.
- `<Job Ref><Company> - <Role> - Resume Review`: the tailored resume judged against the JD, in the layout of `resume-review-template.md` (revised fit and gap, CV content left out, why each line is on the resume, keyword audit, interview readiness). About 4 pages, never more than 6. Linked from the Analysis Doc.

No separate tailoring report: the Resume Review is it.

## Columns this skill owns
All in the master sheet's `All jobs` and `Top jobs` tabs. Never add, move or delete rows.

**`All jobs` tab** (find the row by Job ID, column R):
- B, Status: `Resume ready`, or `Skipped: <reason>`. Only set it if it still says `New`.
- F, Final Resume link: link to the resume PDF
- T, Analysis: link to the analysis Doc
- U, JD: link to the JD Doc
- V, Resume Doc: link to the resume's Google Doc
- W, Resume Review: link to the Resume Review Doc
- X, Score after: the tailored resume's fit score
These keep the links for good, even if the job later drops out of the top list.

**`Top jobs` tab** (find the row by job link):
- B, Status: `Resume ready`, or `Skipped: <reason>`. Only set it if it still says `New`, because the user may have changed it.
- H, Analysis Link: the analysis Doc link
- I, Resume Link: the resume PDF link
- J, Score after: the tailored resume's fit score with sub-scores, such as `88 (27/27/16/18)`

Never change any other cell.
