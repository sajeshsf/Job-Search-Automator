---
name: "setup-daily-scan"
description: "This skill should be used when a user wants to set up, or change, the daily LinkedIn job scan and their daily top 10 jobs, for example \"set up my daily job scan\", \"get started with Job Search Automator\", \"onboard me\", \"change my job search filters\" or \"schedule my LinkedIn scan\". It collects the user's CV, target roles and locations, creates their private tracker sheet, has them pick their Chrome, runs one test scan and creates the cloud schedule. It never applies to jobs."
---

# Set Up the Daily Scan

Walk a new user from install to a working daily top 10. Work for any user: never assume a name, time zone, role, location or browser. Ask one short question at a time, and keep the user's data private: it goes only into their own Google Drive and Sheets, never into the plugin folder or a repository.

If the user already has a `Job Search Tracker` with a filled-in `Settings` tab, show their current settings and ask what they want to change. Skip the steps they don't need.

## Hard rules
- **Never submit an application,** and never message, connect, follow or save anything on LinkedIn.
- **Never invent the user's details.** Ask for anything you need.
- Stop at any LinkedIn sign-in, captcha or verification screen, and ask the user to deal with it themselves in Chrome.

## Step 1: Check what's connected
Check that the Google Drive and Google Sheets connectors work, and that Claude in Chrome lists at least one browser (`list_connected_browsers`). For anything missing, tell the user what to connect, in one line each:
- Google Drive and Google Sheets: connect them in Claude's connector settings.
- Claude in Chrome: install the extension in the Chrome they use for LinkedIn, sign in to Claude in it, and sign in to LinkedIn in that Chrome.
Wait until all three work.

## Step 2: Master CV
Ask the user to upload their CV (PDF or document) or attach it from Google Drive. Store it exactly as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes. Read it, then tell the user in one line the target level and roles it suggests, as a starting point for Step 3.

## Step 3: Searches
Ask what jobs they want: job titles (up to 5) and locations (cities, countries, or "Remote"). Offer, as an alternative, to paste LinkedIn search URLs they already use.
- For each title and location pair, build a search URL as `references/search-urls.md` describes, and give it a short name such as `Engineering Manager – Berlin`.
- Use pasted URLs exactly as written.
- Show the list and ask the user to confirm or edit it. Keep it to at most 6 searches, because each one takes time in the daily run.

## Step 4: Tracker and settings
Follow `${CLAUDE_PLUGIN_ROOT}/references/config.md`:
1. Find or create the `Job Search` folder in My Drive and the `Job Search Tracker` spreadsheet inside it.
2. Set the spreadsheet's time zone to the user's time zone. Ask for it if you can't tell; never assume.
3. Create the tabs `LinkedIn Daily`, `Today`, `Runs` and `Settings` if missing, with the header rows from `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/sheet-and-notification.md`, `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/scheduled-runs.md` and `config.md`.
4. Write the `search` rows and the defaults (`max_jobs_per_search` 25, `sheet_tab` LinkedIn Daily, `top_n` 10). Ask whether they want a different number of daily top jobs than 10.

## Step 5: Pick the Chrome
Call `list_connected_browsers` and ask the user which browser the daily scan may use. List every connected browser by name and device ID, and don't pick one yourself. Save the device ID as `browser_device_id`, then call `select_browser` with it.

## Step 6: Test scan
Tell the user a test scan will open a new tab in that Chrome and read LinkedIn for a few minutes. Ask them to stay signed in to LinkedIn. Then run the `linkedin-daily-job-scan` skill in its normal (not scheduled) mode, limited to the first search and 5 listings so it's quick. Show the result and the link to the `Today` tab. If it stops at a checkpoint, explain what the user must do, and repeat the test after they confirm.

## Step 7: Daily schedule
Follow `references/schedule.md` to create a cloud scheduled task that fires every hour from 8 AM to 8 PM in the user's time zone. Ask for other hours if they prefer. The scan runs once a day, the first time their Chrome is online. If you can't create the task from this session, give the user the exact steps from that file instead.

## Step 8: Wrap up
Tell the user, in a few lines:
- when the scan will run, and that it needs their Chrome open with the extension on and LinkedIn signed in
- where the daily top 10 appears (the `Today` tab, plus the notification)
- how to change searches (edit the `Settings` tab, or run this skill again)
- that they can ask "run the daily application pipeline" to get tailored resumes for the top 10
- that automated browsing goes against LinkedIn's user agreement, so they use it at their own risk, and the scan keeps a slow, read-only pace
