---
name: "daily-autopilot"
description: "This skill should be used for the single scheduled run that does the whole day's job search work, for example \"run my job search autopilot\", \"do today's job search\", \"run everything for today\" or a scheduled Claude in Chrome shortcut or scheduled task that names this skill. It runs whatever is due next: the LinkedIn scan, then tailored resumes for the top jobs, then the Friday review, each only once a day, and notifies the user. It never applies to jobs."
---

# Daily Autopilot

One run that does everything due today, so the user schedules a single job and only reviews the results. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers. In a Claude in Chrome shortcut, only the browser is available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step.

## Hard rules
- Every hard rule of the skills below applies. **Never submit an application,** never message, connect, follow or save anything on LinkedIn, and never invent resume experience.
- Stop the whole run at any LinkedIn sign-in, captcha or verification page.

## Step 1: See what's due
Read the master sheet's `Runs` tab (the shortcut or task prompt gives its URL; otherwise find it as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes). In the user's time zone, today is due for:
- **Scan** unless today has a `Scan` row whose Result is `Success` or starts with `Stopped`.
- **Resumes** unless today has a `Resumes` row whose Result is `Success` or starts with `Stopped`.
- **Review** only on Fridays (or the first run after a Friday with no run that day), unless this week already has a row in the `Weekly` tab.

If nothing is due, end at once with no notification.

## Step 2: Run the due work in order
1. **Scan:** run the `linkedin-daily-job-scan` skill (in a shortcut, read `skills/linkedin-daily-job-scan/SKILL.md`). If it stops, end here: the resumes need the scan.
2. **Resumes:** once today's scan row is `Success`, run the `daily-application-pipeline` skill.
3. **Review:** if due, run the `weekly-search-review` skill.

Each skill does its own once-a-day check and writes its own `Runs` row, so a run that the browser cuts short is picked up by the next scheduled time where it left off.

Between skills, keep only their one-line results. Drop page text and drafts before starting the next one.

## Step 3: Notify once
Replace the separate notifications with one, under 200 characters, for example:
`Jobs 2026-12-08: 25 ranked, 10 resumes ready. Top: 88 Head of FW @ Acme. <folder url>`
If a step stopped, say which and what the user must do. End with the top 10 table (Job Ref, score, title, company, resume link), the folder link, and a reminder that nothing was submitted.
