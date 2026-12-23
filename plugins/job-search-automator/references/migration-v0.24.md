# One Total score, and Unscored jobs (v0.24.0)

Up to v0.23 column C of `All jobs` held the CV match only, or an estimate for jobs nobody had read, while `Top jobs` was sorted by a second score. Since v0.24.0 (Sam, 2026-12-23) there is one score, the **Total score** from 0 to 100, in column C everywhere. A job that hasn't been read in full has the Status `Unscored` and no score, and there is no `To score` tab.

Run this once, unattended, the first time a run finds that `All jobs` AI1 isn't `CV fit`. It works from any layout of v0.18 or later, and replaces the v0.22 and v0.23 updates.

## Steps
1. **Keep a copy.** Copy the master sheet in the `Job Search Automator/` folder as `Job Search Master - before v0.24 (<YYYY-MM-DD>)`.
2. **Settings.** Add the rows that are missing: `easy_apply_points` `5`, `cv_points` `80` (`90` when the user needs no sponsorship) and `goal_score` `65`. If `visa_points` holds `10/6/3` or a date, rewrite it as `config.md` describes.
3. **Filter.** If `All jobs` has a filter, note its range and criteria, then clear it (`clearBasicFilter`): a paste skips the rows a filter hides.
4. **Helper columns.** Make sure the grid has 40 columns (A to AN). In one request, write these formulas in AL1, AM1 and AN1, with `<n>` the last grid row:
   - AL1: `=ARRAYFORMULA(IF((S1:S<n>="Quick")*(B1:B<n>="New"),"Unscored",IF(B1:B<n>="",,B1:B<n>)))`
   - AM1: `=ARRAYFORMULA(IF((S1:S<n>="Quick")+(C1:C<n>=""),,IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(C1:C<n>),"^\d+")),)))`
   - AN1: `=ARRAYFORMULA(IF((S1:S<n>="Quick")*(C1:C<n><>""),IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(C1:C<n>),"^\d+")),),))`

   **Read them back before going on:** they must show values. Never send step 5 in the same request as step 4: the formulas aren't worked out yet then, and the paste would empty the Status column.
5. **Move the values.** In one request, so nothing can change in between: clear AI1 and the rest of AI, then paste **values only** (`PASTE_VALUES`, whole columns with row 1) from AL to B, and from AM and AN to AI and AJ. This is the one place where `copyPaste` is allowed, because the filter is off and whole columns move onto themselves.
6. **Check against the copy, by job link:** every Status is the same as before, except that `New` with Score type `Quick` is now `Unscored`; AI holds the old number of every Deep or Manual row; AJ that of every Quick row. If anything differs, stop, tell the user, and leave the copy.
7. **Formulas.** Delete the helper columns AL to AN. Clear column C, then write the headers AI1 `CV fit`, AJ1 `Estimate` and X1 `CV fit after`, and the C1 and AK1 formulas from the scan skill's `references/sheet-views.md`. If a Score after (X) has sub-scores in brackets, keep only the number. Format C, AI and AJ as `0`, remove the grey format for `Quick` rows and the notes on C1 and S1, and take AJ and AK into the collapsed column group.
8. **Views.** Write the `Top jobs` A2 formula again and its headers R1 to T1 `Analysis Link | CV fit after | Days listed`, and clear U. In all three views, C1 is `Total score`; in `Applied`, S1 is `CV fit after`. Delete the `To score` tab.
9. **Filter.** Set the user's filter again over every row and columns A to AK, with the same criteria and no `sortSpecs`. If it hid `New`, hide `Unscored` too.
10. **Check.** No `#REF!` in C1, AK1 or the views; no `Unscored` row has a Total score; `Top jobs` runs from the highest Total score down.
11. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.24 one total score`.

Without the Sheets connector, do the same through the page: Ctrl+C on the helper column, then Ctrl+Shift+V (values only) on the target column.
