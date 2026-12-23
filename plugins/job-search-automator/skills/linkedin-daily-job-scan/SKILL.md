---
name: "linkedin-daily-job-scan"
description: "This skill should be used when the user wants their LinkedIn job searches swept, scored against their CV and ranked into a daily shortlist, for example \"run the linkedin-daily-job-scan skill\", \"scan LinkedIn for new jobs\", \"run my daily job scan\" or \"find today's best jobs for me\". It reads LinkedIn in the user's own Chrome (read-only), runs all the searches together, asks only for jobs posted since the last run, and saves every new job to the master sheet's All jobs tab, then saves the full posting of every job whose title matches, so the score-jobs skill can read and score them all overnight. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# LinkedIn Daily Job Scan

Run all the user's LinkedIn searches together and list every new job in the master sheet in their Drive (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`), with an estimate from its card. This skill searches, lists, and saves the full postings of every job whose title matches. Scoring and ranking them is a separate job, the `score-jobs` skill, which works from the sheet and the saved postings, normally overnight. This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run, and when something blocks the run, stop and notify. Usually the `daily-autopilot` skill starts it.

## Hard rules
- **Read-only on LinkedIn.** Never click Apply or Easy Apply, never message anyone, never save, follow, connect, react or dismiss anything, never change search filters. Only open pages, scroll, page through results and read.
- **Never submit an application** anywhere.
- **Stop at any checkpoint.** If LinkedIn shows a sign-in page, captcha, "verify you're human", security check or unusual-activity warning, stop the whole run at once. Do not try to solve, bypass or retry it. Notify the user and end.
- **Keep a human pace.** The collector (`references/fast-collector.md`) moves all the searches forward together, but makes one LinkedIn request at a time (`parallel_searches`, default 1, never more than 3) and waits 2 seconds after each. When reading pages in the tab, wait about 3–6 seconds between loads and load one page at a time. Never open extra tabs for speed.
- **Stay inside the request budget** the collector keeps (`references/fast-collector.md`, Pace). A rate limit (429) stops all LinkedIn work for this run, with no retry.
- **Use new tabs only.** Use one LinkedIn tab for the collector, plus a second only for page searches. Never read, reuse, navigate or close a tab the user already had open.
- **Never invent scores or facts.** Score only from what was actually read and the CV.

## Step 0: Can this run go ahead?
The scan runs every time it's triggered, and every run adds to the same master sheet (see `references/scheduled-runs.md`). Open the master sheet's **Runs** tab (Step 1 says how to find it). If today has a `Scan` row that starts with `Stopped` for a LinkedIn sign-in, captcha or verification, end at once without notifying: the user has to clear it in Chrome. A `Stopped` row for a rate limit is different: it clears by itself. If the last scan stopped that way less than 8 hours ago, don't search; otherwise go on. Skip this check when the user starts the scan by hand.

## Step 1: Load settings
Read the user settings as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes: the `Settings` tab of the `Job Search Master` sheet. In a Chrome shortcut, the prompt gives the master sheet's URL. Use the `search` rows, `locations`, `work_mode`, `relocation`, `max_jobs_per_search`, `max_linkedin_requests`, `min_cards_per_day` and `parallel_searches`.

If `locations` is blank (a setup from before v0.13.0): in an interactive session, ask the user once for their location preference (places, remote/hybrid/on-site, relocation), save it to `Settings` and go on. In an unattended run, use the CV's location for this run and add `locations not set` to the Runs row notes.

In a Claude Code session that drives Chrome through Claude in Chrome tools, also use `browser_device_id`: if it isn't set, call `list_connected_browsers`. If exactly one browser is connected, use it; if several are, ask the user to pick (list every browser by name and device ID). Save it and call `select_browser`. A Chrome shortcut already runs in the user's browser and needs no browser ID.

## Step 2: Read the CV once
Get the master CV as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes (in a shortcut, open `cv_drive_link` in a tab). Read it in full once. From it, note the user's **target profile**: current and recent titles, seniority, core domains and technologies, The locations come from the settings, not the CV (unless `locations` is blank). The quick score in Step 4 uses it. Also read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`), for dealbreakers. If the CV can't be read, notify and stop. The autopilot passes the CV on to the next steps, so it is read once.

## Step 3: Read the master sheet
1. Note the date and time now, in the user's time zone: it's this run's start time, for the Found column and new Job Refs.
2. Open the master sheet's `All jobs` tab (columns in `references/sheet-and-notification.md`). If there is a `Jobs` tab (v0.15 or v0.16), move it to the `All jobs` layout first as `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.17.md` describes. If there is neither but there are older day sheets (`<YYYY-MM-DD> Jobs` in day folders), move them in as `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.15.md` describes, then run migration-v0.17. If AI1 is `CV fit`, the sheet has the current layout: go on. If not, bring it up to date once, in this order:
   - no `Applied Date` header in AA, or `Top jobs`, `Applied` or `Expired` still hold stored rows instead of a formula in A2: `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.18.md`
   - `Top jobs` E1 is not `Job link`: `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.19.md`; and if the formula in AI1 doesn't contain `visa (\d+)`, that file's Sponsorship points part
   - then: `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.24.md`

   Whatever the layout, if the formula in `Top jobs` A2 contains `SEQUENCE(`, it is from before v0.28.0 and also lists every `Resume ready` job: write the current one from `references/sheet-views.md` into A2. Resumes of jobs that leave the view stay linked in `All jobs`.

   Create any view tab still missing, with the formula in `references/sheet-views.md`.
3. From `All jobs`, build two sets of already-seen jobs: every Job ID (plus the Job IDs in this year's archive sheet, see Archive in `references/sheet-and-notification.md`), and the **repost keys** of rows found in the last 30 days.
4. Act on what the user changed in `All jobs` since the last run: fill the Applied Date and follow-up of newly applied jobs, and the Expired on date of `Not interested` jobs, as `references/sheet-and-notification.md` describes under All jobs. Re-read a row just before writing it: the user may be editing the sheet during the run.
5. **Archive:** if this is the week's first scan run (no `Archive` Runs row since Monday), move old rows to the archive sheet as the reference describes under Archive.

## Step 4a: Companies of interest first
Before any LinkedIn search, look for new openings at the companies in the user's `Companies of Interest` file, as `${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md` describes: company job boards by script, then web searches, new jobs and their full postings saved to the sheets. Load the collector and build its profile as `references/fast-collector.md` steps 1 and 2 describe; the same tab and profile serve Step 4. Append a `Runs` row with Type `Companies`: companies searched, new jobs, and boards found. When the autopilot started this skill, it now does the inbox and the network, then comes back for Step 4. With no such file or no rows, and no need for sponsorship, skip this step.

## Step 4: Run all the searches
Use the fast collector exactly as `references/fast-collector.md` describes. In short:
1. Open one new tab at LinkedIn Jobs, check for a checkpoint and load `references/collector.js` in it.
2. Turn the target profile from Step 2 into the collector's profile (title patterns, levels, domain words, locations, dealbreakers), using the rubric in `references/two-pass-scoring.md`.
3. Start it once with **every** keyword `search` row, in Settings order, `max_jobs_per_search` (default 1000), `max_linkedin_requests` (default 250), `parallel_searches` (default 1), the already-seen Job IDs and repost keys from Step 3, and `laterRun` set if today already has a `Scan` row in Runs. It drops seen jobs and reposts, keeps the first search each job appeared in as its source, and quick-scores every new card. A search swept before asks LinkedIn only for jobs posted since then, plus some overlap; a new or edited search gets its whole time filter.
4. Wait for it, about 40 seconds per check. If it reports `stopped`, stop the run (hard rules).
5. **Daily floor:** on the day's first run, if fewer than `min_cards_per_day` (default 1000) cards were read across all searches, read further back as `references/fast-collector.md` describes (step 4b).
6. Read the first 2 result pages of each page search (Premium or AI search URLs the collector can't fetch) in a second LinkedIn tab, quick-score their new cards yourself, and close that tab.

Record the totals: cards read and new cards per search, and reposts skipped.

## Step 5: List the new jobs in the sheet
Do this before anything else, so nothing the searches found is lost if the run is cut short.
1. **Check the titles.** Read `JSA.show(JSA.unmatched())`: the distinct new titles that matched none of the profile's patterns. For every title that could fit the CV or a `search` row, add a pattern with `JSA.match([...])`. When in doubt, it fits: a job is left out only when its title is clearly another field. The rest are listed too, with `Title not a match` in Gaps, and aren't read.
2. Append every new card, from the collector and the page searches, to the master `All jobs` tab as a Quick row (`JSA.rows`, see `references/fast-collector.md`), in batches of about 200. Status `Unscored`, the quick score in Estimate (AJ), Total score (C) left empty, Score type `Quick`, Source search from the card's own `search` field.
3. Read back the last row to check it landed, then run `JSA.commit()`. It remembers when each search was swept, so the next run asks only for newer jobs. Never run it before the rows are saved.
4. Append a row to the master **Runs** tab, with Type `Scan`: date, time, `Success`, new jobs written, and notes (searches run, cards read, titles that match, reposts skipped, rows archived, new applications seen).

If the run stops early, still save the cards already read, run `JSA.commit()` (it remembers the searches whose best results were read), and append a `Stopped: <reason>` row to Runs.

The new jobs now show in `All jobs` with Status `Unscored`.

## Step 6: Save the full postings
Every job whose title matches is read in full, so save the postings now, while Chrome is open. Nothing is scored here. Follow `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`:
1. **Other openings at the top companies**, so very similar jobs can share one resume (`${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`): run the company lookup (`references/fast-collector.md`, step 9) for the companies in the first 10 rows of `Top jobs`, except staffing agencies and companies already looked up today, and save its new cards as Quick rows. Skip it if the request budget is used up.
2. **Company records:** keep the `Companies of Interest` file filled, as `${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md` describes. It decides which jobs are read first and where their postings are looked for.
3. **Queue:** list every job that has no saved copy, in the reading order.
4. **Job boards** for all of them (`JSA.fetchBoards`), then save the copies.
5. **Web search** for the jobs at companies of interest that are still missing.
6. **LinkedIn** (`JSA.fetchJDs`) for everything still missing. Go down the list until the request budget ends, then save the copies. That is normal: the late read and the night run's web search do the rest. A posting whose `state` is `closed` is marked as `references/sheet-and-notification.md` describes under Closed postings.
7. Append a `Runs` row with Type `Postings`: date, time, `Success` or `Stopped: <reason>`, postings saved, and notes (`boards <n>, LinkedIn <n>, web <n>, still to find <n>`, `companies looked up: <names>`).

**A postings run without a search** (the autopilot's late read) starts here: load the collector as `references/fast-collector.md` step 1 describes and do items 3, 4, 6 and 7. Don't start less than 6 hours after the last search: the budget would still be used up.

## Step 7: Finish
- **Started by the autopilot:** return one line (new jobs, titles that match, postings saved and still to find, minutes taken).
- **Started on its own:** ask nothing, and run the `score-jobs` skill now (in a shortcut, read `skills/score-jobs/SKILL.md`), unless the user asked just for the search or a night run is scheduled.

If the run stopped at a LinkedIn checkpoint, skip Step 6 and don't start the scoring: notify the user, using the format in `references/sheet-and-notification.md`, close the tabs this run opened, and end.
