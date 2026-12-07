# Scheduled runs

## How the schedule works
A cloud scheduled task fires every hour from 8 AM to 8 PM in the user's time zone, for example `CRON_TZ=America/Los_Angeles 0 8-20 * * *`, with the Google Drive and Google Sheets connectors. Each firing starts a fresh cloud session with this repository cloned. The cloud session reaches the user's own Chrome through the Claude in Chrome extension, so the scan only works while that Chrome is open with the extension connected.

Each firing either:
- ends straight away, because today's scan already happened,
- logs `Chrome offline` and ends, so the next hour tries again, or
- runs the full scan once and logs the result.

Task prompt, for a fresh session each time:
```
Run the linkedin-daily-job-scan skill in scheduled mode. Read and follow plugins/job-search-automator/skills/linkedin-daily-job-scan/SKILL.md from this repository, treating ${CLAUDE_PLUGIN_ROOT} as plugins/job-search-automator. Don't change the repository.
```

## Runs tab
A tab named `Runs` in the tracker spreadsheet, one row per scheduled firing that gets past the "already done" check. Write this header when creating it:

| Column | Header | Value |
|---|---|---|
| A | Date | `YYYY-MM-DD`, user's local time zone |
| B | Time | `HH:MM`, user's local time zone |
| C | Result | `Success`, `Chrome offline`, or `Stopped: <reason>` |
| D | New jobs | Rows appended this run (0 if none) |
| E | Notes | Searches run, reposts skipped, JD unavailable count, or what the user must do |

## Today is done when
Today has a row whose Result is `Success` or starts with `Stopped`. A stop (LinkedIn checkpoint, missing settings, unreadable CV) counts as done, so a blocked run is not repeated every hour. The user fixes the cause and runs the skill by hand, or the scan runs again tomorrow. `Chrome offline` does not count as done.

## Notifications in scheduled mode
- A full scan sends the normal notification from `sheet-and-notification.md`.
- A stop sends the "Stopped early" notification once.
- `Chrome offline` is silent, except on the last firing of the day (8 PM or later).
- An "already done" firing is silent and writes nothing.
