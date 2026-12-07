# User config

Every skill that needs the user's settings reads them from a private **Settings** tab in the user's tracker spreadsheet, so the same settings work in a local session and in a cloud scheduled task, and the user can edit them in Google Sheets. Never write the settings, or any value from them, into the plugin folder or a repository: the repository is public.

## Location
The spreadsheet named `Job Search Tracker` in the user's Google Drive, tab `Settings`. Use the Google Sheets connector to read and write it, and the Google Drive connector to find the spreadsheet by name. The spreadsheet name is fixed so every skill and every cloud run can find it.

## Layout
Columns A to C, with the header row `Setting | Value | URL`. One row per setting, plus one row per search. `${CLAUDE_PLUGIN_ROOT}/config/settings.example.csv` shows the layout with placeholder values.

| Setting (A) | Value (B) | URL (C) | Default |
|---|---|---|---|
| `search` | Short name of the search | LinkedIn search URL. Use it exactly as written. | at least one required; one row each |
| `cv_drive_link` | Drive link to the master CV. Written by the skills (see `master-cv.md`); never ask the user to type it. | | none |
| `browser_device_id` | The Chrome the scheduled scan may drive, as picked by the user from `list_connected_browsers` | | none |
| `max_jobs_per_search` | Listings collected per search | | 25 |
| `sheet_tab` | Tracker tab for scanned jobs | | `LinkedIn Daily` |
| `top_n` | Matches in the notification, contacts and pipeline | | 10 |

Ignore blank rows and rows whose Setting is not listed above.

## Reading
1. Find the spreadsheet and read the `Settings` tab. Apply the defaults for missing settings.
2. If the tab is missing or has no `search` rows:
   - If `~/.job-search-automator/config.json` exists (an older local config), copy its values into the tab (create the spreadsheet and tab if needed), tell the user in one line, and use them.
   - Otherwise, in an interactive session, ask the user for their LinkedIn search URLs (run the search on LinkedIn, copy the address bar). Create the spreadsheet and tab if needed, write the rows, and continue.
   - In an unattended run, stop and notify that the settings are missing, naming the spreadsheet and tab.

## Writing
Change only the row for the setting the task needs: update its Value in place, or append a row if it is missing. Never reorder, clear or delete the user's rows.
