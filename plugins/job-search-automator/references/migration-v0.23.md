# Plain fit scores and the longer Top jobs list (v0.23.0)

Two parts, each run on its own when its check finds the old form.

## Fit score as a plain number

Up to v0.22 a Fit score could read `72 (22/24/12/14)` for a job read in full or `58 (card)` for an estimate from the search card. Since v0.23.0 it holds only the number.

Run this once, unattended, the first time a run finds a Fit score (`All jobs` C) that contains `(`.

1. **Keep a copy.** Save Job ID, Fit score and Score after of every row whose Fit score has sub-scores as a file `Fit scores before v0.23 (<YYYY-MM-DD>)` in `Job Search Automator/`. Jobs without an analysis Doc have their sub-scores nowhere else.
2. **Check Score type first.** Every row with `(card)` must have Score type (S) `Quick`. If one doesn't, look for a full score in its Notes or analysis Doc and write that as its Fit score; if there is none, set its Score type to `Quick`.
3. **Strip the text.** In C2 and down, replace the regular expression `\s*\((card|\d+/\d+/\d+/\d+)\)$` with nothing (the connector's `findReplace` with `searchByRegex` on that column only, or Edit > Find and replace in the page). It works on rows hidden by a filter, and the cells become numbers. Do the same in X (Score after).
4. **Mark the estimates.** Add the grey format and the header note described in the scan skill's `references/sheet-and-notification.md`.
5. **Check.** No cell in C or X contains `(`, and `Top jobs` shows the same jobs in the same order as before.
6. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.23 plain fit scores`.

## Top jobs keeps every resume-ready job
Run this once, unattended, the first time a run finds that `Top jobs` R1 is not `Total score`. Only formulas, headers and formats change; no job row is touched.

1. **Rank score.** Write the `All jobs` AI1 formula again from the scan skill's `references/sheet-views.md`, with the formula-update call.
2. **Top jobs.** Write its A2 formula again from the same file, then the headers R1 to U1: `Total score | Analysis Link | Score after | Days listed`. Set the formats and the C1 note that file gives.
3. **Check.** Total score never goes up from one row to the next, and every `Resume ready` job in `All jobs` is in the list. If A2 shows `#REF!`, clear rows 2 and down and write the formula again.
4. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.23 Top jobs list`.
