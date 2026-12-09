---
name: "daily-application-pipeline"
description: "This skill should be used when the user wants tailored resumes for the day's top jobs, for example \"run the daily application pipeline\", \"make resumes for today's top jobs\", \"prepare my top 10 jobs\" or the scheduled resume run after the daily scan. For each of the day's top 10 jobs from the daily Tracker it runs the recruiter review, then writes a tailored resume as a Google Doc named with the job's Job Ref in that day's Drive folder, and links it in the Tracker. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# Daily Application Pipeline

Turn the day's top jobs into ready-to-review resumes. For each one: **recruiter review, then tailored resume**, saved as a Google Doc in the day's folder (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`) and linked in the day's Tracker. The user reviews each resume and job, and applies themselves.

This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run. Usually the `daily-autopilot` skill starts this skill right after the scan.

## Hard rules
- **Never submit an application**, never click Apply or Easy Apply, never message, connect with or follow anyone.
- **LinkedIn is read-only** and follows every rule in the linkedin-daily-job-scan skill: human pace, one new tab, never touch the user's other tabs, and stop the whole run at any sign-in, captcha or verification page.
- **Never invent experience.** The resumes follow every hard rule of the tailor-application skill: select and rephrase master-resume lines only, never combine or create roles or projects.
- In the Tracker and All Jobs, write only the columns this skill owns (see `references/reports.md`).

## Step 0: Once a day, after the scan
Read the master sheet's **Runs** tab. If today has no `Scan` row with Result `Success`, end: the scan hasn't finished yet, and a later scheduled run will try again. If today already has a `Resumes` row whose Result is `Success` or starts with `Stopped`, end at once. Skip these checks only when the user starts the run by hand.

## Step 1: Inputs
1. **Settings:** read them as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes, for `pipeline_n` (default 10).
2. **Master CV:** get it as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes. Read it in full once.
3. Read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`).

## Step 2: Pick the jobs
If the user named specific jobs, use those. Otherwise open today's `<YYYY-MM-DD> Tracker` in today's folder (or the latest one, if the user runs this by hand and today has none). Take the first `pipeline_n` rows by rank with no Resume link yet and no `Dealbreaker:` gap. If there are none, say so and stop.

## Step 3: Each job, one at a time, in rank order
1. **JD:** open the job link in this run's one LinkedIn tab, expand "See more" and read the full description. If it won't load after one retry, or the posting no longer accepts applications, set the Tracker's Status to `Skipped: <reason>` and move on.
2. **Recruiter review:** run the resume-jd-alignment-review analysis on the master CV and this JD. Keep it in working memory only. Don't save a report.
3. **Tailored resume:** run the tailor-application skill in **batch mode** with the master CV, this JD and the review. Save only the resume, as a Google Doc named `<Job Ref><Company> - <Role>` (for example `08122026080003_Acme - Head of Firmware`) in today's folder. No PDF and no report documents.
4. **Record:** in the Tracker row, write the Doc link (Resume), the tailored resume's fit score (Score after) and Status `Resume ready`. Write the same link in the job's All Jobs row (column O, found by Job ID). See `references/reports.md`.
5. **Keep context lean:** keep only one summary line per job (Job Ref, title, company, score before and after, Doc link), and drop the JD and drafts before the next job.

If the run stops early, finish the current resume if possible, then go to Step 4.

## Step 4: Finish
1. Append a `Resumes` row to the Runs tab: date, time, `Success` or `Stopped: <reason>`, the number of resumes, and the skipped jobs.
2. Notify in one line under 200 characters, for example `Resumes: 9 of 10 ready in 2026-12-08. Top: 84→90 Head of FW @ Acme. <folder url>`.
3. End with a table (Job Ref, before → after score, title, company, top contact, resume link), the folder link, any skipped jobs with reasons, and a reminder that nothing was submitted: the user reviews each resume and job and applies.
4. Close only the tabs this run opened.
