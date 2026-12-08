---
name: "setup-daily-scan"
description: "This skill should be used when a user wants to set up, or change, the daily LinkedIn job scan and their daily ranked jobs list, for example \"set up my daily job scan\", \"get started with Job Search Automator\", \"onboard me\", \"change my job search filters\", \"build searches from my CV\" or \"schedule my LinkedIn scan\". It collects the user's CV, builds LinkedIn searches from it, creates their private tracker sheet, runs a short test scan, and gives them the Claude in Chrome shortcuts to schedule the daily scan and the Friday review. It never applies to jobs."
---

# Set Up the Daily Scan

Walk a user from install to a ranked list of jobs every day, run from their own Chrome. Work for any user: never assume a name, time zone, role, location or seniority. Ask one short question at a time. Keep the user's data private: it goes only into their own Google Drive and Sheets, never into the plugin folder or a repository.

If the user already has a `Job Search Master` sheet with a filled-in `Settings` tab (or an older `Job Search Tracker`; rename it and its folder to match `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`), show their current settings and ask what they want to change. Skip the steps they don't need.

## Hard rules
- **Never submit an application,** and never message, connect, follow or save anything on LinkedIn.
- **Never invent the user's details.** Ask for anything you need.
- Stop at any LinkedIn sign-in, captcha or verification screen, and ask the user to deal with it in Chrome themselves.

## Step 1: Check what's connected
The daily scan runs inside the Claude in Chrome extension. Check, and tell the user in one line for each thing that's missing:
- The Claude in Chrome extension is installed in the Chrome where they're signed in to LinkedIn and Google, and they're signed in to Claude in it.
- In a Claude Code session: the Google Drive and Google Sheets connectors work, and `list_connected_browsers` shows their browser. If the connectors are missing, use the browser for Google steps as `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` describes.

## Step 2: Master CV
Ask the user to upload their CV (PDF or document) or attach it from Google Drive. Store it as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes. A Chrome shortcut can only read the CV from Drive, so make sure it ends up there.

## Step 3: Searches from the CV
Follow `references/search-from-cv.md`: read the target profile from the CV, propose 3 to 6 searches, and build their URLs with `references/search-urls.md`. Show them with one line each on why they fit, then ask the user to confirm, edit, or add their own LinkedIn search URLs (kept exactly as written). Also ask which locations and work types (remote, hybrid, on-site) they want, if the CV doesn't make it clear.

## Step 4: Drive folder and master sheet
Follow `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` and `config.md`:
1. Find or create the `Job Search Automator` folder in My Drive and the `Job Search Master` sheet inside it.
2. Set the sheet's time zone to the user's. Ask if you can't tell; never assume. The Job Refs use it.
3. Create the tabs `Settings`, `All Jobs`, `Runs` and `Weekly` if missing. Take the header rows from `config.md`, the scan skill's `references/sheet-and-notification.md` and `references/scheduled-runs.md`, and the weekly-search-review skill's `references/weekly-report.md`.
4. Write the `search` rows, `cv_drive_link` and the defaults from `config.md`. Ask whether they want a different daily list size than 25, or resumes for a different number of top jobs than 10.

## Step 5: Test scan
Tell the user a short test will open a tab in their Chrome and read LinkedIn for a few minutes, and that they should stay signed in. Run the `linkedin-daily-job-scan` skill by hand on the first search only, with at most 2 result pages and 5 deep-scored jobs, skipping its once-a-day check. Don't write a Runs row for the test, so the real scan still runs today. It still creates today's folder and Tracker; show the user both. If it stops at a checkpoint, explain what to do and repeat after the user confirms.

## Step 6: Chrome shortcuts and schedules
Give the user the three shortcut prompts from `references/chrome-shortcuts.md`, filled in with their repository and master sheet URL, with the steps to save and schedule them: the scan daily at 8 AM, the resumes daily at 10 AM, and the review every Friday. If the plugin came from someone else's repository, tell them they can use it as it is (the shortcut reads the public files), or fork it first to control when updates reach them.

## Step 7: Wrap up
Tell the user, in a few lines:
- the scan runs from Chrome at 8 AM, so Chrome must be open and signed in to LinkedIn. It sweeps up to about 1,000 jobs per search, and ranks the best 25 in a dated folder in `Job Search Automator`, each with a Job Ref.
- every Friday the review saves a Google Doc on missing skills, project areas and search strategy
- how to change searches: edit the `Settings` tab, or run this skill again
- at 10 AM, tailored resumes for the top 10 appear in the same dated folder as Google Docs named with their Job Ref. They review each resume and job there, and apply themselves.
- automated browsing goes against LinkedIn's user agreement, so they use it at their own risk. The scan keeps a slow, read-only pace.
