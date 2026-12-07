# User config

Every skill that needs the user's settings reads them from one private file in their Google Drive, so the same settings work in a local session and in a cloud scheduled task. Never write the config, or any value from it, into the plugin folder or a repository: the repository is public.

## Location
`Job Search/job-search-automator-config.json` in the user's My Drive, read and written with the Google Drive connector. Find it by name inside the `Job Search` folder.

## Keys
The format matches `${CLAUDE_PLUGIN_ROOT}/config/searches.example.json`.

| Key | Meaning | Default |
|---|---|---|
| `searches` | List of `{ "name", "url" }` LinkedIn search URLs. Use each URL exactly as written. | required |
| `cv_drive_link` | Drive link to the master CV. Written by the skills (see `master-cv.md`); never ask the user to type it. | none |
| `browser_device_id` | The Chrome browser the scheduled scan may drive, as picked by the user from `list_connected_browsers`. | none |
| `max_jobs_per_search` | Listings collected per search | 25 |
| `sheet_name` | Tracker spreadsheet name | `Job Search Tracker` |
| `sheet_tab` | Tracker tab for scanned jobs | `LinkedIn Daily` |
| `top_n` | Matches in the notification, contacts and pipeline | 10 |

## Reading
1. Find and read the file. Parse it as JSON. Apply the defaults for missing keys.
2. If it is not in Drive but `~/.job-search-automator/config.json` exists (an older local config), copy that content to the Drive file, tell the user in one line, and use it.
3. If neither exists, or `searches` is empty:
   - Interactive session: ask the user for their LinkedIn search URLs (run the search on LinkedIn, copy the address bar), create the `Job Search` folder if needed, write the file, and continue.
   - Unattended run: stop and notify that the config is missing, naming the Drive path.
4. If the JSON does not parse, do not overwrite it. Stop and tell the user (or notify, in an unattended run) which file is broken.

## Writing
Change only the keys the task needs, and keep every other key and value as it was. Write the whole file back as pretty-printed JSON.
