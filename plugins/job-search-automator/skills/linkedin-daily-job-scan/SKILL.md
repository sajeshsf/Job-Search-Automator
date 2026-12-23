---
name: "linkedin-daily-job-scan"
description: "This skill should be used when the user wants their LinkedIn job searches swept, scored against their CV and ranked into a daily shortlist, for example \"run the linkedin-daily-job-scan skill\", \"scan LinkedIn for new jobs\", \"run my daily job scan\" or \"find today's best jobs for me\". It reads LinkedIn in the user's own Chrome (read-only), sweeps up to about 1,000 results per search, deep-scores the most promising with the resume-jd-alignment-review rubric, adds them to the master sheet's All jobs tab, checks which listed postings have closed, looks for other openings at the top companies, gives Job Refs to the jobs in the Top jobs view (a live view of All jobs, so jobs not yet applied to carry over from earlier days) and notifies the user. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# LinkedIn Daily Job Scan

Sweep the user's LinkedIn searches, score the new jobs against their CV in two passes, and keep one ranked list up to date in the master sheet in their Drive (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run, and when something blocks the run, stop and notify. Usually the `daily-autopilot` skill starts this skill and then the resumes.

## Hard rules
- **Read-only on LinkedIn.** Never click Apply or Easy Apply, never message anyone, never save, follow, connect, react or dismiss anything, never change search filters. Only open pages, scroll, page through results and read.
- **Never submit an application** anywhere.
- **Stop at any checkpoint.** If LinkedIn shows a sign-in page, captcha, "verify you're human", security check or unusual-activity warning, stop the whole run at once. Do not try to solve, bypass or retry it. Notify the user and end.
- **Keep a human pace.** The collector (`references/fast-collector.md`) sweeps at most `parallel_searches` searches at once (default 2, never more than 3), with 2 to 3.5 seconds between requests in each. When reading pages in the tab, wait about 3–6 seconds between loads and load one page at a time. Never open extra tabs for speed.
- **Use new tabs only.** Use one LinkedIn tab for the collector, plus a second only for page searches. Never read, reuse, navigate or close a tab the user already had open.
- **Never invent scores or facts.** Score only from what was actually read and the CV.

## Step 0: Can this run go ahead?
The scan runs every time it's triggered, and every run adds to the same master sheet (see `references/scheduled-runs.md`). Open the master sheet's **Runs** tab (Step 1 says how to find it). If today has a `Scan` row that starts with `Stopped` for a LinkedIn sign-in, captcha or verification, end at once without notifying: the user has to clear it in Chrome. Skip this check when the user starts the scan by hand.

## Step 1: Load settings
Read the user settings as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes: the `Settings` tab of the `Job Search Master` sheet. In a Chrome shortcut, the prompt gives the master sheet's URL. Use the `search` rows, `locations`, `work_mode`, `relocation`, `work_authorization`, `visa_points`, `max_jobs_per_search`, `min_cards_per_day`, `parallel_searches`, `deep_score_n`, `top_n` and `contacts_n`.

If `locations` is blank (a setup from before v0.13.0): in an interactive session, ask the user once for their location preference (places, remote/hybrid/on-site, relocation), save it to `Settings` and go on. In an unattended run, use the CV's location for this run and add `locations not set` to the Runs row notes.

In a Claude Code session that drives Chrome through Claude in Chrome tools, also use `browser_device_id`: if it isn't set, call `list_connected_browsers`. If exactly one browser is connected, use it; if several are, ask the user to pick (list every browser by name and device ID). Save it and call `select_browser`. A Chrome shortcut already runs in the user's browser and needs no browser ID.

## Step 2: Read the CV once
Get the master CV as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes (in a shortcut, open `cv_drive_link` in a tab). Read it in full once. From it, note the user's **target profile**: current and recent titles, seniority, core domains and technologies, The locations come from the settings, not the CV (unless `locations` is blank). The quick score in Step 4 uses it. Also read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`), for dealbreakers. If the CV can't be read, notify and stop.

## Step 3: Read the master sheet
1. Note the date and time now, in the user's time zone: it's this run's start time, for the Found column and new Job Refs.
2. Open the master sheet's `All jobs` tab (columns in `references/sheet-and-notification.md`). If there is a `Jobs` tab (v0.15 or v0.16), move it to the `All jobs` layout first as `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.17.md` describes. If there is neither but there are older day sheets (`<YYYY-MM-DD> Jobs` in day folders), move them in as `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.15.md` describes, then run migration-v0.17. If `All jobs` has no `Applied Date` header in AA, or `Top jobs`, `Applied` or `Expired` still hold stored rows instead of a formula in A2, run `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.18.md` once. If `Top jobs` E1 is not `Job link`, run `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.19.md` once. If the formula in `All jobs` AI1 doesn't contain `visa (\d+)`, run that file's Sponsorship points part once. Create any view tab still missing, with the formula in `references/sheet-views.md`.
3. From `All jobs`, build two sets of already-seen jobs: every Job ID (plus the Job IDs in this year's archive sheet, see Archive in `references/sheet-and-notification.md`), and the **repost keys** of rows found in the last 30 days. Keep the Job IDs of Quick rows separately: a Quick row can still be chosen for the deep score.
4. Act on what the user changed in `All jobs` since the last run: fill the Applied Date and follow-up of newly applied jobs, and the Expired on date of `Not interested` jobs, as `references/sheet-and-notification.md` describes under All jobs. Re-read a row just before writing it: the user may be editing the sheet during the run.
5. **Archive:** if this is the week's first scan run (no `Archive` Runs row since Monday), move old rows to the archive sheet as the reference describes under Archive.

## Step 4: Pass 1, the sweep
Use the fast collector exactly as `references/fast-collector.md` describes. In short:
1. Open one new tab at LinkedIn Jobs, check for a checkpoint and load `references/collector.js` in it.
2. Turn the target profile from Step 2 into the collector's profile (title patterns, level, domain words, locations, dealbreakers), using the rubric in `references/two-pass-scoring.md`.
3. Start it with every keyword `search` row, `max_jobs_per_search` (default 1000), `parallel_searches` (default 2), the already-seen Job IDs and repost keys from Step 3, and `laterRun` set if today already has a `Scan` row in Runs. It drops seen jobs and reposts, keeps the first search each job appeared in as its source, and quick-scores every new card.
4. Wait for it, about 40 seconds per check. If it reports `stopped`, stop the run (hard rules).
5. **Daily floor:** on the day's first run, if fewer than `min_cards_per_day` (default 1000) cards were read across all searches, widen the searches to the past month as `references/fast-collector.md` describes (step 4b).
6. Read the first 2 result pages of each page search (Premium or AI search URLs the collector can't fetch) in a second LinkedIn tab, quick-score their new cards yourself, and close that tab.

Record the totals: cards read and new cards per search, and reposts skipped.

## Step 5: Pass 2, the deep score
From the collector's best new cards (`JSA.top(150)`), plus Quick rows from the last 7 days that score well but were never read, choose the `deep_score_n` (default 75) to read: the highest quick scores, skipping any whose title is clearly not a fit. Fetch their JDs with the collector and read them 8 at a time. A JD that won't load after one retry is **JD unavailable**.

Apply the `resume-jd-alignment-review` scoring rubric exactly as that skill defines it (overall fit /100 from hard requirements /30, experience depth /30, evidence and metrics /20, language match /20). Do not write the full report. Record only:
- **Fit score** with sub-scores, such as `72 (22/24/12/14)`
- **Strengths:** the top 3 matching CV achievements, a few words each
- **Gaps:** the top 3 critical gaps. If a JD hits a profile dealbreaker, add `Dealbreaker: <which>` first. Check the JD's `flags` lines (the collector pulls every sponsorship, citizenship, US person, ITAR, export-control and clearance line from the full JD, boilerplate included) against the `work_authorization` setting: if the user needs sponsorship and a line says no sponsorship, US citizens only, US person or ITAR, or a security clearance, add `Dealbreaker: work authorization (<quote>)`, cap the fit score at 40 and keep the job out of `Top jobs`. A line that only asks for authorization to work in the country is not a dealbreaker by itself. Use the `years` lines for the experience check. Then run the location check in `references/two-pass-scoring.md`: a job that needs the user on-site or hybrid somewhere they ruled out gets `Dealbreaker: location (<place>, <mode>)`, a fit score capped at 40, and stays out of `Top jobs`.
- **Rank bonus:** freshness and sponsorship points, as `references/two-pass-scoring.md` describes under Rank score. If the user needs H-1B sponsorship, look up the companies of all the jobs read in this run together, once, as `references/sponsor-lookup.md` describes.
- **Missing keywords:** high-weight JD keywords absent from the CV, at most 8

Score each job independently, as if seeing it for the first time.

## Step 6: Write the new jobs
1. **Quick rows:** right after the sweep, append every new card to the master `All jobs` tab as a Quick row (`JSA.rows`, see `references/fast-collector.md`), in batches of about 200, so every job the run saw is kept. Status `New`, Score type `Quick`, Source search from the card's own `search` field.
2. **Deep rows:** as each batch of 8 is scored, fill in its row in place: Fit score, Apply type, Strengths, Gaps, Missing keywords, Score type `Deep`, Rank bonus, and Status `Dealbreaker` for a job with a `Dealbreaker:` gap. A Quick row from an earlier run that is read in full now is updated the same way. Write as you go, so a run that is cut short keeps its work.

## Step 7: Check postings, then read Top jobs
1. **Expiry check:** check whether the listed postings are still open with `JSA.checkOpen`, for the jobs and with the limits in `references/sheet-and-notification.md` under Expiry check, and write the results to `All jobs`. A closed job drops out of the `Top jobs` view by itself.
2. **Read the `Top jobs` view.** Its formula ranks every open Deep row of `All jobs` by rank score (column AI: fit score + bonus, freshness counted as of today, see `references/two-pass-scoring.md`) and shows the top `top_n` (default 25). Jobs from earlier days compete with today's on the same terms, so a good job the user hasn't applied to yet stays in the list. Never write to the view.
3. **Look for other jobs at the same companies.** For the companies in the first `pipeline_n` rows of `Top jobs`, look for other openings, so jobs at one company can share one resume (see `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`). Skip staffing agencies, and companies already looked up today (named in today's `Scan` Runs notes).
   - Run the collector's company lookup (`references/fast-collector.md`, step 9) and save the new cards as Quick rows.
   - From those cards and the company's unread Quick rows in `All jobs` found in the last 30 days, choose at most 3 per company and 20 in all whose title is a similar role with a good quick score. Check first that the older ones are still open. Read and score them exactly as in Step 5, and write them as Deep rows as in Step 6. Never raise a score because the company is already in the list.
   - Read `Top jobs` again: new jobs that rank high enough are now in it.
4. Give each job in it that has no Job Ref yet its **Job Ref**, `DDMMYYYYHHMMxx_`, from this run's start time and its current rank, as `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` describes. Write it in `All jobs` column A (find the row by its link). Never change an existing Job Ref.
5. Append a row to the master **Runs** tab, with Type `Scan`: date, time, `Success`, new jobs written, and notes (cards read, new cards saved as Quick rows, deep-scored, rows archived, reposts skipped, JD unavailable, postings checked and found closed, new applications seen, `companies looked up: <names>`).

If the run stops early, write any rows already scored (the view updates by itself), then append a `Stopped: <reason>` row to Runs.

## Step 8: Notify and report
Notify once, using the format in `references/sheet-and-notification.md`: the new jobs this run, postings found closed, the top 3 (title, company, score) and the link to the master sheet's `Top jobs` tab. Close only the tabs this run opened. End with the final message: the Top jobs table with links, the run totals and the sheet link.
