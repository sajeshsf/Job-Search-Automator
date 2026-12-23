---
name: "daily-autopilot"
description: "This skill should be used for the single scheduled run that does the whole day's job search work, for example \"run my job search autopilot\", \"do today's job search\", \"run everything for today\" or a scheduled Claude in Chrome shortcut or scheduled task that names this skill. Each run searches LinkedIn for new jobs into the master sheet, scores the best of them, drops closed postings, refreshes the Top jobs list (unapplied jobs carry over), makes resumes for top jobs that don't have one, checks Gmail for news on applied jobs, lists people to connect with at newly applied companies, runs the Friday review once a week, and notifies the user. It never applies to jobs and never sends email."
---

# Daily Autopilot

One run that does everything due (search, scoring, contacts, resumes, inbox sweep, network tracker, Friday review), so the user schedules a single job, as often as they like, and only reviews the results. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers. In a Claude in Chrome shortcut, only the browser is available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step.

## Hard rules
- Every hard rule of the skills below applies. **Never submit an application,** never message, connect, follow or save anything on LinkedIn, and never invent resume experience.
- Stop the whole run at any LinkedIn sign-in, captcha or verification page.

## Step 1: See what's due
Read the master sheet's `Runs` tab (the shortcut or task prompt gives its URL; otherwise find it as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes), in the user's time zone:
- **Scan:** due on every run, unless today already stopped at a LinkedIn checkpoint (the user must clear it first).
- **Score:** due after every scan, and also when the scan was cut short for a reason other than a LinkedIn checkpoint: jobs an earlier run listed may still wait in `To score`.
- **Resumes:** due after a successful scoring, for every job in the first `pipeline_n` (default 10) rows of the master `Top jobs` tab that has no resume, Analysis or Resume Review yet, or whose very similar jobs at the same company link different resumes (see `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`).
- **Contacts:** after a successful scoring, before the resumes (so each Analysis lists them), for the first `contacts_n` (default 10) jobs of `Top jobs` with blank Contacts.
- **Inbox:** on every run, unless `inbox_sweep` is `off` in Settings. It runs even if the scan stopped.
- **Network:** on every run, after the inbox, unless `network_tracker` is `off` in Settings. It runs even if the scan stopped, because it doesn't use LinkedIn.
- **Review:** on Fridays (or the first run after a Friday with no run that day), unless this week already has a row in the `Weekly` tab.

## Step 2: Run the due work in order
**After a rate limit:** if the last `Scan` row says `Stopped` for a rate limit (429), run the score, contacts and resumes first and the scan last, with 3 to 5 seconds between requests. The waiting jobs are then ready even if LinkedIn stops the search again.

1. **Scan:** run the `linkedin-daily-job-scan` skill (in a shortcut, read `skills/linkedin-daily-job-scan/SKILL.md`). It runs all the searches together, lists the new jobs in the master `All jobs` tab, and records new applications there. If it stops at a LinkedIn checkpoint, skip to the inbox.
2. **Score:** run the `score-jobs` skill (in a shortcut, read `skills/score-jobs/SKILL.md`). It reads and scores the best jobs in the `To score` tab several at a time, marks closed postings, and gives Job Refs to the jobs in the `Top jobs` view. If it stops, skip the contacts and resumes.
3. **Contacts:** run the `find-contacts` skill (in a shortcut, read `skills/find-contacts/SKILL.md`). It writes up to 3 people per job to `All jobs` column J. Reading only: never message, connect or follow anyone. If it stops at a LinkedIn checkpoint, go on to the resumes.
4. **Resumes:** run the `daily-application-pipeline` skill. It finishes, in this run, every job in the first `pipeline_n` rows of `Top jobs`: first the missing resumes, so those jobs are ready to apply to, then their other documents. A job that moves into those rows on a later run gets its resume in that run. Never end a run with such jobs left "for the next run".
5. **Inbox:** run the `inbox-sweep` skill. It updates the applied jobs in the master `All jobs` tab (the `Applied` view) from Gmail since its last run, labels application confirmations and rejections in Gmail and saves any reply drafts. Never send an email.
6. **Network:** run the `network-tracker` skill (in a shortcut, read `skills/network-tracker/SKILL.md`). It adds 3 people with connection notes for each company the user newly applied to, including applications the inbox sweep just found, to the `Network Tracker` sheet. Never contact anyone.
7. **Review:** if due, run the `weekly-search-review` skill.

Between skills, keep only their one-line results. Drop page text and drafts before starting the next one.

## Step 3: Notify once
Before notifying, check that the pipeline's Runs row says `Success`; if it says `Stopped`, the notification names the jobs left and why. Replace the separate notifications with one, under 200 characters, for example:
`Jobs 2026-12-08: 18 new (61 today), resumes 10 of 10 ready. Top: 88 Head of FW @ Acme. <sheet url>`
If the inbox sweep found an interview or offer, lead with it: `Interview request from Acme (draft reply ready). Jobs 2026-12-08: 18 new...`
If the Friday review ran and its verdict is `Adjust` or `Realign`, say so right after any interview news: `Realign your search: 45% of jobs blocked on visa. Jobs 2026-12-11: 18 new...`, and link the review in the final message.
If a step stopped, say which and what the user must do. End with the Top jobs table (Job Ref, score, title, company, resume link, best contact), the inbox sweep's table of status changes (if any), the number of people added to the Network Tracker with its link, the folder link, and a reminder that nothing was submitted and no email was sent.
