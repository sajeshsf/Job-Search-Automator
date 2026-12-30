---
name: "setup-daily-scan"
description: "This skill should be used when a user wants to set up, or change, the daily LinkedIn job scan and their daily ranked jobs list, for example \"set up my daily job scan\", \"get started with Job Search Automator\", \"onboard me\", \"change my job search filters\", \"build searches from my CV\" or \"schedule my LinkedIn scan\". From one message with the user's CV and a few answers, it builds LinkedIn searches, creates their Drive folder and tracker sheet, runs a test scan, makes sample tailored resumes, and schedules the evening search and the night analysis. It never applies to jobs."
---

# Set Up the Daily Scan

Take a user from install to a hands-free daily job search in **one conversation turn after their first answer**. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: ask everything you need once, then run every step below to the end without asking the user to confirm or prompt again. Work for any user: never assume a name, time zone, role, location or seniority. Keep the user's data private: it goes only into their own Google Drive and Sheets, never into the plugin folder or a repository.

If the user already has a `Job Search Master` sheet with a filled-in `Settings` tab (or an older `Job Search Tracker`; rename it and its folder to match `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`), show their current settings in a short list, apply whatever change they asked for, and skip to the first step that still needs doing. If it has no `locations` row, ask the location question from Step 1 in the same message, save the answer, and add searches (Step 3) for any preferred location or work mode their current `search` rows don't cover. Keep their existing rows.

## Hard rules
- **Never submit an application,** and never message, connect, follow or save anything on LinkedIn.
- **Never invent the user's details.** If the CV doesn't show something, it goes in the one question list.
- Stop at any LinkedIn sign-in, captcha or verification screen, and ask the user to deal with it in Chrome. Then carry on from where you stopped when they say it's done.

## Step 1: One message, everything needed
Check quietly what's connected: Claude in Chrome tools (`list_connected_browsers`; if there's exactly one browser, select it and save it as `browser_device_id` without asking), and the Google Drive and Sheets connectors (if missing, use the browser for Google steps as `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` describes).

Then send **one** message that asks, as a short numbered list, only for what you don't have:
1. The CV: upload it or attach it from Google Drive (skip if attached already).
2. **Location preference**, as its own question with three parts, each pre-filled from the CV when an attached CV shows it (for example "Your CV says Seattle, WA"), so the user can confirm or correct it in a word:
   - **Where:** cities, regions or countries they want to work in (saved as `locations`).
   - **How:** remote, hybrid, on-site, or any mix (saved as `work_mode`).
   - **Relocation:** no, yes anywhere in those countries, or yes to named places (saved as `relocation`).
   Say in one line that searches and scoring both use this answer, and that jobs needing them on-site somewhere they ruled out stay out of their daily list.
3. Whether they need visa sponsorship to work in the country of the jobs and, if so, which visa and whether they already hold it and need a transfer (saved as `work_authorization`; jobs that rule them out are kept out of the top list, and jobs and companies that sponsor rank higher).
4. What matters most to them besides the CV match, in order: visa sponsorship, remote work, a leadership role, being near home (and where home is), quick applications. Optional: without an answer, keep the default points.
5. Their time zone, only if the CV and their locale don't make it clear.
6. The time each day for the search, when their computer and Chrome are usually on (optional; the default is 20:00), and the hours they sleep, for the analysis (optional; the default is 23:00 to 08:00, saved as `night_start` and `night_end`).
7. Only if Claude in Chrome isn't reachable: install the extension in the Chrome where they're signed in to LinkedIn and Google, and sign in to Claude in it.

Say in the same message what happens next: "Once you answer, I'll set everything up, run a short test scan in your Chrome and make sample resumes. You don't need to do anything else until it's done." Then wait for the answer. This is the only question of the setup.

## Step 2: Master CV
Store the CV as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes, so it ends up in Drive.

## Step 3: Searches from the CV
Follow `references/search-from-cv.md`: read the target profile from the CV and the answers, build 3 to 8 searches and their URLs with `references/search-urls.md`. Add any LinkedIn search URLs the user pasted, exactly as written. Don't ask for confirmation: list them with one line each on why they fit, and say they can change them any time in the `Settings` tab.

## Step 4: Drive folder and master sheet
Follow `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` and `config.md`:
1. Find or create the `Job Search Automator` folder in My Drive and the `Job Search Master` sheet inside it.
2. Set the sheet's time zone to the user's. The Job Refs use it.
3. Create the tabs `Settings`, `Runs`, `Progress`, `Weekly`, `All jobs`, `Top jobs`, `Applied` and `Expired` if missing. Take the header rows from `config.md`, the scan skill's `references/sheet-and-notification.md` and `references/scheduled-runs.md`, `${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`, and the weekly-search-review skill's `references/weekly-report.md`. Then install the formulas from the scan skill's `references/sheet-views.md`: the Total score in `All jobs` D1, the Score breakdown in AM1, and the view in A1 of `Top jobs`, `Applied` and `Expired`, each view tab protected with a warning. If the user doesn't need visa sponsorship, set `cv_points` to `90`, so the best possible total is still 100. If they gave priorities, set the point settings in that order, as the example in the scan skill's `references/two-pass-scoring.md` shows, with a sum of 100. Leave an older `All Jobs` tab as it is. If the user's Drive has day sheets from v0.14 or earlier, move them in as `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.15.md` describes.
4. Write the `search` rows, `cv_drive_link`, `work_authorization`, the location answer as `locations`, `work_mode` and `relocation`, and every default from `config.md` (a Top 25, with a resume for the first 10), so the user can see and edit them. Change only rows the user is setting now or that are missing.

5. If the user needs a work permit for the US or Canada and wants to work there, create the empty `Companies of Interest` sheet as `${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md` describes; the runs fill it. For anyone else, create it when they name companies they want to work for.

## Step 5: Test scan
Say in one line that a test is reading LinkedIn in a new tab of their Chrome for a few minutes. Run the `linkedin-daily-job-scan` skill on the first search only, with `max` 20 cards and no daily floor, then the `score-jobs` skill by hand for at most 5 jobs. Never run `JSA.commit()` in the test: it would make the first real scan skip older postings. Don't write Runs rows for the test, so the real scan still runs today. It fills the master sheet's `All jobs` tab, and the `Top jobs` view shows the best of it; later runs add to it.

## Step 6: Sample resumes
Straight after the test scan, run the `daily-application-pipeline` skill by hand for the top 3 jobs of the master `Top jobs` tab, without a Runs row. The user now sees the finished product: the `Top jobs` list, and an analysis Doc and a tailored resume per job in today's folder.

## Step 7: Schedule the runs
Schedule the evening run, the late read, the analysis and the housekeeping of `daily-autopilot` as `references/chrome-shortcuts.md` describes. Use a scheduled task bound to this session if this environment offers one and has Claude in Chrome tools; otherwise give the shortcut prompts and their schedule steps. Use the times the user gave in Step 1, or the defaults. Every run adds to the same master sheet. In the shortcut case, also give the refill shortcut from the same file.

## Step 8: Wrap up
Tell the user, in a few lines:
- links to the master sheet, today's folder and the sample resumes
- when the evening run, the night and daytime analysis and the housekeeping start, and that Chrome must be open and signed in to LinkedIn for the evening run. Most of the analysis runs at night because reading every job uses a lot of Claude usage
- what each day brings: every job the scan sees goes into the master sheet's `All jobs` tab, every one whose title fits is read in full overnight, and by morning `Top jobs` shows the best 25 open jobs, new or from earlier days (and any other job with a resume ready), with an analysis Doc and a tailored resume (in that day's folder) for each of the first 10. If a posting turns out to be closed when they go to apply, they say so here and it moves to `Expired`. Every Friday, a review Doc on missing skills, reasons for rejections and search strategy.
- after applying, say "I applied to <company>" here (or use the refill shortcut): it is recorded, and the next job in the list gets its resume, so 10 are always ready
- or log an application yourself: set its Status to `Applied` in the `All jobs` tab (`Top jobs`, `Applied` and `Expired` are live views of it, so a job is never in two places); it moves to the `Applied` view at once (or set `Expired` to drop it for good). Applications made elsewhere can be added as an `All jobs` row with Status `Applied`. The daily housekeeping run also checks Gmail for replies to those applications (and confirmation emails for ones applied elsewhere), moves their Status forward, labels application confirmations `Application`, rejections `Rejection` and employers who come back `Shortlisted` in Gmail and saves reply drafts there, never sending anything. Set `inbox_sweep` to `off` in Settings to turn this off
- they review each resume and job and apply themselves; nothing is ever submitted
- how to change searches: edit the `Settings` tab, or run this skill again
- automated browsing goes against LinkedIn's user agreement, so they use it at their own risk. The scan keeps a slow, read-only pace.
