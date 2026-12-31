# Job Search Automator

36 small skills for running a more targeted job search with Claude Code and Google Antigravity, sharing one set of skills, references, and Google Drive files. Use one on its own in a chat, or combine them into a search that runs every day.

## Install

### Claude Code

```
/plugin marketplace add sajeshsf/job-search-automator
/plugin install job-search-automator@sajeshsf-plugins
```

Or install in one step (Claude Code 2.1.275 or later):

```
/plugin install job-search-automator --marketplace sajeshsf/job-search-automator
```

That installs all 36 skills. If you want only some of them, take a pack from the [latest release](https://github.com/sajeshsf/job-search-automator/releases/latest) instead (from v0.36.0 on): each `-pack.zip` holds one pack, and you unzip it into `~/.claude/skills/`. `all-skills.zip` holds one zip per skill, to upload one at a time in the Claude app under your skills settings.

### Google Antigravity

Clone this repository (its `.agents/plugins.json` auto-registers `plugins/job-search-automator` when opened as a workspace), or link/copy `plugins/job-search-automator` into `~/.gemini/config/plugins/job-search-automator`.

Recommended Antigravity plugins (reuses your existing Google sign-in and Chrome profile):
- **Google Workspace:** `gdrive`, `gsheets`, `gdocs`, `gmail` (and optional `gcalendar` if `calendar_log` is `on`).
- **LinkedIn scans & USCIS H-1B lookup:** `chrome-devtools-plugin` with Chrome remote debugging enabled at `chrome://inspect/#remote-debugging`.

Both Claude Code and Antigravity reuse the same 36 skills and the exact same `Job Search Automator/` Google Drive layout (`Jobs`, `Networking`, `Companies of Interest`, `Config`, or pre-v0.38 sheets), with no data migration required. See [`plugins/job-search-automator/references/running-in-antigravity.md`](plugins/job-search-automator/references/running-in-antigravity.md) and [`plugins/job-search-automator/scripts/README.md`](plugins/job-search-automator/scripts/README.md).

## Two ways to use it

- **In a chat, nothing to set up.** Attach your CV, paste a job posting and ask: "How well does my resume match this job?", "Tailor my resume for this job", "Write a cover letter for this role", "Which of these three jobs should I apply to first?". Every skill can work this way or tells you what it needs.
- **As a daily search.** A Google Sheet in your own Drive holds your jobs, and scheduled runs fill it. The rest of this page is about that.

## Quick start: your ranked jobs and resumes every day

1. Install the plugin (above).
2. Install the Claude in Chrome extension in the Chrome where you're signed in to LinkedIn and Google.
3. Say "set up my job search", attach your CV (PDF or Google Drive), and answer one short list of questions (what you want done for you, and where and how you want to work). That's the only time you're asked anything. Claude picks the skills for each run, creates your `Job Search Automator` folder in Drive, runs a quick test, makes sample tailored resumes, and schedules the runs. LinkedIn search is off for new users unless you turn it on, because LinkedIn doesn't allow automated access.

With everything switched on, the autopilot searches every evening in your own Chrome, and overnight it analyzes what it found:
- **Companies of interest:** first it looks for openings on the job boards and sites of the companies in your `Companies of Interest` file, which you can edit. If you need visa sponsorship, it fills that file with companies that sponsor H-1B and file for green cards. If you want to work in Canada and need a permit, it adds Canadian employers with positive LMIAs, including the Global Talent Stream, and looks at them second.
- **LinkedIn search, if you turned it on:** runs all your LinkedIn searches together, up to about 1,000 jobs each, asking LinkedIn only for jobs posted since the last run, and lists every new job in the All jobs tab of your one master sheet. Old card-only, closed and rejected rows move to a yearly archive sheet each week, so the sheet stays fast.
- **Every job read:** the full posting of every job whose title fits is saved to your Drive as it is found. Only titles from another field and exact reposts are skipped.
- **Night analysis:** from 11 PM to 8 AM, while you sleep, it reads and scores all of them against your CV, in the same order as the searches: your companies of interest first, then your LinkedIn searches, and new jobs before older ones. What the night misses is done in the day, 25 jobs every 2 hours. A lighter Claude model does the scoring, and the most capable one writes everything in your name. Most of your Claude usage stays free during the day. The Top jobs tab is a live view of the best 25 open jobs, ranked by fit with a few bonus points for fresh postings and jobs that are quick to apply to (and, if you need a visa, 10 points when the posting says it sponsors, or 6 or 3 when the company has recent H-1B approvals in the public USCIS data). Every job with a resume ready, and every job you asked a referral for, also stays in the list until you apply, even past 25. Jobs you haven't applied to yet stay in the list on later days, so you don't miss a good one. Each job in the list gets a Job Ref such as `08122026114303_` (run date, time and rank).
- **Resumes and analysis:** the first 10 jobs in Top jobs are kept ready to apply to. As the list moves, any job that enters the first 10 gets its documents, and finished ones stay linked. Every missing resume is made first. A job whose application takes a cover letter also gets one, checked against your CV and scored. Each job gets a tailored resume as a PDF in the MIT CAPD resume format, one full page or two full pages (plus an editable Google Doc you can change by asking in chat), a saved copy of the job description for interview prep, then one Metadata page with the scores, a recruiter analysis, the checks of the resume and the cover letter, and a log of everything done on that job, all in the folder for the day it joined the list (inside that week's folder), named with its Job Ref. Very similar jobs at the same company share one resume, so an employer never gets two different versions from you, and a new job at a company you already applied to reuses the resume you sent. Jobs further down the list get none of these, unless they share a resume with one of the first 10.
- **Other openings:** the search also looks up other recent openings at the companies at the top of your list.
- **Contacts:** for each of the first 10 jobs, finds up to 3 people to reach out to (the hiring manager, the team's leader, the recruiter) on LinkedIn and public web pages, with where each was found. If one of your own LinkedIn connections works there, their profile link goes in the Connection column, so you can ask for a referral. A Connections tab keeps who you know at which company, and every open job there gets Apply type `Referral`. The note asking for it always carries the job link and the Drive link of your resume for that job. Say "I asked Priya for a referral": your friend gets the whole next day to answer, and then it's suggested to you to apply on your own. It never messages, connects with or follows anyone.
- **Inbox:** every morning at 9, checks Gmail for replies to jobs you applied to, moves each one's Status forward in All jobs (Applied, Shortlisted when the employer comes back to you, Rejected) with a one-line summary and the email link, labels the emails `Application`, `Shortlisted` and `Rejection` in Gmail so you can review each kind together, and saves reply drafts for interview requests and recruiters. It never sends an email.
- **Networking:** in the same morning run, and when you report an application, for each company you newly applied to, adds 3 people to your Networking sheet, leaders first, each with a connection note to paste. You send them. It never contacts anyone.
- **Saved postings:** each posting is read once, on the company's job board, LinkedIn or the web, and its full text is saved in your own Config sheet. Scoring, contacts and resumes work from that copy, which keeps LinkedIn requests low and lets you read a posting after it is taken down.
- **Picking up again:** the Progress tab says what is finished, what is left and where to go on. If a run is cut off, or you're away for some days, the next run carries on from there.
- **Closed jobs:** if a posting turns out to be closed when you go to apply, say "the Acme job is closed". It moves to the Expired tab, and the next job moves up.
- **Fridays:** a review Doc that opens with a verdict on your search strategy (On track, Adjust or Realign) and why, then covers missing skills, why applications were rejected (what employers said, and patterns marked as likely), market trends for your role (demand, skills, sponsorship, remote work) and how to change your searches.
- **You:** open Top jobs, review each resume and job, and apply yourself. Then tell Claude "I applied to Acme": it records the application (also in your Google Calendar, if you turn that on), adds people to your Networking sheet, and makes the resume for the job that moves into your first 10. Or set the job's Status yourself to `Applied` in All jobs and it moves to the Applied tab at once (or `Expired` to drop it for good). Top jobs, Applied and Expired are read-only views of All jobs, so a job is never in two places. Nothing is ever submitted for you.

```
Job Search Automator/
  Jobs                     your job list, with these tabs:
                             All jobs: every job seen, one row each. The ten columns of
                                       Top jobs, then Location, Strengths, Gaps, Missing
                                       keywords, Notes, Source search, Posted Date, Found Date,
                                       Metadata Link, Final Resume Fit Score, Final CL Fit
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
                             Scoring: what counts how much in the score
  Networking               people at each company you applied to, recruiters, and who you know
  Companies of Interest    employers whose openings are looked up first; edit it any time
  Config                   Settings, Runs (run log), Progress (what is unfinished), Weekly
                             (Friday summaries), Postings (the full text of every posting read)
  Job Search Archive 2026  old rows moved out of All jobs
  Master CV/               your CV, if you uploaded it as a file
  2026-W50 (Dec 7-13)/     one folder per week:
    Weekly job search review – 2026-12-11   the Friday report on skills, market and searches
    2026-12-08/            files for the jobs that joined the list that day:
      08122026114301_Acme - Head of Data.pdf         tailored resume, ready to upload
      08122026114301_Acme - Head of Data             the same resume as an editable Google Doc
      08122026114301_Acme - Head of Data - Cover letter.pdf   when the application takes one
      08122026114301_Acme - Head of Data - Metadata  one page about the job: scores, a log of what happened,
                                                         recruiter analysis, resume and cover letter checks,
                                                         interview questions with answers (Google Doc)
      08122026114301_Acme - Head of Data - JD        the job description as posted, for interview prep
      ...
```

**Status** in the job list is one of eight words: `Pre-score` (found, not read yet), `Pending` (scored, no resume yet), `Resume-Ready`, `Applied`, `Shortlisted` (the employer asked for details, an assessment or an interview), `Rejected`, `Deal-breaker` (something rules you out, such as a required clearance) and `Expired` (closed, a duplicate, or dropped by you).

**Apply type** says how much work the application is: `Resume Only` (a short form or Easy Apply), `Resume+CL` (the same, and it takes a cover letter), `Referral` (a friend or connection of yours works there, so ask first), `Long` (several pages and an account, such as Workday) and `Company site` (the employer's own system, such as Amazon's). Blank means it isn't known yet.

**Heads-up:** LinkedIn's user agreement doesn't allow automated access. The LinkedIn search is off until you turn it on. It reads slowly and never clicks, messages or applies, but you use it at your own risk.

## Skills

Eight packs. Each skill does one thing, works alone, and can be left out. They share only the job itself: its row in your sheet, or what is in the chat.

### Workflows
Whole parts of the search in one step. Each starts the small skills below in the right order.

| Skill | What it does |
|---|---|
| job-crawler | The evening search in one go: recruiters first, then new jobs and their full postings. |
| prospect-locator | Share a person, a job or a company, and it finds the matching jobs there, scores them and tells you who to talk to. |
| job-application | Takes a job from its posting to ready to apply: score, resume, letter, contacts and referral note. Then it follows the replies. You submit. |
| check-in | Tells you what to do today, most valuable first, and what ran. On Fridays it reviews the week. |

### Setup
Set up the search, its sheet and its schedule, and run it.

| Skill | What it does |
|---|---|
| job-search-setup | Asks one set of questions (CV, what to automate, places, work permit, priorities) and sets the rest up: sheet, searches, a short test and the schedule. LinkedIn search stays off unless you turn it on. |
| tracker-sheet | Creates the job tracker in your Google Drive, keeps its columns and formulas right, updates older layouts and archives old rows. |
| run-log | Tells you what ran, what is unfinished and where to go on, so work cut off days ago can be picked up. |
| schedule-runs | Schedules, changes or stops the evening, night, day and morning runs. |
| daily-autopilot | Runs your recipes: the lists of skills for the evening, the night, the morning and after each application. Say "I applied to Acme" and it records it and gets the next job ready. |

### Find
Find jobs that fit, and keep their full postings.

| Skill | What it does |
|---|---|
| build-searches | Builds LinkedIn search links from your CV and the places you want to work. |
| linkedin-search | Reads your LinkedIn searches in your own Chrome, slowly and read-only, and lists every new job. Off until you turn it on. Stops if LinkedIn asks you to sign in or verify. |
| job-board-search | Finds new openings on the job boards and career sites of companies you choose. No LinkedIn. |
| employer-list | Keeps your list of companies to watch. If you need a visa, it adds employers with a public record of sponsoring. |
| sponsor-lookup | Looks up a company's H-1B approvals, green card filings and Canadian LMIAs in public government data. |
| save-postings | Saves the full text of each posting once, from job boards, the web or LinkedIn, so it stays readable after it is taken down. |

### Score
See which jobs fit, and which to apply to first.

| Skill | What it does |
|---|---|
| resume-jd-alignment-review | Scores and critiques one resume against one job the way a senior recruiter would. It does not rewrite your resume. |
| check-dealbreakers | Checks a posting for what rules you out: visa, clearance, location, your own limits. |
| score-jobs | Reads postings in full and scores each against your CV, with strengths, gaps and missing keywords. One job or thousands. |
| rank-jobs | Orders scored jobs by CV match and your own priorities, such as sponsorship, remote work, leadership or being near home. |
| apply-type | Says what applying takes: a quick form, a cover letter, a long form with an account, or the company's own site. |

### Write
Write honest applications from your own CV.

| Skill | What it does |
|---|---|
| tailor-resume | Writes a one or two page resume for one job from lines of your master CV only. It never invents, merges or upgrades anything. Very similar jobs at one company share one resume. |
| resume-file | Turns resume text into a formatted PDF with full pages and an editable Google Doc. |
| write-cover-letter | Writes a one-page letter for one job, with every claim traced to your CV or the posting. |
| score-cover-letter | Fact-checks a letter and scores it out of 100, with what would raise the score. |
| application-review | Makes one page per job: scores, a log of what happened, a recruiter analysis, and the checks of your resume and cover letter, with likely interview questions. |

### People
Find people to talk to. You send every message yourself.

| Skill | What it does |
|---|---|
| find-contacts | Finds the hiring manager, team leader and recruiter for a job, and anyone you already know there. |
| network-tracker | Lists three people worth knowing at each company you applied to, with a connection note for each. |
| recruiter-tracker | Lists recruiters in your field, rated on how likely they are to help you, with a note for each. |

### Follow-up
Keep track after you apply.

| Skill | What it does |
|---|---|
| log-application | Records what you tell it: applied, closed, not interested, or someone you know there. |
| application-calendar | Adds a private calendar entry for each application. |
| inbox-status | Checks Gmail for news on your applications, updates each job and labels the emails. It never sends or deletes mail. |
| reply-drafts | Drafts replies to interview requests, questions and recruiters, for you to check and send. |

### Review
Learn from the results and adjust.

| Skill | What it does |
|---|---|
| weekly-search-review | Reviews the week: what the scores say, which searches work, whether your strategy is on track, and what to change. |
| rejection-reasons | Shows what employers said when they turned you down, and patterns marked as only likely. |
| market-trends | Reports hiring, skills, visa and remote-work trends for your role, each with a dated source. |
| cv-gaps | Compares your CV with many postings to find missing skills, faint wording and questions to answer. |

## Recipes: choose what each run does

A recipe is a list of skills in your sheet's `Settings` tab, one row per run. Edit the cell to change what happens. An empty value means the run does nothing, and a missing row means everything.

| Setting | When it runs |
|---|---|
| `recipe_evening` | once a day, with your Chrome open |
| `recipe_night` | hourly overnight |
| `recipe_day` | every 2 hours in the day |
| `recipe_housekeeping` | every morning |
| `recipe_applied` | when you say "I applied to Acme" |
| `recipe_weekly` | Fridays |

For example, someone who only wants replies tracked sets `recipe_housekeeping` to `inbox-status; reply-drafts` and leaves the others empty. Setup offers five ready-made sets: resume and letter only, a daily list, a daily list with visa sponsorship, already applying, and people first. They are in [recipes.md](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/job-search-automator/references/recipes.md).

## How to use

Ask something like "Review my resume against this JD" and attach or paste the job description and your resume.

Then ask "Tailor my resume for this job" with your master resume uploaded or attached from Google Drive. It saves the tailored resume as a formatted PDF and an editable Google Doc, in the `Job Search Automator` folder of your Google Drive, or in the chat if Drive isn't connected. Ask for a cover letter too if you want one. It comes with a score out of 100, and "Score my cover letter for this job" works on any letter you have.

Say "write an analysis and a resume review for this job" to get the recruiter analysis, and why each line is on your resume with likely interview questions. With the daily search, both are on the job's Metadata page, and "what happened with the Acme job?" is answered from its log.

To set up the daily search, say "set up my job search" (see Quick start). To search LinkedIn once by hand, ask "Run my LinkedIn searches". It needs Claude in Chrome, with you signed in to LinkedIn, and the Google Drive and Google Sheets connectors.

To make the missing resumes by hand, ask "Make resumes for my top jobs". It works from the master sheet's Top jobs tab.

Optional: fill in `plugins/job-search-automator/references/profile.md` with your target roles, preferences and dealbreakers so every skill can use them.

## Daily search: change your filters and schedule

**Filters.** Your searches live in a private `Settings` tab in your `Config` sheet, not in the plugin. That keeps your settings out of any public repo, and plugin updates won't overwrite them. Setup builds searches from your CV and fills in the tab. The layout is in `plugins/job-search-automator/config/settings.example.csv`.

- To add or change a search, edit a `search` row (a short name in Value, the LinkedIn search URL in URL), or run setup again. Pasted URLs are used exactly as written. Delete a row to drop a search.
- Your master CV isn't typed into the tab. Attach it in the chat (upload a PDF or attach it from Google Drive). An uploaded PDF is copied to `Master CV/`. A Drive link is stored as a link only and never copied. Either way, `cv_drive_link` points to it.
- LinkedIn: `linkedin_search` (`on` or `off`; off for new users).
- Inbox settings: `inbox_sweep` (`on` or `off`, default on), `inbox_lookback_days` (days of mail the first sweep reads, default 30), `inbox_drafts` (`on` or `off`, default on), `inbox_applied_label`, `inbox_shortlisted_label` and `inbox_rejection_label` (the Gmail labels for application confirmations, for emails where the employer comes back to you and for rejections, default `Application`, `Shortlisted` and `Rejection`, or `off`).
- Location: `locations` (places you want to work, separated by `;`), `work_mode` (remote, hybrid, on-site) and `relocation` (no, yes, or yes to named places). Setup asks for these. Searches are built from them, and a job that needs you on-site or hybrid somewhere you ruled out is flagged and kept out of Top jobs.
- Optional settings: `top_n` (best open jobs in the Top jobs tab, default 25; other jobs with a resume ready stay too), `min_cards_per_day` (cards the day's first LinkedIn search reads at the least, going further back than the last run if needed, default 1000; lower it for shorter runs), `max_jobs_per_search` (cards swept per search, default 1000), `max_linkedin_requests` (requests the searches may make in any 6 hours, 10 job cards each, default 250), `night_start` and `night_end` (the hours for the night analysis, default 23:00 and 08:00), `day_batch` (jobs scored in each daytime run, default 25, 0 for none), `housekeeping_time` (inbox and networking, default 09:00), `scoring_model` (the model that scores jobs, default `fast`, the lighter model that passed our test), `parallel_scoring` (batches of jobs scored at the same time, default 3, at most 3), `cv_points` (how much of the 100-point Total score is CV match, default 80), `easy_apply_points` (points for jobs with the apply type `Resume Only`, default 5, 0 for off), `cover_letters` (`on` or `off`, default on: write a letter for the first Top jobs whose application takes one), `experience_tolerance` (how far below the years a posting asks for still counts as meeting it, in percent, default off), `company_searches_per_run` (companies of interest without a public job board searched on the web per evening in each group, default 25), `calendar_log` (`on` or `off`, default off: put reported applications on your calendar) and `calendar_log_minutes` (default 5), `contacts_n` (default 10), `network_tracker` (`on` or `off`, default on), `network_people` (people per company, default 3), `network_companies_per_run` (default 15), `network_note_limit` (characters in a connection note, default 300; use 200 for a free LinkedIn account) and `pipeline_n` (jobs at the top of Top jobs kept ready to apply to, default 10).

**Schedule.** Setup schedules up to four runs, the ones your recipes use: the **evening run** (companies of interest, LinkedIn searches, postings, Friday review; 8 PM unless you choose another time), a short **late read** at 2:30 AM for postings the LinkedIn limit left over, the **analysis**, every hour from 11 PM to 7 AM and every 2 hours from 10 AM to 6 PM, which ends at once when nothing waits, and the **housekeeping** at 9 AM (inbox and networking). The first two run in your own Chrome, so it has to be open then. The other two don't need your computer when they run as Claude scheduled tasks. Otherwise setup gives you Claude in Chrome shortcuts to paste and schedule with the clock icon in the side panel, which is the only step Claude can't do for you; then Chrome has to stay open at night. Marking a job Applied in the sheet doesn't start anything by itself: tell Claude, or the next analysis run catches up. The Friday review runs once a week. Shortcuts you set up in v0.7 or v0.8 name skills that no longer exist: replace them with the new ones. The shortcuts read the plugin's instructions from this public repository, so you don't need a fork. Fork it only if you want to control when updates reach you.

## Repository guide

Every folder has a README that lists what's in it and links to the level below:

- [plugins/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/README.md): the plugins in this marketplace (one, Job Search Automator).
- [plugins/job-search-automator/skills/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/job-search-automator/skills/README.md): one folder per skill, each with its own README listing its `SKILL.md` and reference files.
- [plugins/job-search-automator/references/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/job-search-automator/references/README.md): shared rules every skill follows (the job record, recipes, autopilot, settings, Drive layout, master CV, running in Chrome).
- [plugins/job-search-automator/config/](https://github.com/sajeshsf/job-search-automator/blob/main/plugins/job-search-automator/config/README.md): placeholder settings examples only.
- [project-setup/](https://github.com/sajeshsf/job-search-automator/blob/main/project-setup/README.md): sets up the whole daily search in a new Claude project or account: conversations, schedule, rules and the workflow document, as templates.
- `.claude-plugin/` (marketplace manifest) and `.github/` (validate and auto-release workflows) hold no user-facing docs.

## Roadmap

- The same skills in ChatGPT and Codex, then in the Gemini app and Antigravity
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

0.36.0: 32 small skills instead of 11 large ones, so you can use only the parts you need. They come in seven packs (Setup, Find, Score, Write, People, Follow-up, Review), each skill works on its own in a chat or on your sheet, and the release has a zip per pack and per skill. New recipe settings (recipe_evening, recipe_night, recipe_day, recipe_housekeeping, recipe_applied, recipe_weekly) say which skills each run starts, with five ready-made sets at setup. An existing sheet needs no change: without these rows, every run does what it did. LinkedIn search is now off for new users until they turn it on (linkedin_search), and stays on where searches are already set up. New: check-dealbreakers for one posting, recruiter-tracker for recruiters in your field, and cv-gaps for what your CV misses across many postings. Names that changed: linkedin-daily-job-scan is now linkedin-search, job-board-search, employer-list, sponsor-lookup and save-postings; setup-daily-scan is job-search-setup, tracker-sheet, build-searches and schedule-runs; tailor-application is tailor-resume, resume-file, write-cover-letter and score-cover-letter; daily-application-pipeline is those four and application-review; inbox-sweep is inbox-status and reply-drafts. Chrome shortcuts from v0.7 or v0.8 that name an old skill have to be replaced. Referrals: a new Connections tab lists who you know at which company, every open job there is marked Referral, and Stage and Next follow-up show when you asked and when to stop waiting (one day) and apply yourself.

0.37.0: one Metadata page per job instead of separate Analysis and Resume Review Docs. It opens with the scores of the CV, the tailored resume and the cover letter, then an activity log with dates (resume and letter saved, referral asked, applied, employer replies, status changes), the recruiter analysis as before, the check of the resume (why each line is there, keyword audit, interview questions) and the check of the letter (fact check, points, what would raise it). The skill that changes a job adds the line to its log. The Analysis Link column is now called Metadata Link; the next evening run renames it, and links to older documents keep working. The one-day wait after a referral request now starts only when you say you asked.

0.38.0: four sheets instead of a growing pile: Jobs (every job, with the weights of the score), Networking (people at companies you applied to, recruiters, and who you know), Companies of Interest, and Config (settings, run log, unfinished work, weekly summaries and saved postings). If you already use the plugin, nothing changes until you say "move me to the four sheets": your present files keep working. Saved postings are read in parts, because a sheet with thousands of them can no longer be exported. After you ask someone for a referral, the plugin now gives them one full day to answer before it suggests applying yourself.

0.38.1: smaller modules, easier to use in other AI tools: a skill packaged alone now carries only the rules it names itself and only the settings it uses, about a third less text in all. An automatic check keeps it that way. What is still to be built is listed in BACKLOG.md.

0.39.0: a start date for your job search. Put the day you began in the new setting start_date, and the Friday review tells you which week of your search it is and counts totals from that day. The number is also in a new last column of the Weekly tab. Leave the setting blank and nothing changes. The collector can also list the postings waiting to be saved without marking them as saved.

0.40.0: every note that asks a friend for a referral now carries the Drive link of your resume for that job, and you are told when the file isn't shared so they can open it. The scripts for bulk work outside the browser (scoring batches, company list, resume files, recruiter ratings, daily task sheet) are in the repository under tools/run-scripts, with everything about you kept in your own files. Examples in the skills use made-up people and companies only, and an automatic check looks for personal details.

0.41.0: works in Google Antigravity too, with the same 32 skills, sheets and Drive folders. It adds an install guide, two helper agents (scoring and resumes), a guard that blocks sending email or deleting files, and scripts for resume files, sheet updates and job boards.

0.41.1: a note that asks a friend for a referral now ends with your full name, phone number and email, which referral forms ask for, and you are told where to send it. Set them once in the new setting contact_signature, or they are read from your CV.

0.42.0: four workflow skills that each run a whole part of the search: job-crawler (find recruiters and jobs), prospect-locator (look into a person, job or company you share), job-application (from posting to ready to apply) and check-in (today's tasks and the weekly review). The small skills keep their names, so nothing you scheduled changes. New folder project-setup in the repo: it sets up the whole daily search in a fresh Claude account, and says how your private data moves.
