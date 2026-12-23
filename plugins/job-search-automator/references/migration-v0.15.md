# Moving day sheets into the master sheet (v0.15.0)

Up to v0.14, each day folder had its own `<YYYY-MM-DD> Jobs` sheet, with tabs `All jobs` and `Top 10` (or `Top jobs`). Since v0.15.0 every job lives in the master sheet (see `drive-layout.md`). Run this once, the first time a run finds no `Jobs` tab in the master sheet but finds day sheets. It runs unattended, like the scan.

## Steps
1. **Find the day sheets.** List the day folders under `Job Search Automator/` (names `YYYY-MM-DD`) and the `<YYYY-MM-DD> Jobs` sheet in each. Sort them oldest first.
2. **Create the tabs** `Jobs`, `Top jobs` and `Expired` in the master sheet, with the header rows in the scan skill's `references/sheet-and-notification.md`. Add the missing headers (`Last update`, `Email`, `Posting`) to `Applied`.
3. **Copy the jobs.** For each day sheet, oldest first, read its `All jobs` rows (columns A to T; older sheets may stop at R or S) and append them to `Jobs` with the same columns:
   - Skip a Job ID that is already in `Jobs`. The first, oldest row wins, but if a later day's row has resume links (O to S) or a Job Ref that the first row lacks, fill them in.
   - Set **State** (U): `Dealbreaker` if Gaps starts with `Dealbreaker:`; `Applied` if the job is in the master `Applied` tab (by Job Ref or job link), or its Status in that day's top tab is `Applied` or any status the user set; otherwise `Open`. Leave **Checked** (V) blank.
   - Remember, by job link, each top-tab row's Status, Score after and Applied Date.
   - Write in batches of about 50 rows.
4. **Applied jobs.** For each job the user marked in a day's top tab that isn't in `Applied` yet, add it as the scan skill's `references/sheet-and-notification.md` describes under Applied.
5. **Build Top jobs** from `Jobs` as the score-jobs skill's Step 6 does: State `Open`, ranked by rank score with freshness counted as of today. Put the remembered Status and Score after back on each job. Don't give new Job Refs here: a job without one gets it from the next scan.
6. **Log it.** Append a Runs row with Type `Migration`: date, time, `Success`, rows copied, and notes (day sheets read, duplicates skipped, jobs marked Applied).

The next scan runs the expiry check on the new list, so postings that closed in the meantime drop out then.

## Rules
- Never change, move, rename or delete the day sheets or any file in the day folders. They stay as a record, and the resume, analysis and JD links keep working.
- Never write to the old day sheets again. The weekly review reads them only for weeks before the move.
- If the run is cut short, the next run picks up where it stopped: Job IDs already in `Jobs` are skipped.
