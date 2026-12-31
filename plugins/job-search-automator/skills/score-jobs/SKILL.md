---
name: "score-jobs"
description: "Scores jobs against a CV, one or many, with strengths, gaps and missing keywords. Use for \"score my new jobs\", \"which of these fit me?\" or \"finish scoring\". Never applies to jobs."
---

# Score Jobs

Read **every** job that is waiting in full and say how well the CV fits it, 0 to 100. In a sheet, a run that was cut short is finished by the next one. For one resume and one job in depth, `resume-jd-alignment-review` writes a full report; this skill is for lists.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, `${CLAUDE_PLUGIN_ROOT}/references/fit-rubric.md` for the points and `${CLAUDE_PLUGIN_ROOT}/references/dealbreakers.md` for what rules a job out.

## Hard rules
- Score only from the full posting that was read and the CV. Never from a title, a search card or a summary, and never by a script.
- This skill loads no LinkedIn page. A job without a saved posting waits for `save-postings`.
- Helpers get text and return scores. They never open a browser or write anything.

## In a chat
Take the postings the user pasted, linked or saved, and the CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`). Read each one in full and give one table, best first: `Job | CV fit | Hard requirements /30 | Experience /30 | Evidence /20 | Language /20 | Strengths | Gaps | Missing keywords`. Start Gaps with any dealbreaker. Say which postings couldn't be read. That is all this section needs; the rest is for a sheet.

## In a sheet

### 1. Load
Note the time in the user's time zone. Read Settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`: `search` rows, `scoring_model`, `parallel_scoring`, `night_start`, `night_end`, `day_batch`, `locations`, `work_mode`, `relocation`, `work_authorization`, `experience_tolerance`) and the CV once.

### 2. One run at a time
Two runs must never score the same jobs. If the newest `Score` row in `Runs` says `Running` and its Notes show an update less than 45 minutes ago, end at once. Otherwise append a `Score` row with Result `Running` and `updated <HH:MM>` in Notes. An older `Running` row belongs to a run that was cut off: set it to `Stopped: cut off` and go on from the sheet.

### 3. List the jobs
List every job that is waiting, in the reading order of `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md` (groups 1 and 2: `${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md`); `references/unscored-list.md` reads them from the sheet with a script. Put a job the user already applied to that was never scored (an applied Status with Score type `Quick`) at the front.

For a job whose title is clearly another field, write `Title not a match` in Gaps instead of reading it. When in doubt, read it. Never skip a job for its company, its place, missing sponsorship or a low Estimate.

- **At night** there is no number to stop at: go on until the list is empty, the time reaches `night_end`, or the usage limit stops the run.
- **During the day** (a scheduled run outside `night_start` to `night_end`), take only the first `day_batch` (default 25), one helper at a time, because the user needs their usage then. With 0, score nothing.
- **By hand,** do the number the user asks for.

### 4. Score several at once
Use the saved text of every job that has one. Score as `references/scoring.md` describes, about 25 in a batch:
- **With helper agents:** up to `parallel_scoring` (default 3) at a time, on `scoring_model`.
- **Without them:** read 8 postings at a time and score them yourself.

**Write each batch as soon as it is scored**, in the job's own row, as `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md` says: CV fit (the rubric's total, a plain number), Strengths, Gaps, Missing keywords, Score type `Deep`, what the posting itself says about sponsorship and remote work in Rank bonus, and Status `Pending`, or `Deal-breaker` for a job with a `Dealbreaker:` gap. Change the Status only if it still says `Pre-score`. A posting whose State is `closed` isn't scored: close the job as `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md` says. Set Apply type to `Resume Only` when the posting's `apply` line says `Easy Apply` and the cell is blank.

Then update `updated <HH:MM>` and the count in this run's `Score` row, and the `Scoring` row of `Progress` (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`). If a helper fails or returns fewer jobs than it was given, score the missing ones in one more batch.

### 5. Finish
Set the `Score` row to `Success`, or `Stopped: <reason>`: jobs scored, jobs still waiting with and without a saved posting, dealbreakers, postings found closed. Don't sort the sheet: `rank-jobs` does. Return one line: jobs scored, jobs left, the top 3 (title, company, CV fit).
