---
name: "linkedin-search"
description: "Searches LinkedIn read-only in the user's own Chrome and lists new jobs. Use for \"scan LinkedIn for new jobs\", \"run my LinkedIn searches\" or \"find new jobs\". Off until the user turns it on."
---

# LinkedIn Search

Run all the user's LinkedIn searches together and list every new job, with an estimate from its card. It doesn't read postings, score jobs or apply: `save-postings` and `score-jobs` go on from the list.

It needs the user's own Chrome, signed in to LinkedIn, with a tool that can open a tab, run a script in it and read the page. Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, and `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for the pace and for anything done through the page.

## Before the first search: is it on?
Read `linkedin_search` in Settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`). When it is `off`, end, and say how to turn it on. When the row is missing but there are `search` rows, it is on: go ahead without asking. When it was never set, there are no `search` rows and the user asks for a LinkedIn search, tell them once: "LinkedIn's user agreement doesn't allow automated access. This reads slowly, one page at a time, and never clicks or applies, but LinkedIn could restrict your account. Turn it on?" Save their answer. Without LinkedIn, `job-board-search` finds jobs on companies' own boards, and `build-searches` gives links to open by hand.

## Hard rules
- **Read-only.** Never click Apply or Easy Apply, never message anyone, never save, follow, connect, react or dismiss anything, never change a search's filters.
- **Stop at any checkpoint:** a sign-in page, captcha, "verify you're human", security check or unusual-activity warning. Stop all LinkedIn work at once, don't try to get past it, and tell the user.
- **Wait 2 seconds after every LinkedIn operation**, one at a time, page loads, clicks and scrolls included. The collector does it for its own requests. Never open extra tabs for speed.
- **Stay inside the request budget** the collector keeps. A rate limit (429) stops all LinkedIn work for 8 hours, with no retry.
- **Use new tabs only:** one for the collector, a second only for page searches. Never touch a tab the user had open.

## Step 1: Can this run go ahead?
In a sheet, read `Runs`. If today has a `Scan` row that starts with `Stopped` for a sign-in, captcha or verification, end: the user has to clear it in Chrome first. If the last one stopped for a rate limit less than 8 hours ago, end too. Skip the first check when the user starts the search by hand.

In a session that drives Chrome from outside, use `browser_device_id` from Settings. If it isn't set and exactly one browser is connected, use that one; with several, ask which.

## Step 2: Load
1. Note the date and time in the user's time zone: it is this run's start, for Found Date.
2. Settings: the `search` rows, `locations`, `work_mode`, `relocation`, `max_jobs_per_search`, `max_linkedin_requests`, `min_cards_per_day`. With no `search` rows, use the links the user gives or build them from the CV as `build-searches` does. If `locations` is blank in an unattended run, use the CV's location and note `locations not set`.
3. The CV once (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`), for the target profile: current and recent titles, level, core domains and technologies. If it can't be read, use the titles in the searches and say so.
4. The jobs already known: every Job ID in `All jobs` and in this year's archive sheet, and the repost keys of rows found in the last 30 days (`${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`).

## Step 3: Run all the searches
Use the collector exactly as `${CLAUDE_PLUGIN_ROOT}/references/collector.md` describes, with the quick score of `${CLAUDE_PLUGIN_ROOT}/references/quick-score.md`:
1. Open one new tab, check for a checkpoint and load `collector.js` (steps 1 and 2). If `job-board-search` just ran, its tab and profile serve here too.
2. Start it once with **every** keyword `search` row, in Settings order (step 3), and `laterRun` when today already has a `Scan` row.
3. Wait for it. If it reports `stopped`, go to Step 5.
4. On the day's first run, reach the daily floor (step 4b).
5. Read the first 2 result pages of each page search (Premium and AI searches the collector can't fetch) in a second tab, score their new cards by hand, and close it.
6. **Other openings at the top companies:** run the company lookup (step 9) for the companies in the first 10 rows of `Top jobs`, except staffing agencies and companies already looked up today. Do it after Step 4 has saved the searches' jobs, and skip it when the budget is used up.

## Step 4: List the new jobs
Save before anything else, so nothing is lost if the run is cut short.
1. **Check the titles:** read `JSA.show(JSA.unmatched())` and add a pattern with `JSA.match([...])` for every title that could fit the CV or a search. When in doubt, it fits. Only a title that is clearly another field stays out.
2. **In a sheet:** append every new card to `All jobs` as a Quick row (collector step 4c), about 200 at a time, following `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`. Read back the last row, then run `JSA.commit()`: never before the rows are saved, and never in a test. The jobs of the company lookup are saved the same way.
   **Without a sheet:** show the best 25 by quick score as a table (Job ID, Title, Company, Location, Posted Date, Job link, Estimate) and say how many more there are. Don't commit.
3. Append a `Runs` row with Type `Scan`: date, time, `Success`, jobs added, and notes (searches run, cards read, titles that match, reposts skipped, `companies looked up: <names>`).

## Step 5: Finish
If the run stops early, still save the cards already read, run `JSA.commit()`, and write the `Runs` row as `Stopped: <reason>`. Keep the `Search` row of the `Progress` tab right (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`). Return one line: new jobs, how many titles match, what was skipped, and what the user must do, if anything. Leave the collector's tab open when `save-postings` runs next, otherwise close the tabs this run opened.
