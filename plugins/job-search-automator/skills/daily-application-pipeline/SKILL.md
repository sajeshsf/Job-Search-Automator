---
name: "daily-application-pipeline"
description: "This skill should be used when the user wants tailored resumes for their top jobs, for example \"run the daily application pipeline\", \"make resumes for today's top jobs\", \"prepare my top 10 jobs\" or the resume step after the daily scan or after an application. For the first jobs in the master sheet's Top jobs tab, it first makes every missing tailored resume, as a formatted PDF (with an editable Google Doc) named with the job's Job Ref in the Drive folder for that Job Ref's date, using one shared resume for very similar jobs at the same company, so all of them are ready to apply to. Then it writes a scored cover letter for each job whose form takes one, and saves a recruiter analysis and a Resume Review Doc for each (revised fit and gaps, why each line is on the resume, keyword audit, interview questions with answers), and links them in the master sheet. It runs as a Claude in Chrome scheduled shortcut or in a Claude Code session. It never applies to jobs."
---

# Daily Application Pipeline

Turn the top jobs into ready-to-review resumes. **Every missing resume comes first**, so the jobs at the top are ready to apply to as early as possible; then a job whose form takes a cover letter gets one, and each job gets its analysis and a review of its resume. All are saved in the job's day folder (the date in its Job Ref, see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`) and linked in the master sheet. Resumes are only for the first `pipeline_n` (default 10) jobs of the master `Top jobs` tab, plus very similar jobs at the same company elsewhere in `Top jobs`, which share one resume (`${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`), never for the rest of the list or for every job scanned. The user reviews each resume and job, and applies themselves.

This usually runs unattended as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any file, sheet, Drive or Docs step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers in an unattended run. Usually an analysis run of the `daily-autopilot` skill starts this skill after the scoring and contacts, and a refill starts it after an application. **Use the top model** for everything made here (`${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, Which model does what).

## Hard rules
- **Never submit an application**, never click Apply or Easy Apply, never message, connect with or follow anyone.
- **LinkedIn is read-only** and follows every rule in the linkedin-daily-job-scan skill: 2 seconds after every operation, one new tab, and only for postings with no saved copy, never touch the user's other tabs, and stop the whole run at any sign-in, captcha or verification page.
- **Never invent experience.** The resumes follow every hard rule of the tailor-application skill: select and rephrase master-resume lines only, never combine or create roles or projects.
- In the master sheet, write only the columns this skill owns in `All jobs` (see `references/reports.md`); `Top jobs` is a read-only view of it. Never add, move or delete job rows: the scan owns them.
- **Finish every job.** Make the analysis and resume for every job Step 2 picks, in this run. Run length, context size, "enough for now" or "the next run can do it" are never reasons to stop: the next run is often tomorrow, and the job may have dropped down the list by then. Leave a job undone only for a stop condition of `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md` or a reason Step 3 gives, and then name the job and the reason.

## Step 0: Anything to do?
Read the master sheet's **Runs** tab. If there is no `Score` row at all from the last 48 hours, end: the top list isn't up to date yet (unless a refill started this). Open the master `Top jobs` tab. If every one of its first `pipeline_n` rows already has a Final Resume link, plus an Analysis Link, a Resume Review link and, for Apply type `Resume+CL`, a Final CL link (read them in its `All jobs` row), or has `Skipped:` in Reason (AI), and no two very similar open jobs at one company link different resumes, end at once without a Runs row or notification. Skip these checks only when the user starts the run by hand.

## Step 1: Inputs
1. **Settings:** read them as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes, for `pipeline_n` (default 10).
2. **Master CV:** get it as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes. Read it in full once.
3. Read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`).

## Step 2: Pick the jobs
If the user named specific jobs, use those. Otherwise take the first `pipeline_n` rows of the master `Top jobs` tab, read their `All jobs` rows, and make two lists, both in rank order:
- **Resumes:** Status `Pending` and no Final Resume link (H).
- **Documents:** every job on the first list, plus each job with a resume but no Analysis (S), no Resume Review (Z), or no Final CL link (I) when its Apply type is `Resume+CL` and `cover_letters` isn't `off`, such as one that a run left unfinished.

Never make anything for a job further down, except a very similar job that shares a resume (below). The list moves as jobs arrive and the user applies: a finished resume stays linked and is never remade. A job carried over from an earlier day usually has its resume already; one that moved up into those rows today gets it now. If another `All jobs` row already links a resume for the same job (a repost, found by repost key), copy those links into this job's `All jobs` row instead of making a new one.

**Group them by company.** Read `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md` and apply it to the first `pipeline_n` rows of `Top jobs`, including rows that already have a resume:
1. For each company, add its very similar jobs from the rest of `Top jobs` (Status `Pending` or `Resume-Ready`) and find any very similar job already applied to there. Titles suggest a group; confirm it from the JDs in Step 3.
2. Decide which resume the group uses (reuse the one sent, keep the one they share, or make one shared resume).
3. Each group is one item of this run's list, done together at its lead job's rank. Its jobs that have no JD or Analysis yet get them; its jobs that have them keep them.
A very similar job in the first `pipeline_n` rows that links a different resume from its group is part of the list too.

Each job's files go in the day folder for the date in its Job Ref (`Job Search Automator/<YYYY>-W<ww> (<Mon d>-<d>)/<YYYY-MM-DD>/`, in that date's ISO week folder, where the Job Ref starts `DDMMYYYY`). Find the week and day folders before creating them, as `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` describes.

If the list is empty, say so and stop. Say in one line how many jobs and groups each list holds; those are the numbers this run finishes.

## Step 3: Resumes first, then documents
Work in two rounds. **Round 1** makes the resume for every job or group on the first list (items 1 to 3). Start **round 2** (items 4 to 7) only when round 1 is finished, so a run that hits a usage limit leaves jobs ready to apply to rather than half of them fully documented. In both rounds go in rank order.

Keep the run's own context small so all the jobs fit:
- **Where a helper agent is available** (a Claude Code session with the Agent tool): give each job, or each whole group, to its own helper on the most capable model (never the `scoring_model`), at most 2 at a time, with only its rows (Job Ref, title, company, link, strengths, gaps, missing keywords, and the links already saved), the JD text, the master CV link, the day folder, and the items of this round. Get all the JDs in the main run first (item 1), so no helper uses LinkedIn or Chrome. The helper returns only the PDF link, the Doc links and the scores. Never read the Docs it made back into the main run.
- **Otherwise** (a Claude in Chrome shortcut): do the jobs in turn, and keep only the one summary line per job.
- Don't pull a whole Google Doc's JSON into the conversation to find indexes. Where a shell is available, save it to a file and extract the few indexes with a short script.

For a group, do items 1, 4 and 5 for each of its jobs, and the others once for the group.

**Round 1**

1. **JD:** take the full description from the saved copy, as `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md` describes; only a job without one is read from LinkedIn, once, and then saved there. If it can't be read after one retry, write `Skipped: <reason>` in the job's Reason (AI), leave its Status `Pending`, and move on. If it was just read and is closed, mark it as the scan skill's `references/sheet-and-notification.md` describes under Closed postings and move on. Otherwise, if X is blank, save the JD as a Google Doc named `<Job Ref><Company> - <Role> - JD` in the job's day folder: the title, company, location, posted date and job link at the top, then the full description exactly as posted (headings and bullets kept, nothing summarised or edited), so the user can reread it before an interview even after the posting is taken down.
2. **Tailored resume:** run the tailor-application skill in **batch mode** with the master CV, this JD, and the job's Strengths, Gaps and Missing keywords from the sheet as the review (when they are blank, score the CV against the JD with the resume-jd-alignment-review rubric first, without writing it up). Save the resume in the job's day folder as a Google Doc named `<Job Ref><Company> - <Role>` (for example `08122026080003_Acme - Head of Firmware`) plus a presentable PDF of it, `<same name>.pdf`, as the tailor-application skill's `references/resume-layout.md` describes. For a group, give the skill all the JDs and their strengths and gaps and make one shared resume, named and checked as `company-groups.md` describes; when it says to reuse a resume, make none and use that one's links.
3. **Record the resume at once:** in the job's `All jobs` row (found by Job ID), write H Final Resume link = the PDF, X JD, Y Resume Doc, T Final Resume Fit Score (the tailored resume's CV fit, from the tailor-application skill) and E Status `Resume-Ready`. For a group, write every open job's row: the same H and Y, and its own X and T. The job is now ready to apply to, and the `Top jobs` view shows it by itself.

**Round 2**

4. **Cover letter,** only when the job's Apply type is `Resume+CL` and `cover_letters` isn't `off`: write it with the tailor-application skill's `references/cover-letter-guide.md` from the tailored resume, the master CV and this JD, and score it with `references/cover-letter-scoring.md` there. Anything that file lists as **Confirm** is left out of the letter in an unattended run, never assumed. Save it as `<Job Ref><Company> - <Role> - Cover letter` (Google Doc and PDF) in the job's day folder, and write I Final CL link = the PDF and U Final CL Fit Score. A letter that fails its fact check, or still scores below 85 after its revisions, is linked with its real score and named in the final message. Do the letters of all jobs before the other documents, because they are needed to apply.
5. **Recruiter analysis:** score the master CV against this JD with the resume-jd-alignment-review rubric, then write the analysis exactly as `references/analysis-template.md` lays it out (overall fit, seniority calibration, section scores table, gap report, verdict, strengths, gaps, missing keywords, a link to the Resume Review, risks including work authorization, contacts). Save it as a Google Doc of about 2 pages (never more than 4: keep every section, but in short phrases) named `<Job Ref><Company> - <Role> - Analysis` in the job's day folder, and **write its link in S Analysis Link right away**, before anything else (Sam, 2026-12-30: the link is there whenever an analysis was made). Add the Resume Review link after item 6; where a saved Doc can't be edited, make the Resume Review first and link it from the start.
6. **Resume Review:** use the Final Resume Fit Score from round 1 (if T is blank, score the tailored resume against the JD with the same rubric), then write the review exactly as `references/resume-review-template.md` lays it out (revised fit, revised gap, CV content left out, why each line is on the resume, keyword and terminology audit, interview readiness). Save it as a Google Doc of about 4 pages (never more than 6) named `<Job Ref><Company> - <Role> - Resume Review` in the job's day folder, and put its link in the Analysis Doc's top line and section 9. For a group, score the resume against each JD and write one review for all of them, linked from each job's Analysis. For a reused resume, add no new review unless it has none: link the existing one, and put the new job's score in the Analysis section 9 with one line on what the resume doesn't cover.
7. **Record the documents:** write Z Resume Review (the same Z for a group), then read the row back: S Analysis Link must hold the Doc of item 5. If an Analysis Doc for this Job Ref is already in the day folder but S is blank, link it instead of making another. See `references/reports.md`.

**Progress:** after each job, update this run's row in the `Progress` tab (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`): which Job Refs have what, and which come next.

**Keep context lean:** keep only one summary line per job (Job Ref, title, company, score before and after, the Doc links, and which jobs share the resume), and drop the JD and drafts before the next job.

If a stop condition hits, finish the current resume if possible, then go to Step 4.

**Check before finishing:** re-read the `Top jobs` view rows of the list from Step 2. If any still has no resume, cover letter it needs, Analysis or Resume Review and no `Skipped:` in Reason, or very similar open jobs at one company still link different resumes, and no stop condition has hit, go back to Step 3 for it. Go to Step 4 only when every job is done, skipped with a reason, or blocked by a stop condition.

## Step 4: Finish
1. Append a `Resumes` row to the Runs tab: date, time, `Success` (every job in the list done or skipped with a reason) or `Stopped: <reason>` (with the jobs left undone), the number of jobs with a resume as `N of M` and with all documents as `N of M`, any shared resumes (`Acme: 2 jobs, 1 resume`), and the skipped jobs. Never write `Partial` or leave jobs "for the next run".
2. Notify in one line under 200 characters, for example `Resumes: 9 of 10 ready in 2026-12-08. Top: 84→90 Head of FW @ Acme. <folder url>`.
3. End with a table (Job Ref, before → after score, title, company, top contact, resume link; mark a shared resume `shared with <Job Refs>` and one reused from an earlier application `same as sent <date>`), the folder link, any skipped jobs with reasons, and a reminder that nothing was submitted: the user reviews each resume and job and applies.
4. Close only the tabs this run opened.
