---
name: "linkedin-daily-job-scan"
description: "This skill should be used when the user wants their LinkedIn job searches swept, scored against their CV and ranked into a daily shortlist, for example \"run the linkedin-daily-job-scan skill\", \"scan LinkedIn for new jobs\", \"run my daily job scan\" or \"find today's best jobs for me\". It reads LinkedIn in the user's own Chrome (read-only), sweeps up to about 1,000 results per search, deep-scores the most promising with the resume-jd-alignment-review rubric, adds them to the day's one Jobs sheet in Drive, keeps its top list (with Job Refs) up to date across runs and notifies the user. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# LinkedIn Daily Job Scan

Sweep the user's LinkedIn searches, score the new jobs against their CV in two passes, and keep the day's ranked list up to date in one sheet in a dated folder in their Drive (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run, and when something blocks the run, stop and notify. Usually the `daily-autopilot` skill starts this skill and then the resumes.

## Hard rules
- **Read-only on LinkedIn.** Never click Apply or Easy Apply, never message anyone, never save, follow, connect, react or dismiss anything, never change search filters. Only open pages, scroll, page through results and read.
- **Never submit an application** anywhere.
- **Stop at any checkpoint.** If LinkedIn shows a sign-in page, captcha, "verify you're human", security check or unusual-activity warning, stop the whole run at once. Do not try to solve, bypass or retry it. Notify the user and end.
- **Keep a human pace.** The collector (`references/fast-collector.md`) sweeps at most `parallel_searches` searches at once (default 2, never more than 3), with 2 to 3.5 seconds between requests in each. When reading pages in the tab, wait about 3–6 seconds between loads and load one page at a time. Never open extra tabs for speed.
- **Use new tabs only.** Use one LinkedIn tab for the collector, plus a second only for page searches. Never read, reuse, navigate or close a tab the user already had open.
- **Never invent scores or facts.** Score only from what was actually read and the CV.

## Step 0: Can this run go ahead?
The scan runs every time it's triggered, and every run of a day adds to the same day sheet (see `references/scheduled-runs.md`). Open the master sheet's **Runs** tab (Step 1 says how to find it). If today has a `Scan` row that starts with `Stopped` for a LinkedIn sign-in, captcha or verification, end at once without notifying: the user has to clear it in Chrome. Skip this check when the user starts the scan by hand.

## Step 1: Load settings
Read the user settings as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes: the `Settings` tab of the `Job Search Master` sheet. In a Chrome shortcut, the prompt gives the master sheet's URL. Use the `search` rows, `locations`, `work_mode`, `relocation`, `work_authorization`, `max_jobs_per_search`, `min_cards_per_day`, `parallel_searches`, `deep_score_n`, `top_n` and `contacts_n`.

If `locations` is blank (a setup from before v0.13.0): in an interactive session, ask the user once for their location preference (places, remote/hybrid/on-site, relocation), save it to `Settings` and go on. In an unattended run, use the CV's location for this run and add `locations not set` to the Runs row notes.

In a Claude Code session that drives Chrome through Claude in Chrome tools, also use `browser_device_id`: if it isn't set, call `list_connected_browsers`. If exactly one browser is connected, use it; if several are, ask the user to pick (list every browser by name and device ID). Save it and call `select_browser`. A Chrome shortcut already runs in the user's browser and needs no browser ID.

## Step 2: Read the CV once
Get the master CV as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes (in a shortcut, open `cv_drive_link` in a tab). Read it in full once. From it, note the user's **target profile**: current and recent titles, seniority, core domains and technologies, The locations come from the settings, not the CV (unless `locations` is blank). The quick score in Step 4 uses it. Also read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`), for dealbreakers. If the CV can't be read, notify and stop.

## Step 3: Find today's sheet and what's already seen
1. Note the date and time now, in the user's time zone: it's this run's start time, for the Found column and new Job Refs.
2. Find today's folder `Job Search Automator/<YYYY-MM-DD>/` and its `<YYYY-MM-DD> Jobs` sheet. Create them, with the `All jobs` and `Top jobs` tabs and headers from `references/sheet-and-notification.md`, only if they don't exist. Never make a second sheet for the day.
3. Read Job ID, Title and Company from the `All jobs` tab of today's sheet and of each day folder's sheet from the last 7 days. Build two sets of already-seen jobs: Job IDs, and **repost keys**.
4. Update the master `Applied` tab (create it with its header if missing) from the last 7 days' `Top jobs` tabs, as `references/sheet-and-notification.md` describes.

## Step 4: Pass 1, the sweep
Use the fast collector exactly as `references/fast-collector.md` describes. In short:
1. Open one new tab at LinkedIn Jobs, check for a checkpoint and load `references/collector.js` in it.
2. Turn the target profile from Step 2 into the collector's profile (title patterns, level, domain words, locations, dealbreakers), using the rubric in `references/two-pass-scoring.md`.
3. Start it with every keyword `search` row, `max_jobs_per_search` (default 1000), `parallel_searches` (default 2), the already-seen Job IDs and repost keys from Step 3, and `laterRun` set if today's sheet already had rows. It drops seen jobs and reposts, keeps the first search each job appeared in as its source, and quick-scores every new card.
4. Wait for it, about 40 seconds per check. If it reports `stopped`, stop the run (hard rules).
5. **Daily floor:** on the day's first run, if fewer than `min_cards_per_day` (default 1000) cards were read across all searches, widen the searches to the past month as `references/fast-collector.md` describes (step 4b).
6. Read the first 2 result pages of each page search (Premium or AI search URLs the collector can't fetch) in a second LinkedIn tab, quick-score their new cards yourself, and close that tab.

Record the totals: cards read and new cards per search, and reposts skipped.

## Step 5: Pass 2, the deep score
From the collector's best new cards (`JSA.top(150)`), choose the `deep_score_n` (default 75) to read: the highest quick scores, skipping any whose title is clearly not a fit. Fetch their JDs with the collector and read them 8 at a time. A JD that won't load after one retry is **JD unavailable**.

Apply the `resume-jd-alignment-review` scoring rubric exactly as that skill defines it (overall fit /100 from hard requirements /30, experience depth /30, evidence and metrics /20, language match /20). Do not write the full report. Record only:
- **Fit score** with sub-scores, such as `72 (22/24/12/14)`
- **Strengths:** the top 3 matching CV achievements, a few words each
- **Gaps:** the top 3 critical gaps. If a JD hits a profile dealbreaker, add `Dealbreaker: <which>` first. Check the JD's `flags` lines (the collector pulls every sponsorship, citizenship, US person, ITAR, export-control and clearance line from the full JD, boilerplate included) against the `work_authorization` setting: if the user needs sponsorship and a line says no sponsorship, US citizens only, US person or ITAR, or a security clearance, add `Dealbreaker: work authorization (<quote>)`, cap the fit score at 40 and keep the job out of the top list. Use the `years` lines for the experience check. Then run the location check in `references/two-pass-scoring.md`: a job that needs the user on-site or hybrid somewhere they ruled out gets `Dealbreaker: location (<place>, <mode>)`, a fit score capped at 40, and stays out of `Top jobs`.
- **Rank bonus:** freshness and sponsorship points, as `references/two-pass-scoring.md` describes under Rank score.
- **Missing keywords:** high-weight JD keywords absent from the CV, at most 8

Score each job independently, as if seeing it for the first time.

## Step 6: Write the new jobs
Append one row per deep-scored job to today's `All jobs` tab, with the columns in `references/sheet-and-notification.md`. Write them as soon as they are scored, in batches of about 10, so a run that is cut short keeps its work.

## Step 7: Rebuild Top jobs
1. Rank every job in today's `All jobs` (this run's and earlier runs') with no `Dealbreaker:` gap by rank score (fit score + bonus, see `references/two-pass-scoring.md`). Take the top `top_n` (default 25).
   **Slim day:** if fewer than `top_n` of today's jobs have a fit score of 60 or more, fill the rest of the list from the previous day's sheet: its `All jobs` rows with a fit score of 60 or more, no `Dealbreaker:` gap, not in the master `Applied` tab and not `Skipped:` in that day's `Top jobs`, best rank score first (freshness counted as of today). Mark them in the Found column (see `references/sheet-and-notification.md`). Never take more than are needed to reach `top_n`, and never let one push out a job from today with a fit score of 60 or more.
2. Give each job in it that has no Job Ref yet its **Job Ref**, `DDMMYYYYHHMMxx_`, from this run's start time and its current rank, as `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` describes. Write it in `All jobs` column N (for a carried-over job, in its own day's `All jobs` row). Never change an existing Job Ref.
3. For the first `contacts_n` jobs of `Top jobs` whose Contacts are blank, find up to 3 people to reach out to, as `references/sheet-and-notification.md` describes under Contacts. This is reading only: never connect, message, follow or view-request anyone.
4. Rewrite the `Top jobs` tab, keeping the user's Status and the pipeline's Score after, as the reference describes.
5. Append a row to the master **Runs** tab, with Type `Scan`: date, time, `Success`, new jobs written, and notes (cards read, new cards, deep-scored, reposts skipped, JD unavailable).

If the run stops early, write any rows already scored, rebuild the top list from them, then append a `Stopped: <reason>` row to Runs.

## Step 8: Notify and report
Notify once, using the format in `references/sheet-and-notification.md`: the new jobs this run, the top 3 (title, company, score), and the day's sheet link. Close only the tabs this run opened. End with the final message: the Top jobs table with links, the run totals and the sheet link.
