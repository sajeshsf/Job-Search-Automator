---
name: "linkedin-daily-job-scan"
description: "This skill should be used when the user wants their LinkedIn job searches swept, scored against their CV and ranked into a daily shortlist, for example \"run the linkedin-daily-job-scan skill\", \"scan LinkedIn for new jobs\", \"run my daily job scan\" or \"find today's best jobs for me\". It reads LinkedIn in the user's own Chrome (read-only), sweeps up to about 1,000 results per search, deep-scores the most promising with the resume-jd-alignment-review rubric, adds them to the day's one Jobs sheet in Drive, keeps its Top 10 (with Job Refs) up to date across runs and notifies the user. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# LinkedIn Daily Job Scan

Sweep the user's LinkedIn searches, score the new jobs against their CV in two passes, and keep the day's ranked list up to date in one sheet in a dated folder in their Drive (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run, and when something blocks the run, stop and notify. Usually the `daily-autopilot` skill starts this skill and then the resumes.

## Hard rules
- **Read-only on LinkedIn.** Never click Apply or Easy Apply, never message anyone, never save, follow, connect, react or dismiss anything, never change search filters. Only open pages, scroll, page through results and read.
- **Never submit an application** anywhere.
- **Stop at any checkpoint.** If LinkedIn shows a sign-in page, captcha, "verify you're human", security check or unusual-activity warning, stop the whole run at once. Do not try to solve, bypass or retry it. Notify the user and end.
- **Browse at a human pace.** Wait about 3–6 seconds between page loads, vary the delay, and load one page at a time.
- **Use new tabs only.** Never read, reuse, navigate or close a tab the user already had open.
- **Never invent scores or facts.** Score only from what was actually read and the CV.

## Step 0: Can this run go ahead?
The scan runs every time it's triggered, and every run of a day adds to the same day sheet (see `references/scheduled-runs.md`). Open the master sheet's **Runs** tab (Step 1 says how to find it). If today has a `Scan` row that starts with `Stopped` for a LinkedIn sign-in, captcha or verification, end at once without notifying: the user has to clear it in Chrome. Skip this check when the user starts the scan by hand.

## Step 1: Load settings
Read the user settings as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes: the `Settings` tab of the `Job Search Master` sheet. In a Chrome shortcut, the prompt gives the master sheet's URL. Use the `search` rows, `max_jobs_per_search`, `deep_score_n`, `top_n` and `contacts_n`.

In a Claude Code session that drives Chrome through Claude in Chrome tools, also use `browser_device_id`: if it isn't set, call `list_connected_browsers`. If exactly one browser is connected, use it; if several are, ask the user to pick (list every browser by name and device ID). Save it and call `select_browser`. A Chrome shortcut already runs in the user's browser and needs no browser ID.

## Step 2: Read the CV once
Get the master CV as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes (in a shortcut, open `cv_drive_link` in a tab). Read it in full once. From it, note the user's **target profile**: current and recent titles, seniority, core domains and technologies, and locations. The quick score in Step 4 uses it. Also read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`), for dealbreakers. If the CV can't be read, notify and stop.

## Step 3: Find today's sheet and what's already seen
1. Note the date and time now, in the user's time zone: it's this run's start time, for the Found column and new Job Refs.
2. Find today's folder `Job Search Automator/<YYYY-MM-DD>/` and its `<YYYY-MM-DD> Jobs` sheet. Create them, with the `All jobs` and `Top 10` tabs and headers from `references/sheet-and-notification.md`, only if they don't exist. Never make a second sheet for the day.
3. Read Job ID, Title and Company from the `All jobs` tab of today's sheet and of each day folder's sheet from the last 7 days. Build two sets of already-seen jobs: Job IDs, and **repost keys**.
4. Update the master `Applied` tab (create it with its header if missing) from the last 7 days' `Top 10` tabs, as `references/sheet-and-notification.md` describes.

## Step 4: Pass 1, the sweep
Open one new tab. For each `search` row, in order:
1. Load the search URL exactly as written. Check for a checkpoint.
2. Read every job card on the page (scroll the results list so all 25 load). For each card, record title, company, location, posted date (as a calendar date, see `references/sheet-and-notification.md`), job ID and whether it says "Reposted". The job ID is the number in `currentJobId=` or `/jobs/view/<id>`.
3. Go to the next page of results, at a human pace, until the results end or `max_jobs_per_search` cards are read (default 1000, which is about 40 pages and LinkedIn's own limit). If LinkedIn starts returning the same page again, move to the next search. If today's sheet already had rows when this run started (a later run of the day), also move on after 2 result pages in a row with no new cards.
4. Drop cards whose job ID or repost key is already seen (Step 3) or earlier in this run. Keep the first search a job appeared in as its source. Count reposts skipped.
5. Give every remaining card a **quick score** from 0 to 100 using `references/two-pass-scoring.md`. This uses the card only, with no job page opened.

Keep only the cards' fields in memory, not page text. Record the totals: cards read and new cards per search.

## Step 5: Pass 2, the deep score
Take the `deep_score_n` new jobs with the highest quick scores (default 75). For each one, open its job page in the same tab, expand "See more" (reading, not an action) and read the full job description. If it won't load after one retry, mark it **JD unavailable**.

Apply the `resume-jd-alignment-review` scoring rubric exactly as that skill defines it (overall fit /100 from hard requirements /30, experience depth /30, evidence and metrics /20, language match /20). Do not write the full report. Record only:
- **Fit score** with sub-scores, such as `72 (22/24/12/14)`
- **Strengths:** the top 3 matching CV achievements, a few words each
- **Gaps:** the top 3 critical gaps. If a JD hits a profile dealbreaker, add `Dealbreaker: <which>` first. Read the whole JD, boilerplate at the end included, for work-authorization lines: if the `work_authorization` setting says the user needs sponsorship and the JD says no sponsorship, US citizens only, US person or ITAR, or a security clearance, add `Dealbreaker: work authorization (<quote>)`, cap the fit score at 40 and keep the job out of the Top 10.
- **Missing keywords:** high-weight JD keywords absent from the CV, at most 8

Score each job independently, as if seeing it for the first time.

## Step 6: Write the new jobs
Append one row per deep-scored job to today's `All jobs` tab, with the columns in `references/sheet-and-notification.md`. Write them as soon as they are scored, in batches of about 10, so a run that is cut short keeps its work.

## Step 7: Rebuild the Top 10
1. Rank every job in today's `All jobs` (this run's and earlier runs') by fit score (ties: more recent posting first). Take the top `top_n` (default 10).
2. Give each job in it that has no Job Ref yet its **Job Ref**, `DDMMYYYYHHMMxx_`, from this run's start time and its current rank, as `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` describes. Write it in `All jobs` column N. Never change an existing Job Ref.
3. For Top 10 jobs whose Contacts are blank (up to `contacts_n`), find up to 3 people to reach out to, as `references/sheet-and-notification.md` describes under Contacts. This is reading only: never connect, message, follow or view-request anyone.
4. Rewrite the `Top 10` tab, keeping the user's Status and the pipeline's Score after, as the reference describes.
5. Append a row to the master **Runs** tab, with Type `Scan`: date, time, `Success`, new jobs written, and notes (cards read, new cards, deep-scored, reposts skipped, JD unavailable).

If the run stops early, write any rows already scored, rebuild the Top 10 from them, then append a `Stopped: <reason>` row to Runs.

## Step 8: Notify and report
Notify once, using the format in `references/sheet-and-notification.md`: the new jobs this run, the top 3 (title, company, score), and the day's sheet link. Close only the tabs this run opened. End with the final message: the Top 10 table with links, the run totals and the sheet link.
