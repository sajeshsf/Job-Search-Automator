---
name: "daily-autopilot"
description: "This skill should be used for the scheduled job search runs, for example \"run my job search autopilot\", \"do today's job search\", \"run everything for today\" or a scheduled Claude in Chrome shortcut or scheduled task that names this skill. It should also be used when the user reports an application or wants more jobs ready, for example \"I applied to Acme\", \"the Acme job is closed\" or \"refill my top jobs\". The evening run looks for openings at the user's companies of interest, then searches LinkedIn, saves the full posting of every job whose title matches, and runs the Friday review once a week. The analysis runs, for example \"run my job search analysis\", score all those jobs overnight and in small daytime batches, and make resumes for the first 10 Top jobs. The housekeeping run, for example \"run my job search housekeeping\", checks Gmail for news on applied jobs and lists people to connect with at newly applied companies. It never applies to jobs and never sends email."
---

# Daily Autopilot

Three kinds of scheduled runs share the work (Sam, 2026-12-23):

| Run | When (user's time zone) | What |
|---|---|---|
| **Evening run** | once a day at a fixed time, by default 20:00 | openings at companies of interest, then LinkedIn searches, with every job and its full posting saved, Friday review. No scoring |
| **Analysis, night** | from `night_start` (23:00) to `night_end` (08:00), started every hour | score **every** job whose title matches, then contacts and resumes for the first `pipeline_n` (10) Top jobs |
| **Analysis, day** | every 2 hours from 10:00 to 18:00 | what the night missed, `day_batch` (25) jobs at a time |
| **Housekeeping** | `housekeeping_time` (09:00) | inbox and Network Tracker |

The night is when the user sleeps, so it may use the Claude usage limit freely. The rest of the day is the user's: score only small batches then. Between runs, each application the user reports starts a refill (last section). A prompt that says "analysis" or "night run" starts the Analysis runs section; "housekeeping" starts the Housekeeping section; a "late read" prompt starts item 3 of Step 2 only; anything else is the evening run, Steps 1 to 3.

Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers, and use the top model for everything written for the user. In a Claude in Chrome shortcut, only the browser is available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step.

## Hard rules
- Every hard rule of the skills below applies. **Never submit an application,** never message, connect, follow or save anything on LinkedIn, and never invent resume experience.
- Stop the whole run at any LinkedIn sign-in, captcha or verification page.

## Step 1: See what's due
**Unfinished work first.** Read the `Progress` tab as `${CLAUDE_PLUGIN_ROOT}/references/progress-log.md` describes, also in the Analysis, Housekeeping and Refill runs below. Take over what this kind of run can finish before starting new work of the same kind, and keep your own row up to date after every saved batch. A gap of several days is handled there too.

Read the master sheet's `Runs` tab (the shortcut or task prompt gives its URL; otherwise find it as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes), in the user's time zone:
- **Companies of interest:** on every run, if the file `Companies of Interest` has rows or the user needs sponsorship (`${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md`).
- **Scan:** due on every run, unless today already stopped at a LinkedIn checkpoint (the user must clear it first).
- **Postings:** after every scan, for each job whose title matches and that has no saved copy.
- **Housekeeping:** only if `Runs` has no `Inbox` row in the last 36 hours, because its own run was missed or isn't scheduled. Then do it last.
- **Review:** on Fridays (or the first run after a Friday with no run that day), unless this week already has a row in the `Weekly` tab.

## Step 2: Run the due work in order
The order is the user's own (Sam, 2026-12-23): sponsoring companies, then Canadian employers, then LinkedIn, saving each job on the way. The inbox and the network have their own run.

**After a rate limit:** if LinkedIn's rate limit (429) stopped a run less than 8 hours ago, or stops this one, use LinkedIn for nothing more. Skip the scan, get postings from the job boards and the web, do everything else, and say when LinkedIn can be used again.

1. **Companies of interest:** run Steps 0 to 4a of the `linkedin-daily-job-scan` skill (in a shortcut, read `skills/linkedin-daily-job-scan/SKILL.md`). It finds new openings on those companies' own job boards and sites, first for the companies that sponsor H-1B and file for green cards, then for the Canadian employers, and saves each one with its full posting. Leave its tab open.
2. **LinkedIn:** go on with Steps 4 and 5 of the scan skill: all the searches together, one request at a time with a 2-second wait, and every new job listed in `All jobs` as `Pre-score`. If it stops at a LinkedIn checkpoint, skip to the review.
3. **Postings:** the scan skill's Step 6 skips clear title mismatches and duplicates and saves the full posting of every other job, for the analysis. What the request budget leaves over is read by the **late read**, a second short Chrome run at least 6 hours after the search (by default 02:30), or found on the web by the analysis runs.
4. **Review:** if due, run the `weekly-search-review` skill.

Between skills, keep only their one-line results. Drop page text and drafts before starting the next one.

## Step 3: Notify once
Replace the separate notifications with one, under 200 characters, for example:
`Jobs 2026-12-08: 214 new, 120 match by title, 96 postings saved. Scoring starts at 11 PM. <sheet url>`
If the Friday review ran and its verdict is `Adjust` or `Realign`, lead with it: `Realign your search: 45% of jobs blocked on visa. Jobs 2026-12-11: 214 new...`, and link the review in the final message.
If a step stopped, say which and what the user must do. End with the folder link and a reminder that nothing was submitted.

## Analysis runs
One schedule starts them all; the hour decides which kind it is. It is night from `night_start` on and before `night_end`, also when that crosses midnight.
1. **Is there work?** (The first run of the night always has item 2.) Read the `Runs` tab, the unscored list and the first `pipeline_n` rows of `Top jobs`. If no job is waiting and none of those rows lacks a resume, its documents or contacts, end at once with no message and no Runs row. If another analysis run is still working (`score-jobs`, Step 2), end at once too.
2. **Openings on the web, first run of the night only:** search the companies of interest without a public job board that the evening run didn't get to, group 1 then group 2, as `${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md` describes. Do this also when item 1 found nothing waiting.
3. **Score:** run the `score-jobs` skill (in a shortcut, read `skills/score-jobs/SKILL.md`). It takes the jobs in the same order as the searches (sponsoring companies, Canadian employers, then the user's search ranking, with new jobs before the backlog) and saves after every batch.
   - **At night** it goes on until none is left. There is no fixed count per run, only the pause in item 4. If the usage limit stops it, the next hourly run carries on, so a limit that resets during the night is used again.
   - **During the day** it scores `day_batch` jobs and stops. With `day_batch` 0, score nothing.
4. **Contacts and resumes** for the first `pipeline_n` rows of `Top jobs`: at night in the last 2 hours before `night_end`, or as soon as the list is empty; during the day after the batch, for rows that lack them.
   - **Contacts:** `find-contacts`. Without Chrome, use its web sources only.
   - **Resumes:** `daily-application-pipeline`, for every job in those rows that lacks one. First the missing resumes, then the cover letters for `Resume+CL` jobs, then the other documents. Never leave such a job for the next night.
   At night, then go on scoring until `night_end`. If a later job enters the first `pipeline_n` rows, make its resume too.
5. **Notify once per night,** when the list is empty and the resumes are done, or in the last run before `night_end`:
   `Good morning: 187 jobs read, 12 new in Top jobs, 10 of 10 resumes ready. Top: 88 Head of FW @ Acme. <sheet url>`
   Say how many jobs are left, if any: the daytime batches go on with them. Then the Top jobs table (first `pipeline_n`: Job Ref, score, title, company, resume link, best contact) and a reminder that nothing was submitted. A daytime run says nothing, unless a new job entered the first `pipeline_n` rows: then one line with its title, company, score and resume link.

These runs need no browser: with the Sheets, Drive and Docs connectors they work from the saved postings in a fresh session, which also keeps each run's context small. In a Chrome shortcut they work through the page.

## Housekeeping
Once a day at `housekeeping_time`, before the user starts applying. It uses no LinkedIn, so it can run while an analysis run works: it writes other cells.
1. **Inbox:** run the `inbox-sweep` skill. It updates the applied jobs in the master `All jobs` tab (the `Applied` view) from Gmail since its last run, with the stated reason for each rejection, labels application confirmations, employers who came back and rejections in Gmail (`Application`, `Shortlisted`, `Rejection`) and saves any reply drafts. Never send an email. Without a Gmail connector or Chrome, skip it and say so.
2. **Network:** run the `network-tracker` skill (in a shortcut, read `skills/network-tracker/SKILL.md`), unless `network_tracker` is `off`. It adds 3 people with connection notes for each company the user newly applied to, including applications the inbox sweep just found, to the `Network Tracker` sheet. Never contact anyone.
3. **Notify** only if something changed, interviews and offers first: `Interview request from Acme (draft reply ready). 2 rejections, 3 confirmations, 6 people added to your Network Tracker.` Name every job that became `Shortlisted`. Then the table of status changes, follow-ups due today, the tracker's link and a reminder that no email was sent.

## Refill: when the user reports an application or a closed job
Run this instead of Steps 1 to 3 when the user says they applied to one or more jobs, says a posting is closed, or asks for more jobs to be ready. It never runs the LinkedIn searches: those belong to the evening run.

1. **Record it.** Find each job in `All jobs` by Job Ref, link, or company and title. If two open jobs fit, ask which one. Set Status `Applied`, Applied Date today (or the date the user gives) and Next follow-up 7 days later, as `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/sheet-and-notification.md` describes. Leave the row alone if its Status is already `Applied`, `Shortlisted` or `Rejected`. A job that isn't in the sheet becomes a new row, as that file describes for applications made elsewhere. Put any feedback the user gives about the job in Notes, in their words, after what is there. For a job they decided against, set Status `Expired` with Reason `Not interested`. When they say they know someone at a company, set Apply type `Referral` on its open jobs, with that person's profile link in Connection if they give it. For a posting they found **closed**, mark it as that file describes under Closed postings; it needs no Network Tracker rows.
2. **Top jobs re-ranks by itself** as soon as the Status changes: the applied job leaves, the next best moves in, and every `Resume-Ready` job stays in the list, even past `top_n`. Score nothing by default: the analysis runs do that. Only if `Top jobs` has fewer than `pipeline_n` rows and jobs are waiting, run `score-jobs` for 5 jobs per missing row, 10 at the least.
3. **Contacts and resumes:** run `find-contacts`, then `daily-application-pipeline`, for jobs that moved into the first `pipeline_n` rows of `Top jobs`, so there are always `pipeline_n` ready to apply to. Each ends at once when there is nothing to do.
4. **Calendar:** if `calendar_log` is `on` in Settings and Google Calendar can be reached, add one private event per application to the user's calendar: `Applied: <Company> - <Role>`, `calendar_log_minutes` long (or as long as the user says it took), ending at the time they applied (the time they give, else the confirmation email's, else now), with the job link, Job Ref and resume link in the description, no guests and no reminders. Look for an event for the same job that day first, and never add a second one.
5. **Network:** run `network-tracker` for the companies just applied to, unless it is `off`. If the user says they contacted someone, update that person's Status and Date sent in the tracker, and record only what they said.
6. **Reply** in one or two lines: what was recorded, how many jobs are ready, and the next one to apply to with its link.

Always do items 1, 4 and 5, even when Chrome is closed or LinkedIn can't be used; then say that the refill waits for the next report or analysis run. If another run is still working, record the application and leave the rest to that run. Several applications in one message are one refill.
