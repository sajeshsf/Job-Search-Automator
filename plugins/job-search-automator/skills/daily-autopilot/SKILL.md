---
name: "daily-autopilot"
description: "This skill should be used for the single scheduled run that does the whole day's job search work, for example \"run my job search autopilot\", \"do today's job search\", \"run everything for today\" or a scheduled Claude in Chrome shortcut or scheduled task that names this skill. Each run scans LinkedIn for new jobs into the master sheet, drops closed postings, refreshes the Top jobs list (unapplied jobs carry over), makes resumes for top jobs that don't have one, checks Gmail for news on applied jobs, runs the Friday review once a week, and notifies the user. It never applies to jobs and never sends email."
---

# Daily Autopilot

One run that does everything due (scan, resumes, inbox sweep, Friday review), so the user schedules a single job, as often as they like, and only reviews the results. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers. In a Claude in Chrome shortcut, only the browser is available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step.

## Hard rules
- Every hard rule of the skills below applies. **Never submit an application,** never message, connect, follow or save anything on LinkedIn, and never invent resume experience.
- Stop the whole run at any LinkedIn sign-in, captcha or verification page.

## Step 1: See what's due
Read the master sheet's `Runs` tab (the shortcut or task prompt gives its URL; otherwise find it as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes), in the user's time zone:
- **Scan:** due on every run, unless today already stopped at a LinkedIn checkpoint (the user must clear it first).
- **Resumes:** due after a successful scan, for every job in the first `pipeline_n` (default 10) rows of the master `Top jobs` tab that has no resume yet, or whose very similar jobs at the same company link different resumes (see `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`).
- **Inbox:** on every run, unless `inbox_sweep` is `off` in Settings. It runs even if the scan stopped.
- **Review:** on Fridays (or the first run after a Friday with no run that day), unless this week already has a row in the `Weekly` tab.

## Step 2: Run the due work in order
1. **Scan:** run the `linkedin-daily-job-scan` skill (in a shortcut, read `skills/linkedin-daily-job-scan/SKILL.md`). It adds this run's new jobs to the master `All jobs` tab, records new applications and closed postings there, and gives Job Refs to the jobs in the `Top jobs` view (`Top jobs`, `Applied` and `Expired` are live views of `All jobs`). If it stops, skip the resumes.
2. **Resumes:** run the `daily-application-pipeline` skill. It finishes, in this run, every job in the first `pipeline_n` rows of `Top jobs` that doesn't have a resume yet. A job that moves into those rows on a later run gets its resume in that run. Never end a run with such jobs left "for the next run".
3. **Inbox:** run the `inbox-sweep` skill. It updates the applied jobs in the master `All jobs` tab (the `Applied` view) from Gmail since its last run and saves any reply drafts. Never send an email.
4. **Review:** if due, run the `weekly-search-review` skill.

Between skills, keep only their one-line results. Drop page text and drafts before starting the next one.

## Step 3: Notify once
Before notifying, check that the pipeline's Runs row says `Success`; if it says `Stopped`, the notification names the jobs left and why. Replace the separate notifications with one, under 200 characters, for example:
`Jobs 2026-12-08: 18 new (61 today), resumes 10 of 10 ready. Top: 88 Head of FW @ Acme. <sheet url>`
If the inbox sweep found an interview or offer, lead with it: `Interview request from Acme (draft reply ready). Jobs 2026-12-08: 18 new...`
If a step stopped, say which and what the user must do. End with the Top jobs table (Job Ref, score, title, company, resume link), the inbox sweep's table of status changes (if any), the folder link, and a reminder that nothing was submitted and no email was sent.
