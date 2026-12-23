# Fit score as a plain number (v0.23.0)

Up to v0.22 a Fit score could read `72 (22/24/12/14)` for a job read in full or `58 (card)` for an estimate from the search card. Since v0.23.0 it holds only the number.

Run this once, unattended, the first time a run finds a Fit score (`All jobs` C) that contains `(`.

1. **Keep a copy.** Save Job ID, Fit score and Score after of every row whose Fit score has sub-scores as a file `Fit scores before v0.23 (<YYYY-MM-DD>)` in `Job Search Automator/`. Jobs without an analysis Doc have their sub-scores nowhere else.
2. **Check Score type first.** Every row with `(card)` must have Score type (S) `Quick`. If one doesn't, look for a full score in its Notes or analysis Doc and write that as its Fit score; if there is none, set its Score type to `Quick`.
3. **Strip the text.** In C2 and down, replace the regular expression `\s*\((card|\d+/\d+/\d+/\d+)\)$` with nothing (the connector's `findReplace` with `searchByRegex` on that column only, or Edit > Find and replace in the page). It works on rows hidden by a filter, and the cells become numbers. Do the same in X (Score after).
4. **Mark the estimates.** Add the grey format and the header note described in the scan skill's `references/sheet-and-notification.md`.
5. **Check.** No cell in C or X contains `(`, and `Top jobs` shows the same jobs in the same order as before.
6. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.23 plain fit scores`.
