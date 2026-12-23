# Moving to the All jobs layout and week folders (v0.17.0)

v0.15 and v0.16 kept jobs in a `Jobs` tab (columns A to V: Found, Job ID, Title, Company, Location, Posted, URL, Fit score, Strengths, Gaps, Missing keywords, Source search, Contacts, Job Ref, Resume, Analysis, JD, Resume Doc, Resume Review, Rank bonus, State, Checked), and put day folders in the top folder with reviews in `Weekly reviews/`. Since v0.17.0 jobs live in `All jobs` in the user's column order, with one Status per job, and folders are grouped by week (see `drive-layout.md` and the scan skill's `references/sheet-and-notification.md`). Run this once, the first time a run finds a `Jobs` tab or day folders in the top folder. It runs unattended, like the scan.

## Sheet
1. **Free the name.** Sheets tab names ignore case, so a v0.8 `All Jobs` tab blocks the new one. If one exists, copy its rows into the new layout first (step 3 treats it as the oldest source), then delete it.
2. **Create `All jobs`** with the header row A to Z, grouped columns R to Z, row 1 frozen.
3. **Copy the jobs**, oldest source first: the v0.8 `All Jobs` tab (columns Date found, Job ID, Title, Company, Location, Posted, URL, Fit score, Strengths, Gaps, Missing keywords, Source search, Status, Contacts, Resume, Job Ref), then `Jobs`. One row per Job ID: if an ID is in both, keep the `Jobs` row (it was scored on the full JD), keep the earliest Found, and fill a missing Job Ref or resume link from the older row. Map the columns:
   - Job Ref ← Job Ref; Fit score, Title, Company, Location, Contacts, Strengths, Gaps, Missing keywords, Source search ← the same; Job link ← URL; Final Resume link ← Resume; Posted ← Posted as `YYYY-MM-DD` (turn relative text such as `3 weeks ago` into a date counted back from Found); Found ← Found; Job ID, Analysis, JD, Resume Doc, Resume Review, Rank bonus, Checked ← the same; Score type `Deep`; Notes blank.
   - **Status** ← State and the job's current place: `Applied` (or the Applied tab's later Status: `Received`, `Interview`, `Rejected` …) for State `Applied`; `Expired` for State `Expired`, or `Not interested` if its `Expired` row says so; `Dealbreaker` for State `Dealbreaker`; for State `Open`, the `Top jobs` Status if the job is listed there, else `Resume ready` when it has a resume link, else `New`.
   - **Score after** ← the job's `Top jobs` Score after, if listed.
   - **Apply type** ← blank, or the value in any other tab the user kept (for example a `Resume Ready` tab with an `Apply type` column); the next expiry check fills the rest.
   - Write in batches of about 100 rows.
4. **Other copies.** Any other tab that only repeats jobs (such as a user-made `Resume Ready` list): carry its extra columns into `All jobs` (Apply type, Notes, a Closed status) and delete the tab. Ask nothing; note it in the Runs row.
5. **Delete `Jobs`** once every row is in `All jobs` (count the Job IDs in both).
6. **Rebuild `Top jobs`** from `All jobs` as the score-jobs skill's Step 5 does, without new Job Refs or posting checks.

## Folders
1. For each `YYYY-MM-DD` day folder in the top folder, find or create its ISO week folder `<YYYY>-W<ww> (<Mon d>-<d>)` and move the day folder into it. A move keeps every file's ID, so the links in the sheet keep working.
2. Move each review Doc in `Weekly reviews/` (named `Weekly job search review – <YYYY-MM-DD>`) into the week folder of the week it covers (the week of its date; a Friday review covers that same Monday-to-Sunday week). When `Weekly reviews/` is empty, leave it or remove it; never delete a file.
3. If the Drive connector refuses a move (it can usually move only files it created), do it on the Drive page in Chrome: select the folders, right-click, **Organize > Move**, and pick the week folder. If that fails too, list the moves for the user in the final message and go on.

## Log it
Append a Runs row with Type `Migration`: date, time, `Success`, rows in `All jobs`, and notes (sources read, duplicates merged, tabs deleted, folders moved or left for the user).

## Rules
- Never delete a file. Only the old job tabs are deleted, and only after their rows are confirmed in `All jobs`.
- Never change the old day sheets.
- If the run is cut short, the next run picks up where it stopped: Job IDs already in `All jobs` are skipped, and folders already in a week folder are left.
