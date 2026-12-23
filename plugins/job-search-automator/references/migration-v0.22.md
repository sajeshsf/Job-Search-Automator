# Easy Apply points (v0.22.0)

Run this once, unattended, the first time a run finds that the formula in `All jobs` AI1 doesn't contain `easy_apply_points`. Only the formula and one setting change; no job row is touched.

1. **Setting.** Add the `Settings` row `easy_apply_points` with `5` if it's missing.
   If `visa_points` holds `10/6/3` or a date, rewrite it as `config.md` describes.
2. **Rank score.** Write the AI1 formula again from the scan skill's `references/sheet-views.md`, with the formula-update call. Read AI back: every Deep row shows a number.
3. **Apply types.** Nothing to do now: the expiry check of each scoring run fills blank Apply types.
4. **Runs row:** Type `Migration`, Result `Success`, Jobs 0, Notes `v0.22 Easy Apply points`.
