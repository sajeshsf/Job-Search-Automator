# Same columns in every view (v0.19.0)

Up to v0.18 the `Top jobs`, `Applied` and `Expired` views each had their own column order. Since v0.19.0 (Sam, 2026-12-23: the same columns in the same order everywhere, for muscle memory) every view starts with `All jobs` A to Q in the same order, and its own extra columns come after Q. Only the views change: nothing is written to `All jobs`, and no job row moves.

Run this once, unattended, the first time a run finds that `Top jobs` E1 is not `Job link`.

## Steps
1. **Each view tab** (`Top jobs`, `Applied`, `Expired`): clear the whole tab from A1 down with the values API (never `copyPaste`, `cutPaste` or `repeatCell`). Keep the tab, its protection and any filter.
2. **Headers.** Write row 1 as the scan skill's `references/sheet-and-notification.md` lists the view's columns: A to Q are `Job Ref | Status | Fit score | Title | Job link | Final Resume link | Apply type | Company | Location | Contacts | Posted | Strengths | Gaps | Missing keywords | Source search | Found | Notes`, then the view's extras.
3. **Formula.** Write the view's formula in A2 with the formula-update call, exactly as the scan skill's `references/sheet-views.md` gives it.
4. **Formats.** Column formats that belonged to the old order now sit on other columns: set the view's columns to plain text, except Fit score and Score after as numbers. If a view has a filter whose criteria point at the old columns, leave the filter and note it in the Runs row so the user can redo it.
5. **Check.** Read each view back. A2 should show a Job Ref or blank, B a Status, E a job link. A `#REF!` means a cell below A2 still holds a value: clear rows 2 and down again and rewrite the formula.
6. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.19 view columns` and any filter that needs redoing.

## Sponsorship points
Run this once too, the first time a run finds that the formula in `All jobs` AI1 doesn't contain `visa (\d+)`, even if the view columns were already moved:
1. **Rank score.** Write the AI1 formula again from `sheet-views.md`, with the formula-update call. Read AI back: every Deep row shows a number.
2. **Old bonus text.** In column Y, `visa 5` was given only when the posting said it sponsors: rewrite it as `visa <first number of visa_points> (posting)`, keeping any `fresh` part. Write cells one by one with the values API.
3. **Settings.** Add the row `visa_points` with `10; 6; 3` if it's missing (with semicolons, because Sheets turns `10/6/3` into a date). If the row holds a date or the old form, rewrite it as `config.md` describes.
4. **Sponsors tab.** Only when `work_authorization` names H-1B: create it, look up the companies of every open Deep row in `All jobs` as the scan skill's `references/sponsor-lookup.md` describes, and write their Y.
5. **Weekly tab.** Add the header `Strategy` after `Market note`.
6. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.19 sponsorship points` and the number of companies found.
