# Older layouts, one step at a time

For a sheet from before v0.24. Run only the parts the skill names, in this order, then the v0.34 part of `migrations.md`. Column letters and status words here are those of that time.

---

## Moving day sheets into the master sheet (v0.15.0)

Up to v0.14, each day folder had its own `<YYYY-MM-DD> Jobs` sheet, with tabs `All jobs` and `Top 10` (or `Top jobs`). Since v0.15.0 every job lives in the master sheet (see `drive-layout.md`). Run this once, the first time a run finds no `Jobs` tab in the master sheet but finds day sheets. It runs unattended, like the scan.

### Steps
1. **Find the day sheets.** List the day folders under `Job Search Automator/` (names `YYYY-MM-DD`) and the `<YYYY-MM-DD> Jobs` sheet in each. Sort them oldest first.
2. **Create the tabs** `Jobs`, `Top jobs` and `Expired` in the master sheet, with the header rows in `sheet-layout.md`. Add the missing headers (`Last update`, `Email`, `Posting`) to `Applied`.
3. **Copy the jobs.** For each day sheet, oldest first, read its `All jobs` rows (columns A to T; older sheets may stop at R or S) and append them to `Jobs` with the same columns:
   - Skip a Job ID that is already in `Jobs`. The first, oldest row wins, but if a later day's row has resume links (O to S) or a Job Ref that the first row lacks, fill them in.
   - Set **State** (U): `Dealbreaker` if Gaps starts with `Dealbreaker:`; `Applied` if the job is in the master `Applied` tab (by Job Ref or job link), or its Status in that day's top tab is `Applied` or any status the user set; otherwise `Open`. Leave **Checked** (V) blank.
   - Remember, by job link, each top-tab row's Status, Score after and Applied Date.
   - Write in batches of about 50 rows.
4. **Applied jobs.** For each job the user marked in a day's top tab that isn't in `Applied` yet, add it as `sheet-layout.md` describes under Applied.
5. **Build Top jobs** from `Jobs` as `sheet-layout.md` describes under Top jobs tab: State `Open`, ranked by rank score with freshness counted as of today. Put the remembered Status and Score after back on each job. Don't give new Job Refs here: a job without one gets it from the next scan.
6. **Log it.** Append a Runs row with Type `Migration`: date, time, `Success`, rows copied, and notes (day sheets read, duplicates skipped, jobs marked Applied).

The next scan runs the expiry check on the new list, so postings that closed in the meantime drop out then.

### Rules
- Never change, move, rename or delete the day sheets or any file in the day folders. They stay as a record, and the resume, analysis and JD links keep working.
- Never write to the old day sheets again. The weekly review reads them only for weeks before the move.
- If the run is cut short, the next run picks up where it stopped: Job IDs already in `Jobs` are skipped.

---

## Moving to the All jobs layout and week folders (v0.17.0)

v0.15 and v0.16 kept jobs in a `Jobs` tab (columns A to V: Found, Job ID, Title, Company, Location, Posted, URL, Fit score, Strengths, Gaps, Missing keywords, Source search, Contacts, Job Ref, Resume, Analysis, JD, Resume Doc, Resume Review, Rank bonus, State, Checked), and put day folders in the top folder with reviews in `Weekly reviews/`. Since v0.17.0 jobs live in `All jobs` in the user's column order, with one Status per job, and folders are grouped by week (see `drive-layout.md` and `sheet-layout.md`). Run this once, the first time a run finds a `Jobs` tab or day folders in the top folder. It runs unattended, like the scan.

### Sheet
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
6. **Rebuild `Top jobs`** from `All jobs` as `sheet-layout.md` describes under Top jobs tab, without new Job Refs or posting checks.

### Folders
1. For each `YYYY-MM-DD` day folder in the top folder, find or create its ISO week folder `<YYYY>-W<ww> (<Mon d>-<d>)` and move the day folder into it. A move keeps every file's ID, so the links in the sheet keep working.
2. Move each review Doc in `Weekly reviews/` (named `Weekly job search review – <YYYY-MM-DD>`) into the week folder of the week it covers (the week of its date; a Friday review covers that same Monday-to-Sunday week). When `Weekly reviews/` is empty, leave it or remove it; never delete a file.
3. If the Drive connector refuses a move (it can usually move only files it created), do it on the Drive page in Chrome: select the folders, right-click, **Organize > Move**, and pick the week folder. If that fails too, list the moves for the user in the final message and go on.

### Log it
Append a Runs row with Type `Migration`: date, time, `Success`, rows in `All jobs`, and notes (sources read, duplicates merged, tabs deleted, folders moved or left for the user).

### Rules
- Never delete a file. Only the old job tabs are deleted, and only after their rows are confirmed in `All jobs`.
- Never change the old day sheets.
- If the run is cut short, the next run picks up where it stopped: Job IDs already in `All jobs` are skipped, and folders already in a week folder are left.

---

## Moving to views of All jobs (v0.18.0)

Up to v0.17 the scan rebuilt `Top jobs` as stored rows each run, and `Applied` and `Expired` held their own copies of jobs, so one job could sit in two or three tabs. Since v0.18.0 (Sam's rule: no job stored twice) `All jobs` holds every row, and `Top jobs`, `Applied` and `Expired` are live, read-only formula views of it (see `sheet-layout.md` and `references/sheet-views.md`). Run this once, the first time a run finds no `Applied Date` header in `All jobs` AA, or stored rows (no formula in A2) in a view tab. It runs unattended, like the scan.

**Write safely.** Write with the values API or `updateCells` only. Never use `copyPaste`, `cutPaste` or `repeatCell`, and never set a filter or sort with `sortSpecs`: the user's filter on `All jobs` makes the first three skip hidden rows, and a sort moves only the filter's columns. Find every row by Job ID or job link, never by position.

### Steps
1. **Columns.** In `All jobs`, write the headers AA to AH: `Applied Date | Next follow-up | Last update | Email | Posting | Expired on | Reason | Was`, and add them to the column group (migration-v0.24 adds the rest). If the user has a filter on the tab, widen it to cover A to AI (same criteria, no sort).
2. **Applied rows.** For each stored `Applied` row (columns `Job Ref | Status | Fit score | Title | Company | Location | Job link | Analysis Link | Resume Link | Score after | PostedDate | Applied Date | Next follow-up | Notes | Last update | Email | Posting`), find its `All jobs` row by job link (then by Job Ref):
   - Found: set Status (B) to the Applied row's Status; AA, AB, AC, AD, AE from Applied Date, Next follow-up, Last update, Email and Posting (`Open (checked <date>)` becomes `Open`); fill a blank Job Ref; put the Applied Notes in Q only if Q is blank.
   - Not found (applied elsewhere, or added from an email): add a row at the first empty row with Job Ref, Status, Fit score, Title, Company, Location, Job link, Resume link, Posted and Notes from the Applied row, Source search `Manual`, Found the Applied Date, Job ID from a LinkedIn link (else blank), Score type `Manual`, a JD link in U if the notes name a saved job post, and AA to AE as above.
   - Two Applied rows for the same job link are one job: keep one row (the later application's Job Ref and resume) and name the other in Notes.
3. **Expired rows.** For each stored `Expired` row (`Job Ref | Title | Company | Job link | Fit score | Found | Expired on | Reason | Was`), find its `All jobs` row by job link and set AF, AG, AH from Expired on, Reason and Was. If Was is an applied status, keep Status as it is, set AE to `Closed <Expired on>` and AG to `Posting closed`; otherwise set Status to `Expired` (or `Not interested` when Reason says so).
4. **Rank bonus.** Rewrite every Y cell as text without a leading `+` (`+10 (fresh +5, visa +5)` becomes `fresh 5, visa 5`; `0` becomes blank). A Y cell that shows `#ERROR!` lost its text: clear it.
5. **Formulas.** the v0.24 part, which runs right after, writes the score formulas. Clear rows 2 and down of `Top jobs`, `Applied` and `Expired` (values API), then write each view formula in A2, exactly as `sheet-views.md` gives them, and protect each view tab with a warning-only protected range.
6. **Check** (after migration-v0.24). Read the three views back. Every applied job shows once in `Applied`, every closed or dropped job once in `Expired`, and `Top jobs` shows open Deep jobs only. Count them against the old tabs; fix any job that is missing or doubled in `All jobs`, never in a view.
7. **Runs row:** Type `Migration`, Result `Success`, Jobs = rows added to `All jobs`, Notes = Applied rows matched and added, Expired rows matched, Y cells cleared.

---

## Same columns in every view (v0.19.0)

Up to v0.18 the `Top jobs`, `Applied` and `Expired` views each had their own column order. Since v0.19.0 (Sam, 2026-12-23: the same columns in the same order everywhere, for muscle memory) every view starts with `All jobs` A to Q in the same order, and its own extra columns come after Q. Only the views change: nothing is written to `All jobs`, and no job row moves.

Run this once, unattended, the first time a run finds that `Top jobs` E1 is not `Job link`.

### Steps
1. **Each view tab** (`Top jobs`, `Applied`, `Expired`): clear the whole tab from A1 down with the values API (never `copyPaste`, `cutPaste` or `repeatCell`). Keep the tab, its protection and any filter.
2. **Headers.** Write row 1 as `sheet-layout.md` lists the view's columns: A to Q are `Job Ref | Status | Total score | Title | Job link | Final Resume link | Apply type | Company | Location | Contacts | Posted | Strengths | Gaps | Missing keywords | Source search | Found | Notes`, then the view's extras.
3. **Formula.** Write the view's formula in A2 with the formula-update call, exactly as `sheet-views.md` gives it.
4. **Formats.** Column formats that belonged to the old order now sit on other columns: set the view's columns to plain text, except Total score and CV fit after as numbers. If a view has a filter whose criteria point at the old columns, leave the filter and note it in the Runs row so the user can redo it.
5. **Check.** Read each view back. A2 should show a Job Ref or blank, B a Status, E a job link. A `#REF!` means a cell below A2 still holds a value: clear rows 2 and down again and rewrite the formula.
6. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.19 view columns` and any filter that needs redoing.

### Sponsorship points
Run this once too, the first time a run finds that the formula in `All jobs` AI1 doesn't contain `visa (\d+)`, even if the view columns were already moved:
1. **Score formula.** Nothing to do here: the v0.24 part, which runs right after, writes it.
2. **Old bonus text.** In column Y, `visa 5` was given only when the posting said it sponsors: rewrite it as `visa <first number of visa_points> (posting)`, keeping any `fresh` part. Write cells one by one with the values API.
3. **Settings.** Add the row `visa_points` with `10; 6; 3` if it's missing (with semicolons, because Sheets turns `10/6/3` into a date). If the row holds a date or the old form, rewrite it as `config.md` describes.
4. **Sponsors tab.** Only when `work_authorization` names H-1B: create it, look up the companies of every open Deep row in `All jobs` with the `sponsor-lookup` skill, and write their Y.
5. **Weekly tab.** Add the header `Strategy` after `Market note`.
6. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.19 sponsorship points` and the number of companies found.

---

## One Total score, and Unscored jobs (v0.24.0)

Up to v0.23 column C of `All jobs` held the CV match only, or an estimate for jobs nobody had read, while `Top jobs` was sorted by a second score. Since v0.24.0 (Sam, 2026-12-23) there is one score, the **Total score** from 0 to 100, in column C everywhere. A job that hasn't been read in full has the Status `Unscored` and no score, and there is no `To score` tab.

Run this once, unattended, the first time a run finds that `All jobs` AI1 isn't `CV fit`. It works from any layout of v0.18 or later, and replaces the v0.22 and v0.23 updates.

### Steps
1. **Keep a copy.** Copy the master sheet in the `Job Search Automator/` folder as `Job Search Master - before v0.24 (<YYYY-MM-DD>)`.
2. **Settings.** Add the rows that are missing: `easy_apply_points` `5` and `cv_points` `80` (`90` when the user needs no sponsorship). If `visa_points` holds `10/6/3` or a date, rewrite it as `config.md` describes.
3. **Filter.** If `All jobs` has a filter, note its range and criteria, then clear it (`clearBasicFilter`): a paste skips the rows a filter hides.
4. **Helper columns.** Make sure the grid has 40 columns (A to AN). In one request, write these formulas in AL1, AM1 and AN1, with `<n>` the last grid row:
   - AL1: `=ARRAYFORMULA(IF((S1:S<n>="Quick")*(B1:B<n>="New"),"Unscored",IF(B1:B<n>="",,B1:B<n>)))`
   - AM1: `=ARRAYFORMULA(IF((S1:S<n>="Quick")+(C1:C<n>=""),,IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(C1:C<n>),"^\d+")),)))`
   - AN1: `=ARRAYFORMULA(IF((S1:S<n>="Quick")*(C1:C<n><>""),IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(C1:C<n>),"^\d+")),),))`

   **Read them back before going on:** they must show values. Never send step 5 in the same request as step 4: the formulas aren't worked out yet then, and the paste would empty the Status column.
5. **Move the values.** In one request, so nothing can change in between: clear AI1 and the rest of AI, then paste **values only** (`PASTE_VALUES`, whole columns with row 1) from AL to B, and from AM and AN to AI and AJ. This is the one place where `copyPaste` is allowed, because the filter is off and whole columns move onto themselves.
6. **Check against the copy, by job link:** every Status is the same as before, except that `New` with Score type `Quick` is now `Unscored`; AI holds the old number of every Deep or Manual row; AJ that of every Quick row. If anything differs, stop, tell the user, and leave the copy.
7. **Formulas.** Delete the helper columns AL to AN. Clear column C, then write the headers AI1 `CV fit`, AJ1 `Estimate` and X1 `CV fit after`, and the C1 and AK1 formulas from `sheet-views.md`. If a Score after (X) has sub-scores in brackets, keep only the number. Format C, AI and AJ as `0`, remove the grey format for `Quick` rows and the notes on C1 and S1, and take AJ and AK into the collapsed column group.
8. **Views.** Write the `Top jobs` A2 formula again and its headers R1 to T1 `Analysis Link | CV fit after | Days listed`, and clear U. In all three views, C1 is `Total score`; in `Applied`, S1 is `CV fit after`. Delete the `To score` tab.
9. **Filter.** Set the user's filter again over every row and columns A to AK, with the same criteria and no `sortSpecs`. If it hid `New`, hide `Unscored` too.
10. **Check.** No `#REF!` in C1, AK1 or the views; no `Unscored` row has a Total score; `Top jobs` runs from the highest Total score down.
11. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.24 one total score`.

Without the Sheets connector, do the same through the page: Ctrl+C on the helper column, then Ctrl+Shift+V (values only) on the target column.
