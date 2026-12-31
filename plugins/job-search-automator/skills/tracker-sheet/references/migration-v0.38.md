# One-time move to the four sheets (v0.38)

v0.38.0 (Sam, 2026-12-30: "I only want the 4 master trackers- Jobs, Networking, Companies of Interest, Config") puts every list in one of four files. Which tab goes where: `files.md`. Do it only when the user asks. `Jobs` and `Networking` are the old `Job Search Master` and `Network Tracker` renamed, so their links and history stay.

Check each step's result before the next, and look at what is already there first, so a move that was cut off can go on. The renames come last: until then every run still finds the old files.

## Before
1. No run may write meanwhile: none is `In progress` in `Progress` with an update in the last 45 minutes, and none is due in the next hour. Otherwise wait.
2. Copy `Job Search Master`, `Network Tracker` and `Recruiter Tracker` in Drive, with ` backup <YYYY-MM-DD>` after the name.
3. If the job sheet has a layout from before v0.34, bring it up to date first (`SKILL.md`, Check it).

## 1. Config
1. Make `Config`. With `Job Postings` there, copy that whole file in Drive as `Config (in preparation)`: copying its large tab into another file fails with an internal error. Without it, make an empty spreadsheet of that name.
2. Copy the tabs `Settings`, `Runs`, `Progress` and `Weekly` from `Job Search Master` into it (`copyTo`, or Copy to in the tab's menu) and take `Copy of ` off their names. Set the time zone to the user's.
3. In `Config` `Settings`, delete the rows of the ten weights (`files.md`). Put `Postings` last.
4. Compare each tab with the original: the same rows, and for `Postings` the same Job IDs. Add postings that were saved after the copy.

## 2. Networking
1. Copy the tabs `Recruiters` and `How it is rated` from `Recruiter Tracker`, and `Connections` from `Job Search Master`, into `Network Tracker`. Take `Copy of ` off. The user's own columns (Status, dates, edited notes) must be the same in every row.
2. Put the counts of the `Recruiter Tracker` `Summary` tab below the ones in `Summary`, as formulas on `Recruiters`.
3. Rename the tab `Network` to `People at companies`. The formulas in `Summary` follow by themselves.

## 3. Jobs
1. In `Job Search Master` `Settings`, delete every row but the header and the ten weights, then rename the tab to `Scoring`: the formulas follow the name. Check that no Total score changed and that `Top jobs` lists the same jobs.
2. Delete the tabs `Runs`, `Progress`, `Weekly` and `Connections` there.

## 4. Names, then the old files
1. Rename `Config (in preparation)` to `Config`, `Network Tracker` to `Networking`, `Job Search Master` to `Jobs`.
2. Tell the user which scheduled prompts name an old file. A prompt with only a link to the job sheet still works.
3. Move `Job Postings` and `Recruiter Tracker` to the trash only when the user said so, after the comparisons above. If Drive refuses, give the user the links.
4. Append a `Runs` row with Type `Migration`, and say in one line what is where now.

If a check fails and it isn't clear why, stop before the renames: the old files still work as they are.
