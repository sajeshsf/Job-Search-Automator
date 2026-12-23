---
name: "daily-autopilot"
description: "This skill should be used for the single scheduled run that does the whole day's job search work, for example \"run my job search autopilot\", \"do today's job search\", \"run everything for today\" or a scheduled Claude in Chrome shortcut or scheduled task that names this skill. It should also be used when the user reports an application or wants more jobs ready, for example \"I applied to Acme\", \"the Acme job is closed\" or \"refill my top jobs\". The daily run searches LinkedIn first and records every new job in the master sheet, analyzes more jobs only when fewer than 10 are ready to apply to, makes resumes for the first 10 Top jobs that don't have one, checks Gmail for news on applied jobs, lists people to connect with at newly applied companies, runs the Friday review once a week, and notifies the user. It never applies to jobs and never sends email."
---

# Daily Autopilot

Three steps, always in this order: **search and record** every new job, **analyze only as needed** to keep `pipeline_n` (default 10) jobs ready to apply to, then make **resumes for the top scorers** only. The user schedules this one run at a fixed time each day. Between runs, each application the user reports starts a refill (last section). Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers. In a Claude in Chrome shortcut, only the browser is available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step.

## Hard rules
- Every hard rule of the skills below applies. **Never submit an application,** never message, connect, follow or save anything on LinkedIn, and never invent resume experience.
- Stop the whole run at any LinkedIn sign-in, captcha or verification page.

## Step 1: See what's due
Read the master sheet's `Runs` tab (the shortcut or task prompt gives its URL; otherwise find it as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes), in the user's time zone:
- **Scan:** due on every run, unless today already stopped at a LinkedIn checkpoint (the user must clear it first).
- **Score:** started after every scan, also one cut short for a reason other than LinkedIn. The skill counts the jobs ready to apply to, and reads and scores more only when there are fewer than `pipeline_n`.
- **Resumes:** due after a successful scoring, for every job in the first `pipeline_n` (default 10) rows of the master `Top jobs` tab that has no resume, Analysis or Resume Review yet, or whose very similar jobs at the same company link different resumes (see `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`).
- **Contacts:** after a successful scoring, before the resumes (so each Analysis lists them), for the first `contacts_n` (default 10) jobs of `Top jobs` with blank Contacts.
- **Inbox:** on every run, unless `inbox_sweep` is `off` in Settings. It runs even if the scan stopped.
- **Network:** on every run, after the inbox, unless `network_tracker` is `off` in Settings. It runs even if the scan stopped, because it doesn't use LinkedIn.
- **Review:** on Fridays (or the first run after a Friday with no run that day), unless this week already has a row in the `Weekly` tab.

## Step 2: Run the due work in order
**After a rate limit:** the search still comes first. If LinkedIn's rate limit (429) stopped a run less than 8 hours ago, or stops this one, use LinkedIn for nothing more: skip the scan and the contacts, run the score and resumes only for jobs whose posting is already saved (`${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`), then the inbox and network, and say when LinkedIn can be used again. Jobs that already have a resume stay ready.

1. **Scan:** run the `linkedin-daily-job-scan` skill (in a shortcut, read `skills/linkedin-daily-job-scan/SKILL.md`). It runs all the searches together, lists the new jobs in the master `All jobs` tab, and records new applications there. If it stops at a LinkedIn checkpoint, skip to the inbox.
2. **Score:** run the `score-jobs` skill (in a shortcut, read `skills/score-jobs/SKILL.md`). It scores the most promising `Unscored` jobs if fewer than `pipeline_n` are ready, saving each posting it reads, and gives Job Refs to the jobs in the `Top jobs` view. Finding enough jobs ready is a success, not a stop. If it stops, skip the contacts and resumes.
3. **Contacts:** run the `find-contacts` skill (in a shortcut, read `skills/find-contacts/SKILL.md`). It writes up to 3 people per job to `All jobs` column J. Reading only: never message, connect or follow anyone. If it stops at a LinkedIn checkpoint, go on to the resumes.
4. **Resumes:** run the `daily-application-pipeline` skill. It finishes, in this run, every job in the first `pipeline_n` rows of `Top jobs`: first the missing resumes, so those jobs are ready to apply to, then their other documents. A job that moves into those rows on a later run gets its resume in that run. Never end a run with such jobs left "for the next run".
5. **Inbox:** run the `inbox-sweep` skill. It updates the applied jobs in the master `All jobs` tab (the `Applied` view) from Gmail since its last run, labels application confirmations and rejections in Gmail and saves any reply drafts. Never send an email.
6. **Network:** run the `network-tracker` skill (in a shortcut, read `skills/network-tracker/SKILL.md`). It adds 3 people with connection notes for each company the user newly applied to, including applications the inbox sweep just found, to the `Network Tracker` sheet. Never contact anyone.
7. **Review:** if due, run the `weekly-search-review` skill.

Between skills, keep only their one-line results. Drop page text and drafts before starting the next one.

## Step 3: Notify once
Before notifying, check the pipeline's Runs row (there is none when every resume was already done); if it says `Stopped`, the notification names the jobs left and why. Replace the separate notifications with one, under 200 characters, for example:
`Jobs 2026-12-08: 18 new (61 today), 17 ready to apply. Top: 88 Head of FW @ Acme. <sheet url>`
If the inbox sweep found an interview or offer, lead with it: `Interview request from Acme (draft reply ready). Jobs 2026-12-08: 18 new...`
If the Friday review ran and its verdict is `Adjust` or `Realign`, say so right after any interview news: `Realign your search: 45% of jobs blocked on visa. Jobs 2026-12-11: 18 new...`, and link the review in the final message.
If a step stopped, say which and what the user must do. End with the Top jobs table (Job Ref, score, title, company, resume link, best contact), the inbox sweep's table of status changes (if any), the number of people added to the Network Tracker with its link, the folder link, and a reminder that nothing was submitted and no email was sent.

## Refill: when the user reports an application or a closed job
Run this instead of Steps 1 to 3 when the user says they applied to one or more jobs, says a posting is closed, or asks for more jobs to be ready. It never runs the LinkedIn searches: those belong to the daily run.

1. **Record it.** Find each job in `All jobs` by Job Ref, link, or company and title. If two open jobs fit, ask which one. Set Status `Applied`, Applied Date today (or the date the user gives) and Next follow-up 7 days later, as `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/sheet-and-notification.md` describes. Leave the row alone if its Status is already `Applied` or later. A job that isn't in the sheet becomes a new row, as that file describes for applications made elsewhere. Put any feedback the user gives about the job in Notes, in their words, after what is there. For a job they decided against, set `Not interested`. For a posting they found **closed**, mark it as that file describes under Closed postings; it needs no Network Tracker rows.
2. **Score:** run `score-jobs`, which stops after its count when enough jobs are ready.
3. **Contacts and resumes:** run `find-contacts`, then `daily-application-pipeline`, for jobs that moved into the first rows of `Top jobs`. Each ends at once when there is nothing to do.
4. **Network:** run `network-tracker` for the companies just applied to, unless it is `off`. If the user says they contacted someone, update that person's Status and Date sent in the tracker, and record only what they said.
5. **Reply** in one or two lines: what was recorded, how many jobs are ready, and the next one to apply to with its link.

Always do items 1 and 4, even when Chrome is closed or LinkedIn can't be used; then say that the refill waits for the next report or daily run. If another run is still working, record the application and leave the rest to that run. Several applications in one message are one refill.
