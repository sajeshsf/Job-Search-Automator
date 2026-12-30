# Job Search Automator

A growing toolkit for running a more targeted job search with Claude.

## Install

In Claude Code:

```
/plugin marketplace add sajeshsf/job-search-automator
/plugin install job-search-automator@sajeshsf-plugins
```

Or install in one step (Claude Code 2.1.275 or later):

```
/plugin install job-search-automator --marketplace sajeshsf/job-search-automator
```


## Quick start: your ranked jobs and resumes every day

1. Install the plugin (above).
2. Install the Claude in Chrome extension in the Chrome where you're signed in to LinkedIn and Google.
3. Say "set up my daily job scan", attach your CV (PDF or Google Drive), and answer one short list of questions (where and how you want to work). That's the only time you're asked anything. Claude builds LinkedIn searches from your CV, creates your `Job Search Automator` folder in Drive, runs a quick test scan, makes sample tailored resumes, and schedules the evening search, the analysis and the morning inbox check.

Every evening the autopilot searches in your own Chrome, and overnight it analyzes what it found:
- **Companies of interest:** first it looks for openings on the job boards and sites of the companies in your `Companies of Interest` file, which you can edit. If you need visa sponsorship, it fills that file with companies that sponsor H-1B and file for green cards. If you want to work in Canada and need a permit, it adds Canadian employers with positive LMIAs, including the Global Talent Stream, and looks at them second.
- **Search:** runs all your LinkedIn searches together, up to about 1,000 jobs each, asking LinkedIn only for jobs posted since the last run, and lists every new job in the All jobs tab of your one master sheet. Old card-only, closed and rejected rows move to a yearly archive sheet each week, so the sheet stays fast.
- **Every job read:** the full posting of every job whose title fits is saved to your Drive as it is found. Only titles from another field and exact reposts are skipped.
- **Night analysis:** from 11 PM to 8 AM, while you sleep, it reads and scores all of them against your CV, in the same order as the searches: your companies of interest first, then your LinkedIn searches, and new jobs before older ones. What the night misses is done in the day, 25 jobs every 2 hours. A lighter Claude model does the scoring, and the most capable one writes everything in your name. Most of your Claude usage stays free during the day. The Top jobs tab is a live view of the best 25 open jobs, ranked by fit with a few bonus points for fresh postings and jobs that are quick to apply to (and, if you need a visa, 10 points when the posting says it sponsors, or 6 or 3 when the company has recent H-1B approvals in the public USCIS data). Every job with a resume ready, and every referral, also stays in the list until you apply, even past 25. Jobs you haven't applied to yet stay in the list on later days, so you don't miss a good one. Each job in the list gets a Job Ref such as `08122026114303_` (run date, time and rank).
- **Resumes and analysis:** the first 10 jobs in Top jobs are kept ready to apply to. As the list moves, any job that enters the first 10 gets its documents, and finished ones stay linked. Every missing resume is made first. A job whose application takes a cover letter also gets one, checked against your CV and scored. Each job gets a tailored resume as a PDF in the MIT CAPD resume format, one full page or two full pages (plus an editable Google Doc you can change by asking in chat), a saved copy of the job description for interview prep, then a recruiter analysis you can read and a review of the resume, all in the folder for the day it joined the list (inside that week's folder), named with its Job Ref. Very similar jobs at the same company share one resume, so an employer never gets two different versions from you, and a new job at a company you already applied to reuses the resume you sent. Jobs further down the list get none of these, unless they share a resume with one of the first 10.
- **Other openings:** the search also looks up other recent openings at the companies at the top of your list.
- **Contacts:** for each of the first 10 jobs, finds up to 3 people to reach out to (the hiring manager, the team's leader, the recruiter) on LinkedIn and public web pages, with where each was found. If one of your own LinkedIn connections works there, their profile link goes in the Connection column, so you can ask for a referral. It never messages, connects with or follows anyone.
- **Inbox:** every morning at 9, checks Gmail for replies to jobs you applied to, moves each one's Status forward in All jobs (Applied, Shortlisted when the employer comes back to you, Rejected) with a one-line summary and the email link, labels the emails `Application`, `Shortlisted` and `Rejection` in Gmail so you can review each kind together, and saves reply drafts for interview requests and recruiters. It never sends an email.
- **Networking:** in the same morning run, and when you report an application, for each company you newly applied to, adds 3 people to your Network Tracker sheet, leaders first, each with a connection note to paste. You send them. It never contacts anyone.
- **Saved postings:** each posting is read once, on the company's job board, LinkedIn or the web, and its full text is saved in your own Job Postings sheet. Scoring, contacts and resumes work from that copy, which keeps LinkedIn requests low and lets you read a posting after it is taken down.
- **Picking up again:** the Progress tab says what is finished, what is left and where to go on. If a run is cut off, or you're away for some days, the next run carries on from there.
- **Closed jobs:** if a posting turns out to be closed when you go to apply, say "the Acme job is closed". It moves to the Expired tab, and the next job moves up.
- **Fridays:** a review Doc that opens with a verdict on your search strategy (On track, Adjust or Realign) and why, then covers missing skills, why applications were rejected (what employers said, and patterns marked as likely), market trends for your role (demand, skills, sponsorship, remote work) and how to change your searches.
- **You:** open Top jobs, review each resume and job, and apply yourself. Then tell Claude "I applied to Acme": it records the application (also in your Google Calendar, if you turn that on), adds people to your Network Tracker, and makes the resume for the job that moves into your first 10. Or set the job's Status yourself to `Applied` in All jobs and it moves to the Applied tab at once (or `Expired` to drop it for good). Top jobs, Applied and Expired are read-only views of All jobs, so a job is never in two places. Nothing is ever submitted for you.

```
Job Search Automator/
  Job Search Master        your one sheet, with these tabs:
                             Settings, Runs (run log), Weekly (Friday summaries)
                             Progress: what is unfinished and where to pick it up
                             All jobs: every job seen, one row each. The ten columns of
                                       Top jobs, then Location, Strengths, Gaps, Missing
                                       keywords, Notes, Source search, Posted Date, Found Date,
                                       Analysis Link, Final Resume Fit Score, Final CL Fit
                                       Score, Applied Date, Last Update Date (run columns
                                       grouped). Sorted by score. The only job tab you edit
                             Top jobs (view): the best 25 open jobs from every day, sorted by
                                       total score, the first 10 with a resume: Job Ref,
                                       Company, Title, Total score, Status, Apply type, Job
                                       link, Final Resume link, Final CL link, Connection
                             Applied (view): jobs you applied to, kept current from Gmail: the
                                       All jobs columns, then the stage reached, application
                                       dates, last update, email and posting
                             Expired (view): postings that closed, and jobs you dropped: the
                                       All jobs columns, then Expired on, Reason, Was
  Job Postings             the full text of every posting read, one row per job
  Network Tracker          people to connect with at each company you applied to
  Companies of Interest    employers whose openings are looked up first; edit it any time
  Job Search Archive 2026  old rows moved out of All jobs
  Master CV/               your CV, if you uploaded it as a file
  2026-W50 (Dec 7-13)/     one folder per week:
    Weekly job search review – 2026-12-11   the Friday report on skills, market and searches
    2026-12-08/            files for the jobs that joined the list that day:
      08122026114301_Acme - Head of Firmware.pdf         tailored resume, ready to upload
      08122026114301_Acme - Head of Firmware             the same resume as an editable Google Doc
      08122026114301_Acme - Head of Firmware - Cover letter.pdf   when the application takes one
      08122026114301_Acme - Head of Firmware - Analysis  recruiter analysis to read (Google Doc)
      08122026114301_Acme - Head of Firmware - JD        the job description as posted, for interview prep
      08122026114301_Acme - Head of Firmware - Resume Review  why each line is on the resume, keyword audit,
                                                         interview questions with answers (Google Doc)
      ...
```

**Status** in the job list is one of eight words: `Pre-score` (found, not read yet), `Pending` (scored, no resume yet), `Resume-Ready`, `Applied`, `Shortlisted` (the employer asked for details, an assessment or an interview), `Rejected`, `Deal-breaker` (something rules you out, such as a required clearance) and `Expired` (closed, a duplicate, or dropped by you).

**Apply type** says how much work the application is: `Resume Only` (a short form or Easy Apply), `Resume+CL` (the same, and it takes a cover letter), `Referral` (one of your own connections works there), `Long` (several pages and an account, such as Workday) and `Company site` (the employer's own system, such as Amazon's). Blank means it isn't known yet.

**Heads-up:** LinkedIn's user agreement doesn't allow automated access. The scan reads slowly and never clicks, messages or applies, but you use it at your own risk.

## Skills

| Skill | What it does |
|---|---|
| resume-jd-alignment-review | Scores and critiques a resume against a job description the way a senior recruiter would: overall fit score with sub-scores, section scores, gaps, missing keywords, an ATS format check and questions for you. Diagnosis only; it does not rewrite your resume. |
| tailor-application | Builds a one full page or two full page resume for one job description from your master resume. A career coach decides what to select and how to reframe it, and a copywriter picks and rephrases your own sentences. It never merges or invents roles or projects. You get a Google Doc and PDF, and a Resume Review: before and after scores, the gaps that remain, what was left out and why, why each line is on the resume, a keyword audit, and likely interview questions with how to answer them from your CV. Give it several very similar jobs at one company and it makes one shared resume. Cover letters, when the application takes one or you ask, are fact-checked against your CV and scored out of 100, with what would raise the score. It can also score a letter you already have. Never submits an application. |
| linkedin-daily-job-scan | Runs all your LinkedIn searches together in your own Chrome (read-only, up to about 1,000 job cards per search, one request at a time with a 2-second wait, within a request budget that protects your account), asks only for jobs posted since the last run, and lists every new job in your master sheet's All jobs tab with the status Pre-score. Reads at least 1,000 cards a day, going further back if needed. Then it saves the full posting of every job whose title fits, from company job boards and LinkedIn, for the night analysis. Skips jobs and exact reposts it has already seen, and moves old rows to a yearly archive. Usually run by the daily autopilot. Stops if LinkedIn asks you to sign in or verify, and never applies. |
| score-jobs | Reads and scores every unscored job whose title fits, until none is left or morning comes, in the order of your searches (your companies of interest first), with small daytime batches for the rest. It works from the saved postings, looks on the web for those still missing, and scores several batches at once with the alignment review's rubric, on a lighter model that agreed with the top model in a 40-job test. Then it refreshes Top jobs: the best 25 open jobs from any day, plus every other job with a resume ready (by Total score, out of 100: up to 80 for how well your CV matches, 10 for visa sponsorship, 5 for a quick application and 5 for a new posting, with jobs outside your location preference kept out), each with a Job Ref and, where the application form is known, its apply type. Because it works from the sheet, you can run it alone, and it picks up where a cut-off run stopped. Runs overnight and in small daytime batches, or say "score my new jobs" at any time. |
| setup-daily-scan | Gets you from install to a hands-free daily job search after one message: takes your CV and a few answers, asks where you want to work (places, remote, hybrid or on-site, relocation), builds LinkedIn searches from your CV and that answer (your title, the next level up, adjacent titles, your domains), creates your private tracker sheet, runs a test scan, makes sample tailored resumes, and schedules the evening, analysis and housekeeping runs. Run it again any time to change your searches. |
| daily-autopilot | The scheduled runs. In the evening it looks for openings at your companies of interest, searches LinkedIn, saves the full postings, and runs the Friday review once a week. Overnight, and in small daytime batches, it scores every job whose title fits, then finds contacts and makes the resumes for the first 10 jobs in Top jobs. In the morning it checks your inbox for application news and adds people to your Network Tracker. Between runs, say "I applied to Acme" or "the Acme job is closed" to record it and get the next job ready. |
| find-contacts | Finds people you could reach out to about each of your top 10 jobs: the job poster or hiring manager, the leader of the team, and the recruiter, from the LinkedIn job page, LinkedIn people search, web search, the company's own pages and public org-chart or news pages. Keeps the best 3 per job with a score and where each was found in the Contacts column. If one of your own first-degree connections works at the company, their profile link goes in the Connection column. Read-only: it never messages, connects with or follows anyone, and doesn't open profiles. Runs in the analysis runs, or say "find contacts for my top jobs". |
| network-tracker | Turns each application into a networking opportunity. For every company you applied to, finds 3 people worth knowing (the leader closest to the role, then the CTO or a founder; at an agency, the recruiter and its leaders) from company pages and public web pages, and writes a short connection note for each from facts in your CV. It logs them in a separate Network Tracker sheet, where you mark who you contacted, connected with or skipped. It never messages or connects with anyone, and doesn't use LinkedIn for the lookup. Runs every morning and after each application you report, or say "update my network tracker". |
| inbox-sweep | Checks Gmail (through the Gmail page in your Chrome, or the Gmail connector) for job mail since its last run: hiring systems such as Greenhouse, Lever and Workday, LinkedIn application notices, and the companies you applied to. It matches each email to a job you applied to in the master sheet's All jobs tab (shown in the Applied view), moves its Status forward (Applied, Shortlisted, Rejected, with the stage such as Interview beside it), records the date, a one-line summary (with the stated reason for a rejection) and the email link, sets the next follow-up, adds applications it finds in the inbox that aren't tracked yet, labels confirmations `Application`, emails where the employer comes back to you `Shortlisted` and rejections `Rejection`, and saves replies to interview requests and recruiter emails as Gmail drafts. It never sends, archives or deletes email. Runs every morning, or say "check my inbox for job updates". |
| weekly-search-review | Every Friday, reads the week's jobs and writes a Google Doc in that week's folder on your most frequent missing skills and keywords, project and domain gaps, strengths your CV should show more clearly, which searches work, why applications were rejected, trends in your own results and in the job market (demand for your role, skills, the visa and sponsorship climate if you need one, remote work), with dated sources, a verdict on whether your strategy is on track or has to be realigned, and 3 to 5 search changes to try, each naming the setting to edit. It never edits your CV or settings. |
| daily-application-pipeline | Runs at the end of the night analysis and after each application you report, and keeps the first 10 jobs in Top jobs ready to apply to. It first writes every missing tailored resume, from your master CV only, saved as a formatted PDF and an editable Google Doc named with the job's Job Ref in the folder for the day it joined the list and linked in the master sheet. Where the application takes a cover letter, it writes and scores one. Then it saves a recruiter analysis for each job, and a Resume Review Doc on its resume (revised fit and gaps, why each line is kept, keyword audit, interview questions with answers). Very similar jobs at one company share one common resume built from all their job descriptions, scored against each; any other role there keeps its own. You review and apply yourself. |

## How to use

Ask something like "Review my resume against this JD" and attach or paste the job description and your resume.

Then ask "Tailor my resume for this job" with your master resume uploaded or attached from Google Drive. It asks you a few questions about gaps first, then saves the tailored resume as a formatted PDF and an editable Google Doc, and a Resume Review, in `Job Search Automator/Applications/` in your Google Drive. Ask for a cover letter too if you want one. It comes with a score out of 100, and "Score my cover letter for this job" works on any letter you have.

To set up the daily LinkedIn scan, say "set up my daily job scan" (see Quick start). To scan once by hand, ask "Run the linkedin-daily-job-scan skill". It needs Claude in Chrome, with you signed in to LinkedIn, and the Google Drive and Google Sheets connectors.

To make the day's resumes by hand, ask "Run the daily application pipeline". It works from the master sheet's Top jobs tab.

Optional: fill in `plugins/job-search-automator/references/profile.md` with your target roles, preferences and dealbreakers so every skill can use them.

## LinkedIn daily scan: change your filters and schedule

**Filters.** Your searches live in a private `Settings` tab in your `Job Search Master` sheet, not in the plugin. That keeps your settings out of any public repo, and plugin updates won't overwrite them. The setup-daily-scan skill builds searches from your CV and fills in the tab. The layout is in `plugins/job-search-automator/config/settings.example.csv`.

- To add or change a search, edit a `search` row (a short name in Value, the LinkedIn search URL in URL), or run setup again. Pasted URLs are used exactly as written. Delete a row to drop a search.
- Your master CV isn't typed into the tab. Attach it in the chat (upload a PDF or attach it from Google Drive). An uploaded PDF is copied to `Master CV/`. A Drive link is stored as a link only and never copied. Either way, `cv_drive_link` points to it.
- Inbox sweep settings: `inbox_sweep` (`on` or `off`, default on), `inbox_lookback_days` (days of mail the first sweep reads, default 30), `inbox_drafts` (`on` or `off`, default on), `inbox_applied_label`, `inbox_shortlisted_label` and `inbox_rejection_label` (the Gmail labels for application confirmations, for emails where the employer comes back to you and for rejections, default `Application`, `Shortlisted` and `Rejection`, or `off`).
- Location: `locations` (places you want to work, separated by `;`), `work_mode` (remote, hybrid, on-site) and `relocation` (no, yes, or yes to named places). Setup asks for these. Searches are built from them, and a job that needs you on-site or hybrid somewhere you ruled out is flagged and kept out of Top jobs.
- Optional settings: `top_n` (best open jobs in the Top jobs tab, default 25; other jobs with a resume ready stay too), `min_cards_per_day` (cards the day's first scan reads at the least, going further back than the last run if needed, default 1000; lower it for shorter runs), `max_jobs_per_search` (cards swept per search, default 1000), `max_linkedin_requests` (requests the searches may make in any 6 hours, 10 job cards each, default 250), `night_start` and `night_end` (the hours for the night analysis, default 23:00 and 08:00), `day_batch` (jobs scored in each daytime run, default 25, 0 for none), `housekeeping_time` (inbox and networking, default 09:00), `scoring_model` (the Claude model that scores jobs, default sonnet), `parallel_scoring` (batches of jobs scored at the same time, default 3, at most 3), `cv_points` (how much of the 100-point Total score is CV match, default 80), `easy_apply_points` (points for jobs with the apply type `Resume Only`, default 5, 0 for off), `cover_letters` (`on` or `off`, default on: write a letter for the first Top jobs whose application takes one), `experience_tolerance` (how far below the years a posting asks for still counts as meeting it, in percent, default off), `company_searches_per_run` (companies of interest without a public job board searched on the web per evening in each group, default 25), `calendar_log` (`on` or `off`, default off: put reported applications on your calendar) and `calendar_log_minutes` (default 5), `contacts_n` (default 10), `network_tracker` (`on` or `off`, default on), `network_people` (people per company, default 3), `network_companies_per_run` (default 15), `network_note_limit` (characters in a connection note, default 300; use 200 for a free LinkedIn account) and `pipeline_n` (jobs at the top of Top jobs kept ready to apply to, default 10).

**Schedule.** Setup schedules four runs where it can: the **evening run** (companies of interest, LinkedIn searches, postings, Friday review; 8 PM unless you choose another time), a short **late read** at 2:30 AM for postings the LinkedIn limit left over, the **analysis**, every hour from 11 PM to 7 AM and every 2 hours from 10 AM to 6 PM, which ends at once when nothing waits, and the **housekeeping** at 9 AM (inbox and networking). The first two run in your own Chrome, so it has to be open then. The other two don't need your computer when they run as Claude scheduled tasks. Otherwise setup gives you Claude in Chrome shortcuts to paste and schedule with the clock icon in the side panel, which is the only step Claude can't do for you; then Chrome has to stay open at night. Marking a job Applied in the sheet doesn't start anything by itself: tell Claude, or the next analysis run catches up. The Friday review runs once a week. If you set up three shortcuts in v0.7 or v0.8, they still work, but the new ones replace them. The shortcuts read the plugin's instructions from this public repository, so you don't need a fork. Fork it only if you want to control when updates reach you.

## Repository guide

Every folder has a README that lists what's in it and links to the level below:

- [plugins/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/README.md): the plugins in this marketplace (one, Job Search Automator).
- [plugins/job-search-automator/skills/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/job-search-automator/skills/README.md): one folder per skill, each with its own README listing its `SKILL.md` and reference files.
- [plugins/job-search-automator/references/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/job-search-automator/references/README.md): shared rules every skill follows (autopilot, settings, Drive layout, master CV, running in Chrome, profile).
- [plugins/job-search-automator/config/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/job-search-automator/config/README.md): placeholder settings examples only.
- `.claude-plugin/` (marketplace manifest) and `.github/` (validate and auto-release workflows) hold no user-facing docs.

## Roadmap

- Application tracker in Google Sheets
- Interview prep and Calendar scheduling

## A note from the developer

Job hunting had quietly turned into a second full-time job. I was reading hundreds of job descriptions, tailoring my resume for each one, applying, and then hearing nothing back, often without even knowing whether the role was real.

I built Job Search Automator to change that. I wanted a more reliable system that puts my effort where it actually counts: on roles that genuinely fit, with applications that are properly aligned to each one. It starts small, with one honest, recruiter-style review of a resume against a job description, and I am adding to it as I use it in my own search.

If it saves you some of those hours too, I would love to hear about it. Ideas and issues are welcome on GitHub.

Sam ([@sajeshsf](https://github.com/sajeshsf))

## License

MIT. See [LICENSE](LICENSE).

## Version

0.1.0: first release with one skill.

0.2.0: adds tailor-application and a shared profile template.

0.3.0: adds linkedin-daily-job-scan, a daily LinkedIn shortlist scored against your CV and logged to Google Sheets.

0.4.0: reworks tailor-application as a coach-directed copywriter (traceable lines, PDF, tailoring report), adds daily-application-pipeline, and adds top-10 contact discovery to the LinkedIn scan.

0.4.1: fixes the LinkedIn scan's Step 7 heading, stores the actual posted date instead of "3 days ago", skips reposted jobs by matching company and title, and updates the review skill's description to the standard format.

0.5.0: runs the LinkedIn scan from the cloud: an hourly 8 AM to 8 PM scheduled task that drives your own Chrome and scans once a day, with settings in a Settings tab of your tracker sheet and the master CV in Google Drive.

0.6.0: adds setup-daily-scan, so anyone can go from their CV to a scheduled daily top 10, and a Today tab with the day's top jobs.

0.7.0: runs entirely from your Chrome as scheduled Claude in Chrome shortcuts, sweeps up to 1,000 jobs per search and ranks the top 25 daily, builds searches from your CV, and adds a Friday weekly-search-review.

0.8.0: one Job Search Automator folder in Drive with a master sheet and a dated folder per day holding that day's ranked Tracker and tailored resume Google Docs, each job tagged with a Job Ref.

0.9.0: hands-free: setup asks one set of questions, then runs a test scan, makes sample resumes and schedules a single daily-autopilot run (scan, resumes, Friday review). Skills no longer stop to ask for confirmation between steps. One Jobs sheet per day that every run adds to (All jobs and Top 10 tabs), resumes only for the Top 10, a readable analysis Doc, a saved JD Doc and a formatted resume PDF per Top 10 job, and a master sheet kept to settings, run log, weekly summary and applied jobs.

0.9.1: tailored resumes are saved as PDFs in the MIT CAPD format, at most 2 pages with a second page more than half full, analysis Docs kept to about 2 pages (4 at most) (with the Google Doc kept as the editable copy), and this release's download includes the full v0.9.0 changes: one Jobs sheet per day, analysis and JD Docs, and the new Top 10 column order.

0.9.2: tailored resumes aim for about 500 words per page, drop the Summary heading, and fold consecutive titles at one employer into one block with a summed timeline (no empty roles).

0.9.3: tailored resumes get tighter line spacing (single-spaced, with each heading's rule directly under it), fixing the extra space Google Docs adds on import; a combined role's title starts from the earliest title, led by any promotion-speed line.

0.9.4: the Analysis Doc follows a fixed recruiter layout (overall fit, seniority calibration, 7-row section scores table, gap report, verdict, strengths, gaps, keywords, resume changes, interview prep, risks, contacts), and a new work_authorization setting flags and screens out jobs that rule the user out.

0.11.0: each Top 10 job gets a Resume Review Doc on its tailored resume: revised fit and gap in the Analysis layout, CV content left out with reasons, why each line is on the resume, a keyword and terminology audit, and interview questions with evidence-based answers. The Analysis links to it instead of repeating resume changes and interview prep, and the hand-run tailoring report uses the same layout.

0.12.0: the daily scan sweeps up to 1,000 cards per keyword search with a fast read-only in-page collector, 2 searches at a time (new parallel_searches setting), scores cards as code, pre-flags work-authorization and years-of-experience lines in each JD, and skips cards already swept earlier in the day; every run finishes the analysis and resume for all Top 10 jobs, catches up on Top 10 jobs left without a resume in the previous 2 days, and checks the PDF font after the Docs import; cover letters (written only when you ask) follow one fixed template (contact header from your CV, date, hiring manager block, four set paragraphs and "Sincerely,") saved as a one-page PDF with an editable Google Doc.

0.12.1: re-release of 0.12.0 so the release zip holds all of it: the wider daily scan (fast in-page collector, up to 1,000 cards per search, 2 searches at a time), every run finishing resumes for all Top 10 jobs with a 2-day catch-up, and the fixed cover letter template. No other changes.

0.13.0: setup asks your location preference as its own question (places, remote, hybrid or on-site, relocation), saved as Settings rows that both the searches and the scoring use, so jobs on-site somewhere you ruled out stay out of the list; the daily list becomes Top jobs, the best 25 (resumes still for the first 10), ranked by fit plus bonus points for fresh postings and for employers that say they sponsor visas; the day's first scan reads at least 1,000 cards, widening to the past month if needed; and slim days are topped up with yesterday's best unapplied jobs.

0.14.0: adds inbox-sweep, run in every autopilot run: it checks Gmail for news on jobs you applied to, moves each Applied row's Status forward (Received, Assessment, Interview, Offer, Rejected) with the date, a one-line summary and the email link in two new columns, sets the next follow-up, adds applications found in the inbox, and saves replies to interview requests and recruiters as Gmail drafts, never sent. New settings inbox_sweep, inbox_lookback_days and inbox_drafts.

0.15.0: one master sheet for every job: the scan adds each job it scores to a Jobs tab and rebuilds a Top jobs list of the best 25 open jobs from any day, so jobs you haven't applied to yet carry over (this replaces the day sheets and the slim-day top-up). Every run checks whether listed and applied postings still accept applications and moves closed ones to a new Expired tab; marking a job Applied moves it to Applied, and Not interested drops it for good. Existing day sheets are moved in once and left in place. Includes 0.13.0 and 0.14.0.

0.16.0: the Friday review adds market trends: this week against the 4 weeks before in your own results (postings per search, fit by domain, rising keywords, remote mix, jobs blocked by work authorization or sponsoring), plus a few web searches on demand for your role, in-demand skills, the immigration and sponsorship climate for your status and remote work, each with a dated source. Search changes now name the setting to edit. Queries use only generic terms from your CV and settings. The Weekly tab gets a Market note column.

0.16.1: tailored resumes are exactly one full page or two full pages, never a page that stops part way. A second page is filled to the bottom with more of your own relevant CV lines, or the resume is cut back to one full page.

0.17.0: the All jobs tab (renamed from Jobs) uses your column order (Job Ref, Status, Fit score, Title, Job link, Final Resume link, Apply type, Company, Location, Contacts, Posted, Strengths, Gaps, Missing keywords, Source search, Found, Notes) with one Status per job, and keeps every job the scan sees, not only the ones read in full. Apply type (Easy Apply or Company site) comes from the job page. Old card-only, closed and rejected rows move to a yearly archive sheet each week. Day folders and the Friday review now sit in a folder per week, such as 2026-W51 (Dec 14-20). A one-time migration moves existing sheets and folders.

0.18.0: no job is stored twice: Top jobs, Applied and Expired are now live, read-only views of All jobs, so you change a job's Status in one place (All jobs) and it moves between the views at once. All jobs gains columns for the application (Applied Date, Next follow-up, Last update, Email, Posting) and for expiry (Expired on, Reason, Was), and a Rank score formula. The inbox sweep and the expiry check write there. Applications you made elsewhere become All jobs rows. Runs no longer use copy-paste or sorting in the sheet, which went wrong when you had a filter on. A one-time migration moves existing sheets.

0.19.0: one resume per company for very similar roles: the scan looks up other openings at the companies at the top of your list, and very similar jobs at one company now share one common resume, written from all their job descriptions and scored against each. Any other role keeps its own resume, a company you already applied to gets the same resume you sent, and staffing agencies are not grouped. Top jobs, Applied and Expired now start with the same columns as All jobs, in the same order, with each view's own columns after them (a one-time update moves your sheet). A new find-contacts skill finds the hiring manager, team leader and recruiter for each of the top 10 jobs on LinkedIn and public web pages, read-only, with where each was found. If you need H-1B sponsorship, jobs now rank higher by how likely the company is to sponsor: 10 points when the posting says so, 6 when the company had 10 or more H-1B approvals last fiscal year, 3 when it had 1 to 9 (change them with the visa_points setting), and postings that only say H-1B are no longer missed. The Friday review opens with a strategy verdict, On track, Adjust or Realign, based on visa rule changes, blocked jobs, sponsors in your list, fit, replies and advice not yet acted on.

0.19.1: re-release of 0.19.0 so the release zip holds all of it: shared resumes for very similar jobs at one company, the same columns in every job tab, the find-contacts skill, H-1B sponsorship points and the Friday strategy verdict. Releases are now built from the merged branch, so a pull request with several commits ships whole. No other changes.

0.20.0: rejection emails get a `Rejection` label in Gmail, so you can review them together. Each inbox check labels the rejections it reads and changes nothing else about the email: they stay in your inbox. It also recognizes LinkedIn's "Your application to..." rejection notices. New setting inbox_rejection_label: another label name, or `off`.

0.21.0: faster daily runs. All LinkedIn searches now move forward together and ask only for jobs posted since the last run, with never more than 3 requests at once, and every new job is listed in the sheet before any scoring starts. Scoring is its own skill, score-jobs: it works from a new sorted To score tab, scores several batches of jobs at once, and picks up where a cut-off run stopped. The first 10 Top jobs are kept ready to apply to: every missing resume is made first, then the analysis and Resume Review, including for jobs an earlier run left without them. Every job level your searches cover now scores the same, so roles compete on CV match, plus the sponsorship and freshness points. New setting parallel_scoring; parallel_searches now defaults to 3.

0.22.0: Easy Apply jobs rank 5 points higher, so jobs that are quick to apply to come sooner in Top jobs. The fit score doesn't change. New setting easy_apply_points: another number, or 0 to turn it off. Each scoring run also fills in missing apply types. You can also add a search that shows only Easy Apply jobs (add &f_AL=true to its URL), and its jobs are marked Easy Apply in the sheet. Application confirmation emails get an `Applied` label in Gmail, next to the `Rejection` label on rejections, and stay in your inbox. New setting inbox_applied_label: another label name, or `off`. The visa_points setting is now written `10; 6; 3`, because Google Sheets turned `10/6/3` into a date. The searches now keep a request budget (new setting max_linkedin_requests, 250 in any 6 hours) with 2 requests at once, because a run with about 1,000 requests in little over an hour hit LinkedIn's rate limit. After a rate limit, the collector sends nothing for 8 hours, and the next run scores the waiting jobs before it searches again.

0.23.0: new network-tracker skill: every application becomes a networking opportunity. For each company you applied to, it lists 3 people worth knowing, leaders first, with a short connection note for each, in a separate Network Tracker sheet. Runs after the inbox check in every daily run and never contacts anyone. New settings network_tracker (on or off), network_people, network_companies_per_run and network_note_limit. Fit score and Score after are now always a plain number. The sub-scores are in the job's analysis Doc, and a score estimated from the search card only is shown in grey italics instead of with (card). Your filter on All jobs now always covers the newest rows. Top jobs now lists the best 25 open jobs plus every other job with a resume ready that you haven't applied to, sorted by total score, which has its own column right after Notes. One-time updates change your existing sheet to match.

0.24.0: one score. Every job now has a single Total score from 0 to 100, in the same column in every tab, and Top jobs is sorted by it: up to 80 points for how well your CV matches, 10 for visa sponsorship, 5 for a quick application and 5 for a new posting. The parts are at the far right of All jobs. A job whose posting hasn't been read yet has the status Unscored and no score, and the To score tab is gone. The total of a job you applied to stays as it was that day. New setting cv_points. A one-time update changes your existing sheet and keeps a copy of the old one.

0.25.0: search first, analysis only as needed. The daily run, once a day at a fixed time, searches and records every new job first. It analyzes more jobs only when fewer than 10 are ready to apply to, and makes resumes only for the first 10 in Top jobs. Between runs, say "I applied to Acme": the application is recorded, your Network Tracker is updated, and the list is refilled if fewer than 10 jobs are ready. With enough jobs ready, new ones wait as Unscored, which saves Claude usage. In Chrome, a second shortcut does the refill.

0.25.1: fixes the Total score of jobs you applied to: the new-posting points now stay as they were on the day you applied. Before, they kept counting down when the Applied Date was stored as a real date.

0.26.0: each job posting is opened on LinkedIn once. Its full text, apply type, posted date, location, sponsorship lines and any hiring contact shown are saved in a new Job Postings sheet in your Drive folder, and scoring, contacts, resumes and the saved job description all work from that copy. Runs no longer check every day whether postings are still open: when you go to apply and find one closed, say "the Acme job is closed" and it moves to Expired. Together this cuts most LinkedIn visits outside the searches. After a LinkedIn rate limit, jobs with a saved posting can still be scored and get resumes. Also includes the 0.25.1 score fix: new-posting points stay as they were on the day you applied.

0.27.0: gentler on LinkedIn. Requests go one at a time with a 2-second wait after each, so a full search takes 12 to 15 minutes instead of about 7. Before opening a posting on LinkedIn, the plugin looks for it on the company's own job board (Greenhouse, Lever or Ashby) and then with one web search, and uses it only when company, title and place match. That leaves more of the LinkedIn limit for searches, and jobs found that way can be scored even after a rate limit.

0.28.0: every matching job is read. Every job found is saved to your Drive with its full posting, and all of them are scored overnight, from 11 PM to 8 AM, with small daytime batches for what the night missed. The evening starts with openings at the companies in a new Companies of Interest file, taken from their own job boards and sites: first companies that sponsor H-1B and file for green cards, then Canadian employers with positive LMIAs, including the Global Talent Stream (public USCIS, Department of Labor and Government of Canada data), for users who need a permit there. Then come your LinkedIn searches. The analysis follows the same order, on a lighter model; resumes, notes and drafts always use the most capable one. The inbox check and the Network Tracker move to a housekeeping run at 9 AM. The Friday review also covers why applications were rejected: what employers said, and patterns marked as likely. The same title in another city, or in another team, now counts as its own job instead of a repost. Each application you report can also go on your Google Calendar. New settings night_start, night_end, day_batch, housekeeping_time, scoring_model, company_searches_per_run, calendar_log and calendar_log_minutes; deep_score_n is no longer used. If you set up the plugin before, run setup again to add the analysis and housekeeping runs.

0.28.1: openings at companies of interest are looked up in batches of 25 companies and saved after each batch, so a lost Chrome connection costs at most one batch. The step stops after 45 minutes, so the LinkedIn searches always get their turn, and the remaining companies come first the next evening; companies in Canada get the last 10 minutes of it. When many postings are waiting to be saved, the collector pauses instead of losing the ones that no longer fit in the browser. Every LinkedIn operation is now followed by a 2-second wait: the collector enforces it for all its requests, one at a time, and the steps that open, click or scroll LinkedIn pages wait too. The parallel_searches setting is gone.

0.29.0: cover letters get a score out of 100. Before you see a letter, every claim in it is checked against your CV and the job posting, and a claim with no source fails the letter whatever its score. The points: 35 for matching the job's main needs, 25 for proof, 20 for being specific to the company and team, 10 for clear writing, and 10 for length and format. A letter below 85 is revised up to two times using only facts from your CV. You see the score, what would raise it, and any line to confirm before you send it. Say "score my cover letter" to score one you already have.

0.30.0: see which company-site applications are quick and which are long. The Apply type of jobs that reach Top jobs now says `Company site (quick)` for a one-page form without an account (Greenhouse, Lever, Ashby, BambooHR, Teamtailor, Pinpoint) or `Company site (long)` for one with an account or several pages (Workday, iCIMS, Taleo, SuccessFactors, Oracle, UKG, ADP), so you can filter for the one you have time for. A job whose form can't be found stays unmarked. Scores and ranking don't change.

0.31.0: jobs at known H-1B sponsors get their sponsorship points again. Scoring now also reads the counts in your Companies of Interest file, so a company listed there no longer scores as if nothing were known about it. Companies without a public job board, which is most large employers, are now searched on the web by the first analysis run of the night when the evening run has no time left for them, 25 per group a day, and the jobs found are scored the same night.

0.32.0: your priorities decide the ranking. Besides the CV match, the Total score can now give points for visa sponsorship, remote work, a leadership role and being near home, with the weights you choose in Settings (sponsorship_points, remote_points, leadership_points, near_points, near_places), still out of 100. Jobs in Canada get sponsorship points from the employer's Global Talent Stream and other LMIA approvals, and an employer marked as working in both the US and Canada gets a little more. With apply_first set to company site, the top jobs also get the link to the same opening on the employer's own site. Without these settings, scores stay as they were.

0.33.0: fairer scoring of years, and stricter about clearances. New setting experience_tolerance: with 25, a job asking for 10 years no longer loses points when you have 8. A job that requires a security clearance, including one you would have to obtain, is always a dealbreaker when you need visa sponsorship. The same posting listed in several cities now gets the same CV match, and a recruiter that shares its name with an employer no longer gets that employer's sponsorship points.

0.34.0: a simpler job list: Top jobs has ten columns (Job Ref, Company, Title, Total score, Status, Apply type, Job link, Final Resume link, Final CL link, Connection) and All jobs starts with the same ten. Status is one of eight words (Pre-score, Pending, Resume-Ready, Applied, Shortlisted, Rejected, Deal-breaker, Expired), and Apply type says how much work the application is (Resume Only, Resume+CL, Referral, Long, Company site). Jobs whose application takes a cover letter get one, with its score. A Connection column links someone you know at the company. Gmail labels are now Application, Shortlisted and Rejection. A new Progress tab records unfinished work, so the next run picks it up where it stopped. The first run moves an existing sheet to the new layout, after a backup.

0.35.0: every job tab is sorted by Total score, highest first: Top jobs, Applied and Expired always, and All jobs after each scoring run. The date columns are now called Posted Date, Found Date, Applied Date and Last Update Date, and all four are in sight in All jobs. The Analysis Link is filled in the moment an analysis is saved, and a run that finds an analysis without a link adds it.
