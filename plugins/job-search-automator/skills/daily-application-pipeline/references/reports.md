# What the pipeline writes

Per Top 10 job, all in the day's folder and named with the job's Job Ref (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`):
- `<Job Ref><Company> - <Role> - JD`: the full job description exactly as posted, with title, company, location, posted date and job link at the top, kept for interview prep.
- `<Job Ref><Company> - <Role> - Analysis`: the analysis for the user to read, in the layout of `analysis-template.md` (JD link at the top, overall fit, seniority calibration, a 7-row section scores table, gap report, verdict and the rest). About 2 pages, never more than 4. The section table's column widths are set after import so it fits the page.
- `<Job Ref><Company> - <Role>.pdf`: the tailored resume as a PDF in MIT CAPD format, one full page or up to two (a second page more than half full). This is what the user reviews and uploads.
- `<Job Ref><Company> - <Role>`: the same resume as a Google Doc, the editable source for changes the user asks for in chat.

No tailoring reports.

## Columns this skill owns
All in the day's `<YYYY-MM-DD> Jobs` sheet. Nothing goes to the master sheet.

**`All jobs` tab** (find the row by Job ID):
- O, Resume: link to the resume PDF
- P, Analysis: link to the analysis Doc
- Q, JD: link to the JD Doc
- R, Resume Doc: link to the resume's Google Doc
These keep the links for good, even if the job later drops out of the Top 10.

**`Top 10` tab** (find the row by job link):
- B, Status: `Resume ready`, or `Skipped: <reason>`. Only set it if it still says `New`, because the user may have changed it.
- H, Analysis Link: the analysis Doc link
- I, Resume Link: the resume PDF link
- J, Score after: the tailored resume's fit score with sub-scores, such as `88 (27/27/16/18)`

Never change any other cell.
