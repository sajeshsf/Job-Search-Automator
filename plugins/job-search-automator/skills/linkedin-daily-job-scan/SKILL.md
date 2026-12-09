---
name: "linkedin-daily-job-scan"
description: "This skill should be used when the user wants their LinkedIn job searches swept, scored against their CV and ranked into a daily shortlist, for example \"run the linkedin-daily-job-scan skill\", \"scan LinkedIn for new jobs\", \"run my daily job scan\" or \"find today's best jobs for me\". It reads LinkedIn in the user's own Chrome (read-only), sweeps up to about 1,000 results per search, deep-scores the most promising with the resume-jd-alignment-review rubric, writes a ranked top 25 with Job Refs to a dated Tracker sheet in Drive and notifies the user. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# LinkedIn Daily Job Scan

Sweep the user's LinkedIn searches, score the new jobs against their CV in two passes, and give them a ranked list for the day in a dated folder in their Drive (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run, and when something blocks the run, stop and notify. Usually the `daily-autopilot` skill starts this skill and then the resumes.

## Hard rules
- **Read-only on LinkedIn.** Never click Apply or Easy Apply, never message anyone, never save, follow, connect, react or dismiss anything, never change search filters. Only open pages, scroll, page through results and read.
- **Never submit an application** anywhere.
- **Stop at any checkpoint.** If LinkedIn shows a sign-in page, captcha, "verify you're human", security check or unusual-activity warning, stop the whole run at once. Do not try to solve, bypass or retry it. Notify the user and end.
- **Browse at a human pace.** Wait about 3–6 seconds between page loads, vary the delay, and load one page at a time.
- **Use new tabs only.** Never read, reuse, navigate or close a tab the user already had open.
- **Never invent scores or facts.** Score only from what was actually read and the CV.

## Step 0: Once a day
Open the master sheet's **Runs** tab (Step 1 says how to find it). If today already has a scan row whose Result is `Success` or starts with `Stopped`, end at once: write nothing and send no notification. This makes an hourly schedule safe (see `references/scheduled-runs.md`). Skip this check only when the user starts the scan by hand and asks for a fresh run.

## Step 1: Load settings
Read the user settings as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes: the `Settings` tab of the `Job Search Master` sheet. In a Chrome shortcut, the prompt gives the master sheet's URL. Use the `search` rows, `max_jobs_per_search`, `deep_score_n`, `top_n`, `contacts_n` and `sheet_tab`.

In a Claude Code session that drives Chrome through Claude in Chrome tools, also use `browser_device_id`: if it isn't set, call `list_connected_browsers`. If exactly one browser is connected, use it; if several are, ask the user to pick (list every browser by name and device ID). Save it and call `select_browser`. A Chrome shortcut already runs in the user's browser and needs no browser ID.

## Step 2: Read the CV once
Get the master CV as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes (in a shortcut, open `cv_drive_link` in a tab). Read it in full once. From it, note the user's **target profile**: current and recent titles, seniority, core domains and technologies, and locations. The quick score in Step 4 uses it. Also read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`), for dealbreakers. If the CV can't be read, notify and stop.

## Step 3: Load the master list
Note the date and time now, in the user's time zone: it's this run's start time for the Job Refs. Read the Date found, Job ID, Title and Company columns of the `sheet_tab` tab (`All Jobs`) (create the tabs and headers from `references/sheet-and-notification.md` and `references/scheduled-runs.md` if missing). Build two sets of already-seen jobs: Job IDs, and **repost keys** for rows whose Date found is within the last 60 days.

## Step 4: Pass 1, the sweep
Open one new tab. For each `search` row, in order:
1. Load the search URL exactly as written. Check for a checkpoint.
2. Read every job card on the page (scroll the results list so all 25 load). For each card, record title, company, location, posted date (as a calendar date, see `references/sheet-and-notification.md`), job ID and whether it says "Reposted". The job ID is the number in `currentJobId=` or `/jobs/view/<id>`.
3. Go to the next page of results, at a human pace, until the results end or `max_jobs_per_search` cards are read (default 1000, which is about 40 pages and LinkedIn's own limit). If LinkedIn starts returning the same page again, move to the next search.
4. Drop cards whose job ID or repost key is already seen in All Jobs or earlier in this run. Keep the first search a job appeared in as its source. Count reposts skipped.
5. Give every remaining card a **quick score** from 0 to 100 using `references/two-pass-scoring.md`. This uses the card only, with no job page opened.

Keep only the cards' fields in memory, not page text. Record the totals: cards read and new cards per search.

## Step 5: Pass 2, the deep score
Take the `deep_score_n` new jobs with the highest quick scores (default 75). For each one, open its job page in the same tab, expand "See more" (reading, not an action) and read the full job description. If it won't load after one retry, mark it **JD unavailable**.

Apply the `resume-jd-alignment-review` scoring rubric exactly as that skill defines it (overall fit /100 from hard requirements /30, experience depth /30, evidence and metrics /20, language match /20). Do not write the full report. Record only:
- **Fit score** with sub-scores, such as `72 (22/24/12/14)`
- **Strengths:** the top 3 matching CV achievements, a few words each
- **Gaps:** the top 3 critical gaps. If a JD hits a profile dealbreaker, add `Dealbreaker: <which>` first.
- **Missing keywords:** high-weight JD keywords absent from the CV, at most 8

Score each job independently, as if seeing it for the first time.

## Step 6: Contacts for the very top
Rank the deep-scored jobs by fit score. For the top `contacts_n` (default 10) only, find up to 3 people to reach out to, as `references/sheet-and-notification.md` describes under Contacts. This is reading only: never connect, message, follow or view-request anyone.

## Step 7: Rank, tag and write
1. Rank the deep-scored jobs by fit score (ties: more recent posting first). Give each of the top `top_n` (default 25) its **Job Ref**, `DDMMYYYYHHMMxx_`, from the run's start time and its rank, as `drive-layout.md` describes.
2. Append one row per deep-scored job to `All Jobs`, ranked, with Status `New` and the Job Ref in column P for the top `top_n`. Never edit or delete existing rows.
3. Create the folder `Job Search Automator/<YYYY-MM-DD>/` and in it the Google Sheet `<YYYY-MM-DD> Tracker` with the top `top_n` jobs, using the layout in `references/sheet-and-notification.md`.
4. Append a row to the **Runs** tab, with Type `Scan`: date, time, `Success`, new jobs written, and notes (cards read, new cards, deep-scored, reposts skipped, JD unavailable).

If the run stops early, write any rows already scored, then append a `Stopped: <reason>` row to Runs.

## Step 8: Notify and report
Notify once, using the format in `references/sheet-and-notification.md`: the top 3 (title, company, score), the number ranked, and the day's Tracker link. Close only the tabs this run opened. End with the final message: the top `top_n` table with links, the run totals and the sheet link.
