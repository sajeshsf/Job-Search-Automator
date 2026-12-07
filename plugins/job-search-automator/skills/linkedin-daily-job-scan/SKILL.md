---
name: "linkedin-daily-job-scan"
description: "This skill should be used when the user wants their saved LinkedIn job searches collected, scored against their CV and ranked into a shortlist, for example \"run the linkedin-daily-job-scan skill\", \"scan LinkedIn for new jobs\", \"run my daily job scan\" or \"find new jobs from my LinkedIn searches and score them\". It reads LinkedIn in the user's own Chrome (read-only), scores each new posting with the resume-jd-alignment-review rubric, appends rows to a Google Sheet tracker and sends a push notification with the top matches. It never applies to jobs."
---

# LinkedIn Daily Job Scan

Collect new postings from the user's saved LinkedIn searches, score each against their CV, log them to a Google Sheet, and notify the user of the best matches. This often runs unattended as a cloud scheduled task that drives the user's own Chrome through Claude in Chrome. In an unattended run, never wait for answers: when something blocks the run, stop and notify.

## Hard rules
- **Read-only on LinkedIn.** Never click Apply or Easy Apply, never message anyone, never save, follow, connect, react or dismiss anything, never change search filters. Only open pages and read them.
- **Never submit an application** anywhere.
- **Stop at any checkpoint.** If LinkedIn shows a sign-in page, captcha, "verify you're human", security check or unusual-activity warning, stop the whole run at once. Do not try to solve, bypass or retry it. Notify the user (see Step 8) and end.
- **Browse at a human pace.** Wait about 3–6 seconds between page loads, vary the delay, and open one page at a time. Never fire requests in parallel.
- **Use new tabs only.** Do not read, reuse, navigate or close any tab the user already had open.
- **Never invent scores or facts.** Score only from the JD text actually read and the CV.

## Step 0: Scheduled mode gate (scheduled runs only)
Do this step only when the prompt says the run is scheduled (for example "in scheduled mode"). A cloud scheduled task fires this skill every hour from 8 AM to 8 PM in the user's time zone. The scan must run once a day, at the first hourly run where the user's Chrome is online. Follow `references/scheduled-runs.md`:
1. Load the settings (Step 1) and open the tracker's **Runs** tab (create it if missing).
2. If today already has a run row whose Result is `Success` or starts with `Stopped`, end at once. Write nothing, and send no notification.
3. Call `list_connected_browsers`. If the settings' `browser_device_id` is not in the list, append a `Chrome offline` run row and end. Notify only if this is the last run of the day (8 PM or later local time): "LinkedIn scan didn't run today: Chrome was offline from 8 AM to 8 PM."
4. Otherwise call `select_browser` with that device ID and carry on with Step 2. Never pick a different browser, and never broadcast a pairing request.

At the end of a scheduled run (Step 9), or when it stops early, append one run row as `references/scheduled-runs.md` describes.

## Step 1: Load settings
Read the user settings exactly as `${CLAUDE_PLUGIN_ROOT}/references/config.md` describes: the private `Settings` tab of the `Job Search Tracker` spreadsheet in the user's Google Drive. Use the `search` rows, `max_jobs_per_search`, `sheet_tab`, `top_n` and, in scheduled mode, `browser_device_id`.

In an interactive session, if `browser_device_id` is not set, call `list_connected_browsers` and ask the user which browser to use (list every connected browser, by name and device ID). Save the pick to the settings, then call `select_browser`. In scheduled mode with no `browser_device_id`, notify that no browser has been picked and stop.

## Step 2: Read the CV once
Get the master CV exactly as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes. In an interactive session that means the CV attached in the chat (stored in Drive for scheduled runs). In an unattended run it means the stored Drive link, fetched fresh. Read it in full once and keep it in context for every score. Also read `${CLAUDE_PLUGIN_ROOT}/references/profile.md`; if it has real values (not `TBD`), use its dealbreakers to flag jobs. If the CV cannot be read, notify and stop.

## Step 3: Load the tracker
Use the Google Sheets connector.
1. Use the `Job Search Tracker` spreadsheet from Step 1.
2. Find the tab `sheet_tab`. If it doesn't exist, create it and write the header row from `references/sheet-and-notification.md`. Do the same for the `Today` tab.
3. Read the Date found, Job ID, Title and Company columns. Build two sets of already-seen jobs: Job IDs, and **repost keys** (see `references/sheet-and-notification.md`) for rows whose Date found is within the last 60 days.

If the Sheets connector is unavailable, notify and stop; without the tracker the run would re-score everything.

## Step 4: Collect listings
Load the Claude in Chrome tools in one ToolSearch call (list connected browsers, select browser, tabs context, tabs create, navigate, get page text, read page, find, computer, tabs close). Make sure the browser chosen in Step 0 or Step 1 is selected. Call the tabs-context tool first, then create one new tab for this run.

For each `search` row, in order:
1. Navigate the run's tab to the search URL. Check for a checkpoint (see Hard rules).
2. Read the results list. Scroll the results pane, and use the next page control only if needed, until `max_jobs_per_search` listings are collected or the results end.
3. For each listing, record: title, company, location, posted date, job ID, and job URL in the form `https://www.linkedin.com/jobs/view/<jobId>/`. The job ID is the number in `currentJobId=` or `/jobs/view/<id>`. Convert the posted date to an actual calendar date as `references/sheet-and-notification.md` describes; never store relative text such as "3 days ago". Note whether LinkedIn labels it "Reposted".
4. Drop any listing whose job ID is already in the tracker, or already collected earlier in this run (from another search). Keep the first search name it appeared in as its source.
5. Drop any listing whose repost key matches a tracker row from the last 60 days or a job already collected in this run: it is the same role reposted under a new ID. Count these as reposts for the final message, and do not open their job pages.

Then, for each new job, open its job URL in the same tab, wait for it to load, expand "See more" or "Show more" if present (expanding text is reading, not an action), and copy the full job description. If the JD will not load after one retry, record it as **JD unavailable** and move on.

If LinkedIn shows "No matching jobs", record nothing for that search and continue.

## Step 5: Score each new JD
For every job with a JD, apply the `resume-jd-alignment-review` skill's scoring rubric to the CV and that JD, exactly as that skill defines it (overall fit /100 from four sub-scores: hard requirements /30, experience depth /30, evidence and metrics /20, language match /20). Do not produce the full 12-section report for each job; produce only these fields:
- **Fit score** with the four sub-scores, for example `72 (22/24/12/14)`.
- **Strengths**: the top 3 CV achievements that match the JD's mandates, a few words each.
- **Gaps**: the top 3 critical gaps or missing core requirements.
- **Missing keywords**: high-weight JD keywords absent from the CV, comma-separated, at most 8.

Score each job independently and consistently, as if seeing it for the first time. Never assume experience the CV doesn't show. If a JD hits a profile dealbreaker, add `Dealbreaker: <which>` as the first gap.

Jobs marked JD unavailable get no score; leave the score cells blank.

## Step 6: Find people to reach out to (top jobs only)
Sort new jobs by fit score, highest first, with JD-unavailable jobs last. For the top `top_n` scored jobs only, find up to 3 people the user could reach out to. This is reading only: never connect, message, follow or view-request anyone, and stop the run at any checkpoint.
1. On the job page already open, read the "Meet the hiring team" section (or "People you can reach out to") if present: name, title, profile URL.
2. If that gives fewer than 3, open the company's LinkedIn People page with one keyword search for the role's function or for "recruiter" or "talent", and read the first results. One search per job at most, at a human pace.
3. Score each person 1–5 for how useful an outreach would be:
   - 5: listed as the job poster or hiring manager for this role
   - 4: recruiter or talent partner for this role or function
   - 3: likely manager or leader of the team the role sits in
   - 2: other recruiter at the company
   - 1: peer in the same function
   Keep the top 3 by score, ties broken by seniority.
4. Record them as `Name (Title) – score – profile URL`, separated by ` · `. If none are found, write `None found`.

## Step 7: Write to the sheet
Append one row per new job to the tab, in the order above, using the columns in `references/sheet-and-notification.md`, with Status `New`. Append in a single call where possible. Never edit or delete existing rows.

Then refresh the **Today** tab (create it with its header if missing), as `references/sheet-and-notification.md` describes: clear rows 2 and below, and write the top `top_n` scored jobs from this run, ranked. If this run found no new scored jobs, write one row saying `No new jobs on <date>` instead. The Today tab is the user's daily shortlist. Apart from this, never edit or delete existing rows.

## Step 8: Notify
Send one push notification using the format in `references/sheet-and-notification.md`: the top `top_n` matches (title, company, score) and the sheet link, in one line under 200 characters. Job links go in the final message. If no new jobs were found, say so in one line with the sheet link.

If the run stopped early (checkpoint, missing settings, unreadable CV, no Sheets access, Chrome disconnected mid-run), the notification says what stopped it, which search it reached, and what the user should do. Write any rows already scored before stopping.

If no push notification tool is available, put the same summary in the final message.

## Step 9: Clean up and report
Close only the tab this run created. In scheduled mode, append the run row (Step 0). End with the final message from `references/sheet-and-notification.md`: the top `top_n` table with job links, run counts and the sheet link.
