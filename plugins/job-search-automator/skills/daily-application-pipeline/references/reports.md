# What the pipeline writes

The pipeline saves no report documents. Its only files are the tailored resumes, one Google Doc per job, named with the job's Job Ref (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). The review's key points are already in the day's sheet (Fit score, Strengths, Gaps), written by the scan.

## Columns this skill owns
All in the day's `<YYYY-MM-DD> Jobs` sheet. Nothing goes to the master sheet.

**`All jobs` tab** (find the row by Job ID):
- O, Resume: link to the resume Doc. This is where the link lives for good, even if the job later drops out of the Top 10.

**`Top 10` tab** (find the row by job link):
- L, Resume: the same Doc link
- M, Score after: the tailored resume's fit score with sub-scores, such as `88 (27/27/16/18)`
- N, Status: `Resume ready`, or `Skipped: <reason>`. Only set it if it still says `New`, because the user may have changed it.

Never change any other cell.
