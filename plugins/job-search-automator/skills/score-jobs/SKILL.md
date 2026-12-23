---
name: "score-jobs"
description: "This skill should be used when the user wants the jobs already collected in their master sheet read in full, scored against their CV and ranked, for example \"score my new jobs\", \"score the jobs in my sheet\", \"rank the jobs from today's scan\", \"finish scoring\" or \"refresh my Top jobs\". It also runs after the search step of every daily-autopilot run. It takes the best unscored jobs from the sheet, reads their descriptions on LinkedIn (read-only), scores several at once with the resume-jd-alignment-review rubric, checks which listed postings have closed, looks for other openings at the top companies and gives Job Refs to the jobs in Top jobs. It doesn't run the LinkedIn searches (linkedin-daily-job-scan does), and it never applies to jobs."
---

# Score Jobs

Turn the list the search saved into a ranked shortlist. The `linkedin-daily-job-scan` skill only collects jobs; this skill reads and scores them. It works from the master sheet, so it can run on its own, and a run that was cut short is finished by the next one without searching again.

Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md` (never wait for answers in an unattended run) and, when a tool isn't there, `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`. Files named `scan/…` below are in `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/`.

## Hard rules
- **Read-only on LinkedIn**, under every hard rule of the `linkedin-daily-job-scan` skill: no applying, messaging, saving, following or connecting; the collector's pace; and stop the whole run at any sign-in, captcha or verification page.
- **Only this run touches LinkedIn, Chrome and the sheet.** Scoring helpers get text and return scores. They never open a browser or write anything.
- **Never invent scores or facts.** Score only from the job description that was read and the CV.

## Step 1: Load
1. If today's `Runs` tab has a row that starts with `Stopped` for a LinkedIn sign-in, captcha or verification, end at once, unless the user started this by hand. After a rate limit less than 8 hours ago, end too: the jobs stay `Unscored` for the next run.
2. Note the time now, in the user's time zone: it is this run's start time, for new Job Refs. After a search in the same run, use the search's start time.
3. Read the settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`): `deep_score_n`, `parallel_scoring`, `top_n`, `locations`, `work_mode`, `relocation`, `work_authorization`, `visa_points`. Read the CV once (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`), unless this run already has it, and `profile.md` if it has real values.
4. If `All jobs` AI1 isn't `CV fit`, the sheet has an older layout: bring it up to date first, as the scan skill's Step 3 describes for `All jobs`.

## Step 2: Choose the jobs
List the unscored jobs as `scan/sheet-views.md` describes under The unscored list: `All jobs` rows with Status `Unscored`, highest Estimate first. Put any job the user already applied to that was never scored (an applied Status with Score type `Quick`) at the front, so it gets a Total score too. Take the first `deep_score_n` (default 75), leaving out any whose title clearly isn't a fit and using the next ones instead. Fewer is fine: never read a poor match only to reach the number.

If the list is empty, go to Step 5.

## Step 3: Fetch the descriptions
Use the collector tab from the search if it is still open. Otherwise open one new tab and load `scan/collector.js` as `scan/fast-collector.md` describes (step 1 only: no search needed). Run `JSA.fetchJDs([ids])`, then `JSA.wait(40)` until it's done.

A description that is missing after the collector's own retry: write `JD unavailable <YYYY-MM-DD>` in the job's Gaps (M). That takes it off the list. `not fetched` is different: the run stopped before that job, so leave its row alone.

If the collector stops with `request budget used up`, score what was fetched, skip the remaining LinkedIn steps, and finish the rest of this skill.

## Step 4: Score several jobs at once
Score every job as `references/scoring.md` describes.

- **With helper agents** (a Claude Code session with the Agent tool): put the descriptions and the CV in files, split the jobs into batches of about 12, and run up to `parallel_scoring` (default 3) helpers at a time. `references/scoring.md` says how.
- **Without them** (a Claude in Chrome shortcut): read 8 descriptions at a time and score them yourself, as `scan/fast-collector.md` step 7 describes.

**Write each batch as soon as it is scored**, in place in the job's `All jobs` row (found by Job ID): CV fit (AI, the total of the rubric only, as a number), Apply type, Strengths, Gaps, Missing keywords, Score type `Deep`, Rank bonus, and Status `New`, or `Dealbreaker` for a job with a `Dealbreaker:` gap. Re-read the Status first, and change it only if it still says `Unscored`: the user may have set it. Never write column C: its formula works out the Total score. Follow **Writing safely** in `scan/sheet-and-notification.md`.

If a helper fails or returns fewer jobs than it was given, score the missing ones in one more batch. If the usage limit stops the run, what is written stays, and the rest is still `Unscored` for the next run.

## Step 5: Check postings, then finish Top jobs
1. **Expiry check:** run `JSA.checkOpen` for the jobs and with the limits in `scan/sheet-and-notification.md` under Expiry check, and write the results to `All jobs`. A closed job drops out of `Top jobs` by itself. Do this even when Step 2 found nothing.
2. **Read the `Top jobs` view.** Its formula ranks every scored open job by Total score (see `scan/two-pass-scoring.md`) and shows the best `top_n` (default 25), plus every other `Resume ready` job. Jobs from earlier days compete with today's on the same terms. Never write to the view.
3. **Other openings at the same companies.** For the companies in the first 10 rows of `Top jobs`, look for other openings, so very similar jobs can share one resume (`${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`). Skip staffing agencies, and companies already looked up today (named in today's `Score` Runs notes). This needs the collector tab from today's search: if it is gone, skip the lookup and note `company lookup skipped`.
   - Run the company lookup (`scan/fast-collector.md`, step 9) and save the new cards as Quick rows.
   - From those cards and the company's `Unscored` rows found in the last 30 days, choose at most 3 per company and 20 in all whose title is a similar role with a good Estimate. Check first that the older ones are still open. Score them as in Steps 3 and 4. Never raise a score because the company is already in the list.
   - Read `Top jobs` again.
4. **Job Refs:** give each job in `Top jobs` without one its Job Ref, `DDMMYYYYHHMMxx_`, from the start time and its current rank, as `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` describes. Write it in `All jobs` column A (find the row by its link). Never change an existing Job Ref.
5. Append a `Runs` row with Type `Score`: date, time, `Success`, jobs scored, and notes (unscored jobs left, dealbreakers, JD unavailable, postings checked and found closed, `companies looked up: <names>`). If the run stopped early, the Result is `Stopped: <reason>`.

## Step 6: Report
When the autopilot started this run, return one line: jobs scored, postings closed, the top 3 (title, company, score). Otherwise notify once and end with the final message, both as `scan/sheet-and-notification.md` describes. Close only the tabs this run opened, and the search's tab.
