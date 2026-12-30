# One-time move to the v0.34 columns, statuses and apply types

v0.34.0 (Sam, 2026-12-30) puts the user's ten columns first in `All jobs`, shows only those ten in `Top jobs`, and uses eight statuses and five apply types. Run it once, when E1 of `All jobs` isn't `Status` and AI1 is `CV fit` (a v0.24 to v0.33 sheet). On an older sheet run the earlier migrations first (scan `SKILL.md`, Step 1 names the order).

Every step checks the header it needs first, so a move that was cut off can go on: if E1 is already `Status`, start at the first step not done. Tested on a copy of a 9,800-row sheet.

## Before
1. No other run may write to the sheet meanwhile. If a `Progress` or `Runs` row shows one working, wait for it.
2. **Back up:** copy the whole sheet in Drive as `Job Search Master backup <YYYY-MM-DD>` in the same folder. Don't go on without the copy. Export `All jobs` too when there is a place for files: the checks at the end compare with it.
3. Note each tab's basic filter (range and criteria), then remove the filters (`clearBasicFilter`). Clearing and pasting skip rows a filter hides, so nothing below is safe with a filter on. Note and remove the filter's sort too: it isn't put back.
4. Delete every cell of `Top jobs`, `Applied` and `Expired`, and the formulas in C1 and AK1 of `All jobs`. They are written again at the end.

## 1. Move the columns
Look the columns up by header. Ungroup any grouped columns, add columns at the end until there are 48 (A to AV), then move whole columns (`moveDimension`, which keeps values, formats and links) into the order of `sheet-and-notification.md` in the scan skill. Old letter to new letter:

`A A, H B, D C, C D, B E, G F, E G, F H, (new) I, (new) J, I K, L L, M M, N N, Q O, O P, K Q, P R, T S, X T, (new) U, R V, S W, U X, V Y, W Z, Y AA, Z AB, AA AC, AB AD, AC AE, AD AF, AE AG, AF AH, AG AI, AH AJ, AI AK, AJ AL, AK AM, J AN, (new) AO`

Read rows 1 to 3 back and check every header before going on.

## 2. Work out the new values beside the old ones
Statuses and types change in thousands of rows, so let formulas do it in AP to AV, read them back, and only then paste them as values. Put one array formula in row 1 of each column:

| Column | New value of | Rule |
|---|---|---|
| AP | Stage | the old Status when it is `Received`, `Assessment`, `Interview`, `Offer` or `Referral` |
| AQ | Status | `Unscored` → `Pre-score`; `New` → `Pending`; `Resume ready` → `Resume-Ready`; `Received` → `Applied`; `Assessment`, `Interview`, `Offer` → `Shortlisted`; `Dealbreaker` → `Deal-breaker`; `Referral` → `Resume-Ready` with a resume link, else `Pending`; `Skipped: <reason>` → `Pending`; `Skipped`, `Not interested`, `Withdrawn`, and `Unscored` with Gaps `Duplicate of …` → `Expired`; `Applied`, `Rejected`, `Expired` stay |
| AR | Apply type | `Referral` for the old Status `Referral`; else `Company site` for the employers `apply-forms.md` lists by name, whatever was marked before; else the looked-up type (step 3); else `Easy Apply` and `Company site (quick)` → `Resume Only`, `Company site (long)` → `Long`; else the rule of `apply-forms.md` for the job link; else blank |
| AS | Reason | `Duplicate of <id>` from Notes or Gaps, the old `Skipped: <reason>`, `Not interested` or `Withdrawn`, else the Reason it had |
| AT | Expired on | today for a row that becomes `Expired` now, else what it had, as `YYYY-MM-DD` text |
| AU | Was | the Status it had, in the new words |
| AV | Final CL link | the link after `Cover letter` in Notes, when there is one |

Count each old and new pair, such as `New` to `Pending`, before pasting. The counts must add up to the rows, and no row may be left without a Status.

## 3. Look up the apply types
Old sheets have many blank types, and don't know which forms take a cover letter. `apply-forms.md` says how to look them up, without LinkedIn. Do the open scored jobs first, then the rest in batches: it needs no hurry, and a blank type is right when nothing is known. Bring many results in at once as a small tab with Job ID and Apply type, with a letter in front of each ID so Sheets keeps it as text, read by a `VLOOKUP` in AR, and delete that tab afterwards.

## 4. Paste, and finish
1. Turn AP to AV into plain values first (paste them as values onto themselves): the formulas read E and F, so they would change while you paste. Then paste them as values over AO, E, F, AI, AH, AJ and I. Read a few rows back, then delete columns AP to AV.
2. Write the headers that are new or changed: I `Final CL link`, J `Connection`, S `Analysis Link`, T `Final Resume Fit Score`, U `Final CL Fit Score`, AO `Stage`, and since v0.35.0 Q `Posted Date`, R `Found Date`, AE `Last Update Date`.
3. Install D1 and AM1 and the three view formulas in A1 from the scan skill's `sheet-views.md`. Give `Top jobs` 10 columns, `Applied` 27, `Expired` 24.
4. Set the number formats, the two dropdowns and readable column widths in every tab (the old widths stay with the position, not the content, in the view tabs), group and collapse V to AB, AD, and AF to AO (AC and AE stay in sight), freeze row 1.
5. Sort `All jobs` by Total score (`sheet-views.md`, Sorting All jobs), then put the filters back without a sort, with the criteria on the same columns' new positions. A filter on Status needs the new words.
6. In Settings, rename the values `Applied` of `inbox_applied_label` to `Application`, and add `inbox_shortlisted_label` with `Shortlisted`, when the user hasn't chosen other names. Rename the Gmail label `Applied` too, so labeled emails keep it.
7. Fill Final CL link and Final CL Fit Score for cover letters found in Drive by their Job Ref.
8. Create the `Progress` tab (`progress-log.md`) and write a row for all work that is unfinished today.

## 5. Check
Compare with the backup by job link, not by row number. A job scored after the backup was made differs, and that is fine:
- the same number of jobs, and the same old and new Status pairs as counted in step 2;
- CV fit, Estimate and Rank bonus unchanged in every row;
- Total score the same, except where the quick-to-apply points changed because the Apply type did;
- `Top jobs` lists the same jobs as before, plus open referrals;
- no `#REF!`, `#ERROR!` or `#N/A` in any tab, and each view has its formula in A1.

If a check fails and it isn't clear why, restore from the backup copy. Then append a Runs row with Type `Migration` and what was moved, and tell the user in one line.

Connection stays blank: it is filled by `find-contacts`, or from the user's own LinkedIn export of connections, never guessed.
