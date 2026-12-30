---
name: "score-jobs"
description: "This skill should be used when the user wants the jobs already collected in their master sheet read in full, scored against their CV and ranked, for example \"score my new jobs\", \"score the jobs in my sheet\", \"rank the jobs from today's scan\", \"finish scoring\" or \"refresh my Top jobs\". It is the main part of the analysis runs: overnight it works through every unscored job whose title matches, until none is left or morning comes, and small daytime batches do what the night missed. It reads each job from its saved posting, scores batches at the same time on a lighter model with the resume-jd-alignment-review rubric, and gives Job Refs to the jobs in Top jobs. It doesn't run the LinkedIn searches (linkedin-daily-job-scan does), and it never applies to jobs."
---

# Score Jobs

Read and score **every** job whose title matches (Sam, 2026-12-23: "You have to read all the jobs, its a non negotiable"), and turn the list the search saved into a ranked shortlist. The `linkedin-daily-job-scan` skill collects the jobs and their postings; this skill scores them. It works from the master sheet, so it can run on its own, and a run that was cut short is finished by the next one without searching again.

Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md` (never wait for answers in an unattended run) and, when a tool isn't there, `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`. Files named `scan/…` below are in `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/`.

## Hard rules
- **Read-only on LinkedIn**, under every hard rule of the `linkedin-daily-job-scan` skill: no applying, messaging, saving, following or connecting; 2 seconds after every operation, one at a time; and stop the whole run at any sign-in, captcha or verification page.
- **Only this run touches LinkedIn, Chrome and the sheet.** Scoring helpers get text and return scores. They never open a browser or write anything.
- **Never invent scores or facts.** Score only from the job description that was read and the CV.

## Step 1: Load
1. **LinkedIn or not:** if Chrome can't be reached, today's `Runs` tab has a row that starts with `Stopped` for a LinkedIn sign-in, captcha or verification, or a rate limit (429) was less than 8 hours ago, use no LinkedIn. Jobs with a saved posting are scored all the same.
2. Note the time now, in the user's time zone: it is this run's start time, for new Job Refs. After a search in the same run, use the search's start time.
3. Read the settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`): `search` rows, `scoring_model`, `parallel_scoring`, `night_start`, `night_end`, `day_batch`, `top_n`, `pipeline_n`, `locations`, `work_mode`, `relocation`, `work_authorization`, `experience_tolerance`, `visa_points`. Read the CV once (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`), unless this run already has it, and `profile.md` if it has real values.
4. If `All jobs` E1 isn't `Status`, the sheet has an older layout: bring it up to date first, as the scan skill's Step 3 describes for `All jobs`.

## Step 2: One run at a time
Two runs must never score the same jobs. If the newest `Score` row in `Runs` says `Running` and its Notes show an update less than 45 minutes ago, end at once. Otherwise append a `Score` row with Result `Running` and `updated <HH:MM>` in Notes. An older `Running` row belongs to a run that was cut off: set it to `Stopped: cut off` and go on from the sheet.

## Step 3: List the jobs
List **every** job that is waiting, in the reading order of `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`. `scan/sheet-views.md` (The unscored list) says how to read them from the sheet with a script. Put any job the user already applied to that was never scored (an applied Status with Score type `Quick`) at the front, so it gets a Total score too.

Rows from before v0.28.0 have no title check: for a job whose title is clearly another field, write `Title not a match` in Gaps instead of reading it. When in doubt, read it. Never skip a job for its company, its place, missing sponsorship or a low Estimate.

At night there is no number to stop at. Go on until the list is empty, the time reaches `night_end` (default 08:00) in the user's time zone, or the usage limit stops the run. **During the day** (a scheduled run outside `night_start` to `night_end`), take only the first `day_batch` (default 25) of the list, in the same order, one helper at a time, because the user needs their Claude usage then. What is left stays in line for the next run. When the user asks for a number by hand ("score 20 jobs"), do that many.

If the list is empty, go to Step 6.

## Step 4: Get the descriptions
Use the saved copy of every job that has one, and start scoring those (Step 5) right away. For the others follow `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`:
- **Jobs at companies of interest** without a copy that the evening's web search didn't try: search now, before the rest of the list.
- **All others** without a copy: LinkedIn if this run can use it, with the collector (`scan/fast-collector.md` step 1, then steps 6 and 7). The web search comes last: only when the other jobs are scored, and LinkedIn has had its turn since the evening (a later `Postings` row in `Runs`) or it is 5:00 or later the next morning.

Save the new copies to the `Job Postings` sheet before scoring. A posting whose State is `closed` isn't scored: mark it as `scan/sheet-and-notification.md` describes under Closed postings. `not fetched` or `request budget used up` means nothing was tried: leave the row alone.

## Step 5: Score several jobs at once
Score every job as `references/scoring.md` describes, about 25 in a batch.

- **With helper agents** (a Claude Code session with the Agent tool): put the descriptions and the CV in files, and run up to `parallel_scoring` (default 3) helpers at a time on the `scoring_model` (default `sonnet`). `references/scoring.md` says how.
- **Without them** (a Claude in Chrome shortcut): read 8 descriptions at a time and score them yourself, as `scan/fast-collector.md` step 7 describes.

**Write each batch as soon as it is scored**, in place in the job's `All jobs` row (found by Job ID): CV fit (AK, the total of the rubric only, as a number), Apply type (F, `Resume Only` when the posting's `apply` line says `Easy Apply`; otherwise leave it as it is), Strengths, Gaps, Missing keywords, Score type `Deep`, Rank bonus, and Status `Pending`, or `Deal-breaker` for a job with a `Dealbreaker:` gap. Re-read the Status first, and change it only if it still says `Pre-score`: the user may have set it. Never write column D: its formula works out the Total score. Follow **Writing safely** in `scan/sheet-and-notification.md`. Then update the `updated <HH:MM>` and the count in this run's `Score` row, and the `Scoring` row of the `Progress` tab (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`).

If a helper fails or returns fewer jobs than it was given, score the missing ones in one more batch. If the usage limit stops the run, what is written stays, and the next hourly run carries on after the limit resets.

## Step 6: Finish Top jobs
1. **Read the `Top jobs` view.** Its formula ranks every scored open job by Total score (see `scan/two-pass-scoring.md`) and shows the best `top_n` (default 25), plus every `Resume-Ready` job further down until the user applies to it. Jobs from earlier days compete with today's on the same terms. Never write to the view.
2. **Apply type:** for the jobs in `Top jobs` without a Job Ref whose Apply type is blank, look up the application form and fill it, as `${CLAUDE_PLUGIN_ROOT}/references/apply-forms.md` describes. It changes no score. Skip it when the lookup fails.
3. **Company site first:** only when `apply_first` is `company site`. For each of the first `pipeline_n` jobs whose Job link is on LinkedIn or another job site and whose Notes are blank, look for the same opening (company, title and place) on the employer's own careers site: first a link already in `Job Postings`, then the company's board, then one web search. If it is there, write `Apply here: <link>` in Notes. Leave the Job link as it is, because runs find the row by it. No LinkedIn requests, and never for a staffing agency.
4. **Job Refs:** give each job in `Top jobs` without one its Job Ref, `DDMMYYYYHHMMxx_`, from the start time and its current rank, as `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` describes. Write it in `All jobs` column A (find the row by its link). Never change an existing Job Ref.
5. **Sort `All jobs`** by Total score, highest first, as `scan/sheet-views.md` (Sorting All jobs) describes: after the last write, when no helper or other run is still writing. Row numbers read earlier are wrong from then on.
6. Finish this run's `Score` row: Result `Success`, or `Stopped: <reason>`; jobs scored; and notes (jobs still waiting, with and without a saved posting, dealbreakers, JD unavailable, postings found closed). Delete nothing. A run that had nothing to do sets `Success` with `nothing waiting`.

## Step 7: Report
When the autopilot started this run, return one line: jobs scored, jobs still waiting, postings closed, the top 3 (title, company, score). Otherwise notify once and end with the final message, both as `scan/sheet-and-notification.md` describes. Close only the tabs this run opened, and the search's tab.
