# What the pipeline writes

The pipeline saves no report documents. Its only files are the tailored resumes, one Google Doc per job, named with the job's Job Ref (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). The review's key points are already in the Tracker (Fit score, Strengths, Gaps), written by the scan.

## Columns this skill owns
**Day's Tracker** (`<YYYY-MM-DD> Tracker`):
- L, Resume: link to the resume Doc
- M, Score after: the tailored resume's fit score with sub-scores, such as `88 (27/27/16/18)`
- N, Status: `Resume ready`, or `Skipped: <reason>`. Only set it if it still says `New`, because the user may have changed it.

**Master sheet, All Jobs** (find the row by Job ID):
- O, Resume: the same Doc link
- M, Status: `Resume ready`, only if it still says `New`

Never change any other cell.
