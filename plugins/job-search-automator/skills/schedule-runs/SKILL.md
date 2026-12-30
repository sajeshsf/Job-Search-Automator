---
name: "schedule-runs"
description: "Schedules the daily job search runs, or changes and stops them. Use for \"schedule my job search\", \"run it at 7 PM instead\" or \"stop the night runs\"."
---

# Schedule Runs

Make the user's recipes run by themselves at the times they want. The runs are started through `daily-autopilot`.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, `${CLAUDE_PLUGIN_ROOT}/references/config.md` for the times, and `${CLAUDE_PLUGIN_ROOT}/references/recipes.md` to see which runs have anything to do.

## Steps
1. **What to schedule:** only runs whose recipe isn't empty. The late read only when `save-postings` is in the evening recipe and `linkedin_search` is `on` (a sheet that has `search` rows but no `linkedin_search` row counts as `on`).
2. **When:** the times the user gave, else the defaults: evening 20:00; late read 02:30 (at least 6 hours after the evening run); analysis hourly from `night_start` to one hour before `night_end`, and at 10:00, 12:00, 14:00, 16:00 and 18:00 unless `day_batch` is 0; housekeeping at `housekeeping_time`. All in the user's time zone.
3. **How:** as `references/chrome-shortcuts.md` describes, with the first option this tool supports. A tool without a scheduler: say so, and give the prompt to run by hand.
4. **Look first:** list the schedules that exist. Change the one that does this job instead of adding a second. Two schedules that score jobs, or two that search, must never run side by side. Never touch a schedule that isn't part of the job search.
5. **Tell the user** each run's name and time, what it needs (their computer and Chrome open for a LinkedIn search), and how to stop it.

Never schedule a run that would apply, send or message: no recipe does.
