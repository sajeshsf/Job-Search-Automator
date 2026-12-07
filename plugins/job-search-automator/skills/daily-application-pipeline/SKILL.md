---
name: "daily-application-pipeline"
description: "This skill should be used when the user wants today's top jobs taken through review and resume tailoring in one go, for example \"run the daily application pipeline\", \"prepare my top 10 jobs\", \"review and tailor my resume for today's shortlist\" or \"process today's top jobs\". For each of the day's top 10 jobs from the Job Search Tracker it runs the recruiter review and then the tailored resume, writes a one-page report per stage, and saves everything to Google Drive with a ranked summary. It never applies to jobs."
---

# Daily Application Pipeline

Take the day's top jobs from the tracker through two stages each, **recruiter review → tailored resume**, and hand the user a ranked folder of ready-to-review applications. The user does everything after that (final edits, outreach, applying) manually.

## Hard rules
- **Never submit an application**, never click Apply or Easy Apply, never message, connect with or follow anyone.
- **LinkedIn is read-only** and follows every rule in the linkedin-daily-job-scan skill: human pace (3–6 seconds between page loads), one new tab, never touch the user's existing tabs, and stop the whole run at any sign-in, captcha or verification page.
- **Never invent experience.** The tailored resumes follow every hard rule of the tailor-application skill: select and rephrase master-resume lines only, never combine or create roles or projects.
- Never edit or delete tracker rows written by other skills, except the Status cell and the columns this skill owns (see `references/reports.md`).

## Step 1: Inputs
1. **Master CV**: use the master CV the user uploaded or attached from Google Drive in this conversation. If none is present, ask the user to upload it or attach it from Google Drive, and wait. Read it in full once and keep it in context for every job.
2. **Config**: read `~/.job-search-automator/config.json` for `sheet_name` (default "Job Search Tracker"), `sheet_tab` (default "LinkedIn Daily") and `top_n` (default 10).
3. Read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`).

## Step 2: Pick the jobs
If the user named specific jobs (links or rows), use those. Otherwise, with the Google Sheets connector:
1. Open the tracker tab and read all rows.
2. Take rows from the most recent "Date found" (today's run, or the latest run if today has none), with Status `New`, a fit score, and no `Dealbreaker:` gap.
3. Sort by fit score, highest first, and keep the top `top_n`.
4. Tell the user the list (rank, score, title, company) in one short table and continue without waiting.

If no rows qualify, say so and stop. Suggest running linkedin-daily-job-scan first.

## Step 3: Process each job, one at a time, in rank order
Create the run folder `Job Search/<YYYY-MM-DD>/` in My Drive, then for each job:
1. **Folder**: create `<rank>. <Company> - <Role>/` inside the run folder.
2. **JD**: open the job URL in the run's one Chrome tab (load the Claude in Chrome tools in one ToolSearch call; call tabs-context first, then create one tab). Expand "See more" and copy the full job description. If it will not load after one retry, or the posting says it is no longer accepting applications, mark the job **Skipped** with the reason and move on.
3. **Stage 1, recruiter review**: run the resume-jd-alignment-review skill's full analysis on the master CV and this JD. Save a **one-page review report** Google Doc in the job folder, named `1 - Recruiter review - <Company> - <Role>`, using the template in `references/reports.md`.
4. **Stage 2, tailored resume**: run the tailor-application skill in **batch mode** with the master CV, this JD and the Stage 1 review, saving into the job folder. It creates the resume Google Doc and PDF and the one-page tailoring report; name the report `2 - Tailoring report - <Company> - <Role>`.
5. **Tracker**: set the row's Status to `Resume ready` (or `Skipped`) and write the job folder link in the pipeline's column (see `references/reports.md`).
6. **Keep context lean**: once a job's files are saved, keep only its summary line (rank, title, company, before and after score, top gap, folder link) and drop the JD and drafts from working memory before starting the next job.

If the run stops early (checkpoint, lost connector), finish saving the current job if possible, then go to Step 4 with what is done.

## Step 4: Summary and notification
1. Save a one-page **Daily summary** Google Doc in the run folder, named `0 - Daily summary - <YYYY-MM-DD>`, using the template in `references/reports.md`. It includes the top contacts the scan recorded for each job, if any.
2. If a push notification tool is available, send one line under 200 characters, for example `Pipeline: 9 of 10 resumes ready. Top: 84→90 Head of FW @ Acme. Folder: <url>`.
3. End with the summary table, the run folder link, any skipped jobs with reasons, and a reminder that nothing was submitted: the user reviews, reaches out and applies themselves.
4. Close only the tab this run created.
