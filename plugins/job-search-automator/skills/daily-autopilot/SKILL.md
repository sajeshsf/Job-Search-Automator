---
name: "daily-autopilot"
description: "This skill should be used for the scheduled runs that do the whole day's job search work, for example \"run my job search autopilot\", \"do today's job search\", \"run everything for today\" or a scheduled Claude in Chrome shortcut or scheduled task that names this skill. It should also be used when the user reports an application or wants more jobs ready, for example \"I applied to Acme\", \"the Acme job is closed\" or \"refill my top jobs\". The evening run looks for openings at the user's companies of interest, checks Gmail for news on applied jobs, lists people to connect with at newly applied companies, searches LinkedIn, saves the full posting of every job whose title matches, and runs the Friday review once a week. The night run, for example \"run my job search night run\", scores all those jobs while the user sleeps and makes resumes for the first 10 Top jobs. It never applies to jobs and never sends email."
---

# Daily Autopilot

Two scheduled runs share the work (Sam, 2026-12-23):

| Run | When (user's time zone) | What |
|---|---|---|
| **Evening run** | once a day at a fixed time, by default 20:00 | openings at companies of interest, inbox and network, LinkedIn searches, save the full postings, Friday review. No scoring |
| **Night run** | from `night_start` (00:00) to `night_end` (08:00), started every hour | score **every** job whose title matches, then contacts and resumes for the first `pipeline_n` (10) Top jobs |

The night is when the user sleeps, so it may use the Claude usage limit freely. The rest of the day is the user's: do no bulk scoring then. Between runs, each application the user reports starts a refill (last section). A prompt that says "night run" starts the Night run section; a "late read" prompt starts item 5 of Step 2 only; anything else is the evening run, Steps 1 to 3.

Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers, and use the top model for everything written for the user. In a Claude in Chrome shortcut, only the browser is available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step.

## Hard rules
- Every hard rule of the skills below applies. **Never submit an application,** never message, connect, follow or save anything on LinkedIn, and never invent resume experience.
- Stop the whole run at any LinkedIn sign-in, captcha or verification page.

## Step 1: See what's due
Read the master sheet's `Runs` tab (the shortcut or task prompt gives its URL; otherwise find it as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes), in the user's time zone:
- **Companies of interest:** on every run, if the file `Companies of Interest` has rows or the user needs sponsorship (`${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md`).
- **Scan:** due on every run, unless today already stopped at a LinkedIn checkpoint (the user must clear it first).
- **Postings:** after every scan, for each job whose title matches and that has no saved copy.
- **Inbox:** on every run, unless `inbox_sweep` is `off` in Settings. It doesn't use LinkedIn.
- **Network:** on every run, after the inbox, unless `network_tracker` is `off` in Settings. It doesn't use LinkedIn.
- **Review:** on Fridays (or the first run after a Friday with no run that day), unless this week already has a row in the `Weekly` tab.

## Step 2: Run the due work in order
The order is the user's own (Sam, 2026-12-23): companies of interest, inbox and network, LinkedIn, then the postings.

**After a rate limit:** if LinkedIn's rate limit (429) stopped a run less than 8 hours ago, or stops this one, use LinkedIn for nothing more. Skip the scan, get postings from the job boards and the web, do everything else, and say when LinkedIn can be used again.

1. **Companies of interest:** run Steps 0 to 4a of the `linkedin-daily-job-scan` skill (in a shortcut, read `skills/linkedin-daily-job-scan/SKILL.md`). It finds new openings on those companies' own job boards and sites and saves them with their full postings. Leave its tab open.
2. **Inbox:** run the `inbox-sweep` skill. It updates the applied jobs in the master `All jobs` tab (the `Applied` view) from Gmail since its last run, labels application confirmations and rejections in Gmail and saves any reply drafts. Never send an email.
3. **Network:** run the `network-tracker` skill (in a shortcut, read `skills/network-tracker/SKILL.md`). It adds 3 people with connection notes for each company the user newly applied to, including applications the inbox sweep just found, to the `Network Tracker` sheet. Never contact anyone.
4. **LinkedIn:** go on with Steps 4 and 5 of the scan skill: all the searches together, one request at a time with a 2-second wait, and every new job listed in `All jobs` as `Unscored`. If it stops at a LinkedIn checkpoint, skip to the review.
5. **Postings:** the scan skill's Step 6 skips clear title mismatches and duplicates and saves the full posting of every other job, for the night run. What the request budget leaves over is read by the **late read**, a second short Chrome run at least 6 hours after the search (by default 02:30), or found on the web by the night run.
6. **Review:** if due, run the `weekly-search-review` skill.

Between skills, keep only their one-line results. Drop page text and drafts before starting the next one.

## Step 3: Notify once
Replace the separate notifications with one, under 200 characters, for example:
`Jobs 2026-12-08: 214 new, 120 match by title, 96 postings saved. Scoring starts at midnight. <sheet url>`
If the inbox sweep found an interview or offer, lead with it: `Interview request from Acme (draft reply ready). Jobs 2026-12-08: 214 new...`
If the Friday review ran and its verdict is `Adjust` or `Realign`, say so right after any interview news: `Realign your search: 45% of jobs blocked on visa. Jobs 2026-12-11: 214 new...`, and link the review in the final message.
If a step stopped, say which and what the user must do. End with the inbox sweep's table of status changes (if any), the number of people added to the Network Tracker with its link, the folder link, and a reminder that nothing was submitted and no email was sent.

## Night run
1. **Is there work?** Read the `Runs` tab, the unscored list and the first `pipeline_n` rows of `Top jobs`. If no job is waiting and none of those rows lacks a resume, its documents or contacts, end at once with no message and no Runs row. If another night run is still working (`score-jobs`, Step 2), end at once too. Outside `night_start` to `night_end`, end at once unless the user started it by hand.
2. **Score everything:** run the `score-jobs` skill (in a shortcut, read `skills/score-jobs/SKILL.md`). It takes the jobs in the reading order, saves after every batch, and goes on until none is left. There is no fixed count per run, only the pause in item 3. If the usage limit stops it, the next hourly run carries on, so a limit that resets during the night is used again.
3. **From 06:00, or as soon as the list is empty,** pause the scoring for the top of the list:
   - **Contacts:** `find-contacts`. Without Chrome, use its web sources only.
   - **Resumes:** `daily-application-pipeline`, for every job in the first `pipeline_n` rows of `Top jobs` that lacks one. First the missing resumes, then the other documents. Never leave such a job for the next night.
   Then go on scoring until `night_end`. If a later job enters the first `pipeline_n` rows, make its resume too.
4. **Notify once per night,** when the list is empty and the resumes are done, or in the last run before `night_end`:
   `Good morning: 187 jobs read, 12 new in Top jobs, 10 of 10 resumes ready. Top: 88 Head of FW @ Acme. <sheet url>`
   Say how many jobs are left, if any: the next night goes on with them. Then the Top jobs table (first `pipeline_n`: Job Ref, score, title, company, resume link, best contact) and a reminder that nothing was submitted.

This run needs no browser: with the Sheets, Drive and Docs connectors it works from the saved postings in a fresh session, which also keeps each run's context small. In a Chrome shortcut it works through the page.

## Refill: when the user reports an application or a closed job
Run this instead of Steps 1 to 3 when the user says they applied to one or more jobs, says a posting is closed, or asks for more jobs to be ready. It never runs the LinkedIn searches: those belong to the daily run.

1. **Record it.** Find each job in `All jobs` by Job Ref, link, or company and title. If two open jobs fit, ask which one. Set Status `Applied`, Applied Date today (or the date the user gives) and Next follow-up 7 days later, as `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/sheet-and-notification.md` describes. Leave the row alone if its Status is already `Applied` or later. A job that isn't in the sheet becomes a new row, as that file describes for applications made elsewhere. Put any feedback the user gives about the job in Notes, in their words, after what is there. For a job they decided against, set `Not interested`. For a posting they found **closed**, mark it as that file describes under Closed postings; it needs no Network Tracker rows.
2. **Score nothing by default.** `Top jobs` moves up by itself, and new jobs are scored at night. Only if `Top jobs` has fewer than `pipeline_n` rows and jobs are waiting, run `score-jobs` for 5 jobs per missing row, 10 at the least.
3. **Contacts and resumes:** run `find-contacts`, then `daily-application-pipeline`, for jobs that moved into the first `pipeline_n` rows of `Top jobs`, so there are always `pipeline_n` ready to apply to. Each ends at once when there is nothing to do.
4. **Calendar:** if `calendar_log` is `on` in Settings and Google Calendar can be reached, add one private event per application to the user's calendar: `Applied: <Company> - <Role>`, `calendar_log_minutes` long (or as long as the user says it took), ending at the time they applied (the time they give, else the confirmation email's, else now), with the job link, Job Ref and resume link in the description, no guests and no reminders. Look for an event for the same job that day first, and never add a second one.
5. **Network:** run `network-tracker` for the companies just applied to, unless it is `off`. If the user says they contacted someone, update that person's Status and Date sent in the tracker, and record only what they said.
6. **Reply** in one or two lines: what was recorded, how many jobs are ready, and the next one to apply to with its link.

Always do items 1, 4 and 5, even when Chrome is closed or LinkedIn can't be used; then say that the refill waits for the next report or night run. If another run is still working, record the application and leave the rest to that run. Several applications in one message are one refill.
