---
name: "daily-application-pipeline"
description: "This skill should be used when the user wants tailored resumes for their top jobs, for example \"run the daily application pipeline\", \"make resumes for today's top jobs\", \"prepare my top 10 jobs\" or the scheduled resume run after the daily scan. For each of the first jobs in the master sheet's Top jobs tab that has no resume yet, it runs the recruiter review, saves the analysis as a Google Doc, writes a tailored resume as a formatted PDF (with an editable Google Doc) named with the job's Job Ref in the Drive folder for that Job Ref's date, then saves a Resume Review Doc (revised fit and gaps, why each line is on the resume, keyword audit, interview questions with answers), and links them in the master sheet. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# Daily Application Pipeline

Turn the top jobs into ready-to-review resumes. For each one: **recruiter review, then tailored resume, then a review of that resume**, saved as Google Docs in the job's day folder (the date in its Job Ref, see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`) and linked in the master sheet. Resumes are only for the first `pipeline_n` (default 10) jobs of the master `Top jobs` tab, never for the rest of the list or for every job scanned. The user reviews each resume and job, and applies themselves.

This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run. Usually the `daily-autopilot` skill starts this skill right after the scan.

## Hard rules
- **Never submit an application**, never click Apply or Easy Apply, never message, connect with or follow anyone.
- **LinkedIn is read-only** and follows every rule in the linkedin-daily-job-scan skill: human pace, one new tab, never touch the user's other tabs, and stop the whole run at any sign-in, captcha or verification page.
- **Never invent experience.** The resumes follow every hard rule of the tailor-application skill: select and rephrase master-resume lines only, never combine or create roles or projects.
- In the master sheet, write only the columns this skill owns in `All jobs` (see `references/reports.md`); `Top jobs` is a read-only view of it. Never add, move or delete job rows: the scan owns them.
- **Finish every job.** Make the analysis and resume for every job Step 2 picks, in this run. Run length, context size, "enough for now" or "the next run can do it" are never reasons to stop: the next run is often tomorrow, and the job may have dropped down the list by then. Leave a job undone only for a stop condition of `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md` or a reason Step 3 gives, and then name the job and the reason.

## Step 0: Anything to do?
Read the master sheet's **Runs** tab. If today has no `Scan` row with Result `Success`, end: there is no top list yet. Open the master `Top jobs` tab. If every one of its first `pipeline_n` rows already has a Resume Link, a `Skipped:` status or a status the user set (such as `Applied`), end at once without a Runs row or notification. Skip these checks only when the user starts the run by hand.

## Step 1: Inputs
1. **Settings:** read them as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes, for `pipeline_n` (default 10).
2. **Master CV:** get it as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes. Read it in full once.
3. Read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`).

## Step 2: Pick the jobs
If the user named specific jobs, use those. Otherwise build the list in this order:
Otherwise take the first `pipeline_n` rows of the master `Top jobs` tab with no Resume Link yet and Status `New`. A job carried over from an earlier day usually has its resume already; one that moved up into those rows today gets it now. If another `All jobs` row already links a resume for the same job (a repost, found by repost key), copy those links into this job's `All jobs` row instead of making a new one.

Each job's files go in the day folder for the date in its Job Ref (`Job Search Automator/<YYYY>-W<ww> (<Mon d>-<d>)/<YYYY-MM-DD>/`, in that date's ISO week folder, where the Job Ref starts `DDMMYYYY`). Find the week and day folders before creating them, as `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` describes.

If the list is empty, say so and stop. Say in one line how many jobs it holds; that is the number this run finishes.

## Step 3: Each job, one at a time, in rank order
Keep the run's own context small so all the jobs fit:
- **Where a helper agent is available** (a Claude Code session with the Agent tool): give each job to its own helper, one after another, with only the job's row (Job Ref, title, company, link, JD Doc link if saved), the master CV link, the day folder, and the steps below. The helper returns only the PDF link, the Doc links and the scores. Never read the Docs it made back into the main run.
- **Otherwise** (a Claude in Chrome shortcut): do the jobs in turn, and keep only the one summary line of item 5 per job.
- Don't pull a whole Google Doc's JSON into the conversation to find indexes. Where a shell is available, save it to a file and extract the few indexes with a short script.

1. **JD:** open the job link in this run's one LinkedIn tab, expand "See more" and read the full description. If it won't load after one retry, or the posting no longer accepts applications, set the job's `All jobs` Status to `Skipped: <reason>` and move on (for a closed posting, set Status `Expired` and its Expired on, Reason and Was columns instead, as the scan skill's `references/sheet-and-notification.md` describes under Expiry check). Otherwise save the JD as a Google Doc named `<Job Ref><Company> - <Role> - JD` in the job's day folder: the title, company, location, posted date and job link at the top, then the full description exactly as posted (headings and bullets kept, nothing summarised or edited), so the user can reread it before an interview even after the posting is taken down.
2. **Recruiter analysis:** score the master CV against this JD with the resume-jd-alignment-review rubric, then write the analysis exactly as `references/analysis-template.md` lays it out (overall fit, seniority calibration, section scores table, gap report, verdict, strengths, gaps, missing keywords, a link to the Resume Review, risks including work authorization, contacts). Save it as a Google Doc of about 2 pages (never more than 4: keep every section, but in short phrases) named `<Job Ref><Company> - <Role> - Analysis` in the job's day folder. Add the Resume Review link after step 4.
3. **Tailored resume:** run the tailor-application skill in **batch mode** with the master CV, this JD and the review. Save the resume in the job's day folder as a Google Doc named `<Job Ref><Company> - <Role>` (for example `08122026080003_Acme - Head of Firmware`) plus a presentable PDF of it, `<same name>.pdf`, as the tailor-application skill's `references/resume-layout.md` describes.
4. **Resume Review:** score the tailored resume against the JD with the same rubric (this is the Score after), then write the review exactly as `references/resume-review-template.md` lays it out (revised fit, revised gap, CV content left out, why each line is on the resume, keyword and terminology audit, interview readiness). Save it as a Google Doc of about 4 pages (never more than 6) named `<Job Ref><Company> - <Role> - Resume Review` in the job's day folder, and put its link in the Analysis Doc's top line and section 9.
5. **Record:** write the links in the job's master `All jobs` row (F Final Resume link = the PDF, T Analysis, U JD, V Resume Doc, W Resume Review, X Score after, B Status `Resume ready`; found by Job ID). The `Top jobs` view picks them up by itself. See `references/reports.md`.
6. **Keep context lean:** keep only one summary line per job (Job Ref, title, company, score before and after, the Doc links), and drop the JD and drafts before the next job.

If a stop condition hits, finish the current resume if possible, then go to Step 4.

**Check before finishing:** re-read the `Top jobs` view rows of the list from Step 2. If any still has no Resume Link and no `Skipped:` status, and no stop condition has hit, go back to Step 3 for it. Go to Step 4 only when every job is done, skipped with a reason, or blocked by a stop condition.

## Step 4: Finish
1. Append a `Resumes` row to the Runs tab: date, time, `Success` (every job in the list done or skipped with a reason) or `Stopped: <reason>` (with the jobs left undone), the number of resumes as `N of M`, and the skipped jobs. Never write `Partial` or leave jobs "for the next run".
2. Notify in one line under 200 characters, for example `Resumes: 9 of 10 ready in 2026-12-08. Top: 84→90 Head of FW @ Acme. <folder url>`.
3. End with a table (Job Ref, before → after score, title, company, top contact, resume link), the folder link, any skipped jobs with reasons, and a reminder that nothing was submitted: the user reviews each resume and job and applies.
4. Close only the tabs this run opened.
