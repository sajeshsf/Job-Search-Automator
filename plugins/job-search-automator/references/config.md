# User config

Every skill that needs the user's settings reads them from a private **Settings** tab in the user's `Config` spreadsheet, so the same settings work in a Claude Code session and in a Claude in Chrome shortcut, and the user can edit them in Google Sheets. Never write the settings, or any value from them, into the plugin folder or a repository: the repository is public.

## Location
The spreadsheet `Config` in the `Job Search Automator` folder of the user's My Drive, tab `Settings`. The ten weights that the score formulas read (`top_n`, `cv_points`, `sponsorship_points`, `easy_apply_points`, `remote_points`, `remote_not_in`, `leadership_points`, `near_points`, `near_places`, `near_places_2`) are in the tab `Scoring` of `Jobs` instead, in the same layout. `files.md` lists the four files, and where the tabs are for a user from before v0.38. Use the Google Sheets and Google Drive connectors when available. In a Chrome shortcut, the prompt gives the spreadsheet's URL: read and write it through the page: jump to a cell with the Name Box, and read back what you wrote. The spreadsheet names are fixed so every skill can find them.

## Layout
Columns A to C, with the header row `Setting | Value | URL`. One row per setting, plus one row per search.

| Setting (A) | Value (B) | URL (C) | Default |
|---|---|---|---|
| `recipe_evening`, `recipe_night`, `recipe_day`, `recipe_housekeeping`, `recipe_applied`, `recipe_weekly` | Six rows: the skills each run of `daily-autopilot` starts, in order, separated by `;`. An empty value means that run does nothing | | the full recipe |
| `linkedin_search` | `on` or `off`: whether any skill may load LinkedIn pages. LinkedIn's user agreement doesn't allow automated access, so setup writes `off` for a new user until they turn it on | | `on` when the row is missing but there are `search` rows (a sheet from before v0.36), otherwise `off` |
| `search` | Short name of the search | LinkedIn search URL. Use it exactly as written. | none; one row each. Needed only for the LinkedIn search |
| `cv_drive_link` | Drive link to the master CV. Written by the skill that is given the CV; never ask the user to type it. | | none |
| `contact_signature` | The user's full name, phone number and email, separated by `;`, for the end of a message to someone they know, such as a referral request. Private: it never goes into a connection request to a stranger | | blank: read from the top of the master CV |
| `browser_device_id` | Only for Claude Code sessions that drive Chrome: the browser the user picked from `list_connected_browsers`. A Chrome shortcut doesn't need it. | | none |
| `work_authorization` | Whether the user needs visa sponsorship, for example `Needs H-1B sponsorship` or `US citizen`. Asked once at setup. Jobs whose JD rules the user out (no sponsorship, citizenship, US person or ITAR, clearance) are flagged in the analysis and kept out of the `Top jobs` tab. When the user needs sponsorship for the US, jobs at companies that sponsor H-1B and file for green cards (the `Companies of Interest` file, which also holds Canadian employers with LMIAs for a user who needs a permit there) are read first, and a JD that says it sponsors visas gets a ranking bonus , and for H-1B so does a company with recent approvals in the public USCIS data. Say whether the user already holds the visa (`Holds H-1B, needs a transfer`) or needs a new one: the weekly review reads rule changes differently for each. | | blank: nothing is flagged |
| `visa_points` | Ranking points for sponsorship, three numbers: the posting says it sponsors / the company had 10 or more H-1B approvals last fiscal year / it had 1 to 9. Used only when `work_authorization` says the user needs sponsorship. Write it with semicolons: Google Sheets turns `10/6/3` into a date. If the cell holds the old form, read it the same way. If it already shows a date such as `10/6/2003`, read month, day and the last digits of the year (10, 6, 3), then rewrite the cell as `10; 6; 3`. If the three numbers can't be told, use the default. | | `10; 6; 3` |
| `easy_apply_points` | Points in the Total score for a job with Apply type `Resume Only` (LinkedIn Easy Apply or another one-page form), which takes less time to apply to. `0` turns it off, the right value for a user who applies on company sites first. The formula reads it, so a change shows at once. | | `5` |
| `cv_points` | How many of the 100 points in the Total score come from the CV match. The rest are the most a job can get for the parts below, Easy Apply and a new posting (5). Keep the sum at 100: with the defaults, use `90` when the user needs no sponsorship. | | `80` |
| `sponsorship_points` | The most points sponsorship can give. The `visa` level in column AA (0 to 10) is scaled to it. Raise it when a visa is the user's first priority | | 10 |
| `remote_points` | Points for a job that can be done fully remote | | 0 |
| `remote_not_in` | Places whose remote jobs get no remote points, separated by `;`, for example `Canada; Ontario` for a user who wants US remote | | blank |
| `leadership_points` | Two numbers: points for head, director, VP, chief and manager titles; points for lead, founding and supervisor titles. Write it with a semicolon, such as `7; 4` | | none |
| `near_points` | Two numbers: points for a job in `near_places`; points for one in `near_places_2`, such as `4; 2` | | none |
| `near_places`, `near_places_2` | Two rows. Places near the user's home, separated by `;`, as postings write them (`CO; Denver; Cheyenne`): the first list for a drive, the second for a short flight. A city name that exists in several states needs its state (`Aurora, CO`) | | blank |
| `apply_first` | `company site`: for the first `pipeline_n` jobs, look for the same opening on the employer's own site and put its link in Notes (`rank-jobs`). Blank: off | | blank |
| `experience_tolerance` | How far below the years a posting asks for the user can be and still meet it, in percent. `25`: 8 years meet a posting that asks for 10. The scoring takes no points off for such a requirement. Blank: the years count as written | | blank |
| `locations` | Where the user wants to work: cities, regions or countries, separated by `;`, for example `Seattle, WA; Remote (United States)` or `Berlin, Germany; Remote (Europe)`. Asked once at setup. Searches are built from it, and every job's location is scored against it instead of guessing from the CV. | | blank: the CV's location, noted in the Runs row |
| `work_mode` | Work arrangements the user accepts: any of `remote`, `hybrid`, `on-site`, comma-separated. Asked at setup. | | `remote, hybrid, on-site` |
| `relocation` | `no`, `yes` (anywhere in the countries named in `locations`) or `yes: <places>`. Asked at setup. A hybrid or on-site job outside `locations` and the relocation places is a location dealbreaker, and a work mode the user doesn't accept is one too. | | `no` |
| `start_date` | The day the user's job search began, `YYYY-MM-DD`. Project weeks are counted from it (weeks run Monday to Sunday, and week 1 is the week that holds it), and totals over the whole search leave out anything earlier. Changing it changes no job and no score | | blank: no project weeks, and totals count everything |
| `max_jobs_per_search` | Job cards swept per search in pass 1 | | 1000 |
| `min_cards_per_day` | Job cards the day's first search run reads across all searches, at the least. A search normally asks only for jobs posted since its last run; if that gives fewer cards than this, it reads further back. Lower it for shorter runs. | | 1000 |
| `max_linkedin_requests` | Requests the searches may make to LinkedIn in any 6 hours, 10 job cards each. Reading postings may use 200 more; each posting is read once and saved. It protects the user's LinkedIn account from a rate limit, so raise it with care. | | 250 |
| `night_start`, `night_end` | Two rows. The hours, in the user's time zone, in which the analysis runs score jobs in bulk and make resumes, while the user doesn't need their Claude usage. The night may cross midnight: it is night from `night_start` on and before `night_end` | | `23:00`, `08:00` |
| `day_batch` | Jobs scored in each daytime analysis run (by default every 2 hours from 10:00 to 18:00), for what the night didn't finish. `0` turns the daytime runs off | | 25 |
| `housekeeping_time` | When the inbox and the `Networking` sheet are updated each day. It should come after the user wakes and before they start applying | | `09:00` |
| `scoring_model` | The model of the helper agents that read and score jobs. `fast` is the tool's lighter model that passed a 40-job test (Claude Sonnet); a model name such as `sonnet` works too. Resumes, cover letters, notes and drafts always use the best model, whatever this says | | `fast` |
| `parallel_scoring` | Batches of about 25 jobs scored at the same time, where helper agents are available. At most 3: more hits the user's Claude usage limit sooner. | | 3 |
| `top_n` | Best open jobs, from every day, in the master sheet's `Top jobs` tab. Jobs with Status `Resume-Ready` stay in the tab past this number until the user applies | | 25 |
| `company_searches_per_run` | Companies of interest without a public job board that are searched on the web per day, in the evening or the first night analysis run, for each of the two groups, longest ago first | | 25 |
| `calendar_log` | `on` or `off`: whether each application the user reports is added to their Google Calendar as a private event | | off |
| `calendar_log_minutes` | Length of that event, unless the user says how long it took | | 5 |
| `contacts_n` | Jobs at the top of the `Top jobs` tab that get contacts looked up by the `find-contacts` skill | | 10 |
| `network_tracker` | `on` or `off`: whether the housekeeping run adds people at newly applied companies to the `Networking` sheet (`network-tracker`) | | on |
| `network_people` | People listed per company in `Networking` | | 3 |
| `network_companies_per_run` | New companies added to `Networking` per run | | 15 |
| `network_note_limit` | Longest connection note, in characters. Use 200 for a free LinkedIn account. | | 300 |
| `pipeline_n` | Jobs at the top of the `Top jobs` tab that are kept ready to apply to: each gets a tailored resume first, then a cover letter if its form takes one, then its Metadata page (scores, analysis, checks, activity log) | | 10 |
| `inbox_sweep` | `on` or `off`: whether the housekeeping run checks Gmail for news on applied jobs (`inbox-status`) | | on |
| `inbox_lookback_days` | Days of mail the first check reads | | 30 |
| `inbox_drafts` | `on` or `off`: whether `reply-drafts` saves reply drafts in Gmail (never sent) | | on |
| `inbox_applied_label` | Gmail label `inbox-status` adds to application confirmation emails, or `off` for none | | Application |
| `inbox_rejection_label` | Gmail label `inbox-status` adds to rejection emails, or `off` for none | | Rejection |
| `inbox_shortlisted_label` | Gmail label `inbox-status` adds when an employer comes back about an application: asks for details, sends an assessment, invites to an interview or makes an offer. `off` for none | | Shortlisted |
| `cover_letters` | `on` or `off`: whether the runs write a cover letter for each of the first `pipeline_n` jobs whose Apply type is `Resume+CL`, or was before it became `Referral` | | on |

Ignore blank rows and rows whose Setting is not listed above (such as `sheet_tab`, `deep_score_n` or `parallel_searches` from older versions).

## Reading
1. Find the spreadsheets and read the `Settings` tab, and `Scoring` when a weight is needed. Apply the defaults for missing settings.
2. If the tab is missing in the new and the old place:
   - If `~/.job-search-automator/config.json` exists (an older local config), copy its values into the tab (create the spreadsheet and tab if needed), tell the user in one line, and use them.
   - Otherwise, in an interactive session, work from what the user says in the chat, and offer the `job-search-setup` skill once.
   - In an unattended run, stop and notify that the settings are missing, naming the spreadsheet and tab.

## Writing
Change only the row for the setting the task needs: update its Value in place, or append a row if it is missing (a weight in `Scoring`, anything else in `Settings`). Never reorder, clear or delete the user's rows.
