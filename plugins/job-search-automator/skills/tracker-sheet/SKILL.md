---
name: "tracker-sheet"
description: "Creates, updates and repairs the job tracker Google Sheet: tabs, formulas, layout, archive. Use for \"make my job tracker sheet\", \"my Top jobs tab is broken\" or \"archive old jobs\"."
---

# Tracker Sheet

Look after the master sheet: `Job Search Master` in the user's `Job Search Automator` Drive folder. Other skills fill it with jobs; this one keeps its tabs, columns and formulas right.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` and `${CLAUDE_PLUGIN_ROOT}/references/config.md`. The columns are in `references/sheet-layout.md` and the formulas in `references/sheet-views.md`. Without Google connectors, work through the page (`${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`).

**No Google Drive?** Make the same thing as an Excel or CSV file with the columns A to U of `All jobs`, without the views, and say that scheduled runs need the Google Sheet.

## Create it
1. Find or make the folder and the sheet. Never make a second one.
2. Set the sheet's time zone to the user's: Job Refs use it.
3. Create the missing tabs: `Settings`, `Runs`, `Progress`, `Weekly`, `All jobs`, `Top jobs`, `Applied`, `Expired`. Headers: `config.md` (Settings), `sheet-layout.md` (job tabs), `${CLAUDE_PLUGIN_ROOT}/references/progress-log.md` (Progress), and:
   - Runs: `Date | Time | Type | Result | Jobs | Notes`
   - Weekly: `Week ending | Jobs analysed | Avg fit | Top missing skill | Top suggested change | Report | Market note | Strategy`
4. Install the formulas: Total score in D1, Score breakdown in AM1, and the views in A1 of `Top jobs`, `Applied` and `Expired`, each view tab protected with a warning. Then the checks at the end of `sheet-views.md`.
5. Write only settings that are missing. Never change a value the user has.

## Check it (in a run)
End at once, without a `Runs` row, when all of this is in order:
1. **Layout:** E1 of `All jobs` is `Status`. If not, bring it up to date once, in this order, after a backup copy:
   - older day sheets (`<YYYY-MM-DD> Jobs`) and no `Jobs` or `All jobs` tab: the v0.15 part of `references/migrations-before-v0.34.md`
   - a `Jobs` tab: the v0.17 part of `references/migrations-before-v0.34.md`
   - only if AI1 isn't `CV fit`: no `Applied Date` in AA, or stored rows in the view tabs: the v0.18 part of `references/migrations-before-v0.34.md`; `Top jobs` E1 not `Job link`, or no `visa (\d+)` in AI1's formula: the v0.19 part of `references/migrations-before-v0.34.md`; then the v0.24 part of `references/migrations-before-v0.34.md`
   - `references/migration-v0.34.md`
2. **Metadata Link:** if S1 of `All jobs` says `Analysis Link`, change that one cell to `Metadata Link`, and put the `Applied` and `Expired` formulas of `sheet-views.md` in again (their headers name it). The links stay as they are, and no backup is needed.
3. **Formulas:** the `Top jobs` formula is the one in `sheet-views.md`, and no `#REF!`, `#ERROR!` or `#N/A` in the views, D or AM. Repair as `sheet-views.md` says.
4. **Archive:** once a week (no `Archive` row in `Runs` since Monday), move old rows as `sheet-layout.md` says under Archive.

## Rules
- Never delete a row except in the archive step, after it was read back from the archive sheet.
- Make a backup copy before any change of layout.
- Never write into the view tabs or the formula columns, apart from the formulas.
- Leave columns after AO, and the user's own tabs, alone.

Say in one line what was made or repaired, with the sheet's link.
