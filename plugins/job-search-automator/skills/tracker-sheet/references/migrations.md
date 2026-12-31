# One-time moves to the current layout

Two separate moves. The first is for a sheet with the columns from before v0.34. The second, to the four sheets, is only for a user who asks for it.

## One-time move to the v0.34 columns, statuses and apply types

v0.34.0 (Sam, 2026-12-30) puts the user's ten columns first in `All jobs`, shows only those ten in `Top jobs`, and uses eight statuses and five apply types. Run it once, when E1 of `All jobs` isn't `Status` and AI1 is `CV fit` (a v0.24 to v0.33 sheet). On an older sheet run the earlier migrations first (`SKILL.md` names the order).

Every step checks the header it needs first, so a move that was cut off can go on: if E1 is already `Status`, start at the first step not done. Tested on a copy of a 9,800-row sheet.

### Before
1. No other run may write to the sheet meanwhile. If a `Progress` or `Runs` row shows one working, wait for it.
2. **Back up:** copy the whole sheet in Drive as `Job Search Master backup <YYYY-MM-DD>` in the same folder. Don't go on without the copy. Export `All jobs` too when there is a place for files: the checks at the end compare with it.
3. Note each tab's basic filter (range and criteria), then remove the filters (`clearBasicFilter`). Clearing and pasting skip rows a filter hides, so nothing below is safe with a filter on. Note and remove the filter's sort too: it isn't put back.
4. Delete every cell of `Top jobs`, `Applied` and `Expired`, and the formulas in C1 and AK1 of `All jobs`. They are written again at the end.

### 1. Move the columns
Look the columns up by header. Ungroup any grouped columns, add columns at the end until there are 48 (A to AV), then move whole columns (`moveDimension`, which keeps values, formats and links) into the order of `sheet-layout.md`. Old letter to new letter:

`A A, H B, D C, C D, B E, G F, E G, F H, (new) I, (new) J, I K, L L, M M, N N, Q O, O P, K Q, P R, T S, X T, (new) U, R V, S W, U X, V Y, W Z, Y AA, Z AB, AA AC, AB AD, AC AE, AD AF, AE AG, AF AH, AG AI, AH AJ, AI AK, AJ AL, AK AM, J AN, (new) AO`

Read rows 1 to 3 back and check every header before going on.

### 2. Work out the new values beside the old ones
Statuses and types change in thousands of rows, so let formulas do it in AP to AV, read them back, and only then paste them as values. Put one array formula in row 1 of each column:

| Column | New value of | Rule |
|---|---|---|
| AP | Stage | the old Status when it is `Received`, `Assessment`, `Interview`, `Offer` or `Referral` |
| AQ | Status | `Unscored` → `Pre-score`; `New` → `Pending`; `Resume ready` → `Resume-Ready`; `Received` → `Applied`; `Assessment`, `Interview`, `Offer` → `Shortlisted`; `Dealbreaker` → `Deal-breaker`; `Referral` → `Resume-Ready` with a resume link, else `Pending`; `Skipped: <reason>` → `Pending`; `Skipped`, `Not interested`, `Withdrawn`, and `Unscored` with Gaps `Duplicate of …` → `Expired`; `Applied`, `Rejected`, `Expired` stay |
| AR | Apply type | `Referral` for the old Status `Referral`; else `Company site` for Amazon, Apple, Google, Meta, Microsoft and Tesla, whatever was marked before; else the looked-up type (step 3); else `Easy Apply` and `Company site (quick)` → `Resume Only`, `Company site (long)` → `Long`; else blank |
| AS | Reason | `Duplicate of <id>` from Notes or Gaps, the old `Skipped: <reason>`, `Not interested` or `Withdrawn`, else the Reason it had |
| AT | Expired on | today for a row that becomes `Expired` now, else what it had, as `YYYY-MM-DD` text |
| AU | Was | the Status it had, in the new words |
| AV | Final CL link | the link after `Cover letter` in Notes, when there is one |

Count each old and new pair, such as `New` to `Pending`, before pasting. The counts must add up to the rows, and no row may be left without a Status.

### 3. Look up the apply types
Old sheets have many blank types, and don't know which forms take a cover letter. The `apply-type` skill looks them up, without LinkedIn. Do the open scored jobs first, then the rest in batches: it needs no hurry, and a blank type is right when nothing is known. Bring many results in at once as a small tab with Job ID and Apply type, with a letter in front of each ID so Sheets keeps it as text, read by a `VLOOKUP` in AR, and delete that tab afterwards.

### 4. Paste, and finish
1. Turn AP to AV into plain values first (paste them as values onto themselves): the formulas read E and F, so they would change while you paste. Then paste them as values over AO, E, F, AI, AH, AJ and I. Read a few rows back, then delete columns AP to AV.
2. Write the headers that are new or changed: I `Final CL link`, J `Connection`, S `Analysis Link`, T `Final Resume Fit Score`, U `Final CL Fit Score`, AO `Stage`, and since v0.35.0 Q `Posted Date`, R `Found Date`, AE `Last Update Date`.
3. Install D1 and AM1 and the three view formulas in A1 from `sheet-views.md`. Give `Top jobs` 10 columns, `Applied` 27, `Expired` 24.
4. Set the number formats, the two dropdowns and readable column widths in every tab (the old widths stay with the position, not the content, in the view tabs), group and collapse V to AB, AD, and AF to AO (AC and AE stay in sight), freeze row 1.
5. Sort `All jobs` by Total score (clear the filter, `sortRange` over A to AO by D, then AL, both descending), then put the filters back without a sort, with the criteria on the same columns' new positions. A filter on Status needs the new words.
6. In Settings, rename the values `Applied` of `inbox_applied_label` to `Application`, and add `inbox_shortlisted_label` with `Shortlisted`, when the user hasn't chosen other names. Rename the Gmail label `Applied` too, so labeled emails keep it.
7. Fill Final CL link and Final CL Fit Score for cover letters found in Drive by their Job Ref.
8. Create the `Progress` tab (`progress-log.md`) and write a row for all work that is unfinished today.

### 5. Check
Compare with the backup by job link, not by row number. A job scored after the backup was made differs, and that is fine:
- the same number of jobs, and the same old and new Status pairs as counted in step 2;
- CV fit, Estimate and Rank bonus unchanged in every row;
- Total score the same, except where the quick-to-apply points changed because the Apply type did;
- `Top jobs` lists the same jobs as before, plus open referrals;
- no `#REF!`, `#ERROR!` or `#N/A` in any tab, and each view has its formula in A1.

If a check fails and it isn't clear why, restore from the backup copy. Then append a Runs row with Type `Migration` and what was moved, and tell the user in one line.

Connection stays blank: it is filled by `find-contacts`, or from the user's own LinkedIn export of connections, never guessed.

---

## One-time move to the four sheets (v0.38)

v0.38.0 (Sam, 2026-12-30: "I only want the 4 master trackers- Jobs, Networking, Companies of Interest, Config") puts every list in one of four files. Which tab goes where: `files.md`. Do it only when the user asks. `Jobs` and `Networking` are the old `Job Search Master` and `Network Tracker` renamed, so their links and history stay.

Check each step's result before the next, and look at what is already there first, so a move that was cut off can go on. The renames come last: until then every run still finds the old files.

### Before
1. No run may write meanwhile: none is `In progress` in `Progress` with an update in the last 45 minutes, and none is due in the next hour. Otherwise wait.
2. Copy `Job Search Master`, `Network Tracker` and `Recruiter Tracker` in Drive, with ` backup <YYYY-MM-DD>` after the name.
3. If the job sheet has a layout from before v0.34, bring it up to date first (`SKILL.md`, Check it).

### 1. Config
1. Make `Config`. With `Job Postings` there, copy that whole file in Drive as `Config (in preparation)`: copying its large tab into another file fails with an internal error. Without it, make an empty spreadsheet of that name.
2. Copy the tabs `Settings`, `Runs`, `Progress` and `Weekly` from `Job Search Master` into it (`copyTo`, or Copy to in the tab's menu) and take `Copy of ` off their names. Set the time zone to the user's.
3. In `Config` `Settings`, delete the rows of the ten weights (`files.md`). Put `Postings` last.
4. Compare each tab with the original: the same rows, and for `Postings` the same Job IDs. Add postings that were saved after the copy.

### 2. Networking
1. Copy the tabs `Recruiters` and `How it is rated` from `Recruiter Tracker`, and `Connections` from `Job Search Master`, into `Network Tracker`. Take `Copy of ` off. The user's own columns (Status, dates, edited notes) must be the same in every row.
2. Put the counts of the `Recruiter Tracker` `Summary` tab below the ones in `Summary`, as formulas on `Recruiters`.
3. Rename the tab `Network` to `People at companies`. The formulas in `Summary` follow by themselves.

### 3. Jobs
1. In `Job Search Master` `Settings`, delete every row but the header and the ten weights, then rename the tab to `Scoring`: the formulas follow the name. Check that no Total score changed and that `Top jobs` lists the same jobs.
2. Delete the tabs `Runs`, `Progress`, `Weekly` and `Connections` there.

### 4. Names, then the old files
1. Rename `Config (in preparation)` to `Config`, `Network Tracker` to `Networking`, `Job Search Master` to `Jobs`.
2. Tell the user which scheduled prompts name an old file. A prompt with only a link to the job sheet still works.
3. Move `Job Postings` and `Recruiter Tracker` to the trash only when the user said so, after the comparisons above. If Drive refuses, give the user the links.
4. Append a `Runs` row with Type `Migration`, and say in one line what is where now.

If a check fails and it isn't clear why, stop before the renames: the old files still work as they are.
