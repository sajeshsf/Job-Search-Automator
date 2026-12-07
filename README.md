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


## Quick start: your top 10 jobs every day

1. Install the plugin (above).
2. Connect Google Drive and Google Sheets to Claude, and install the Claude in Chrome extension in the Chrome where you're signed in to LinkedIn.
3. Say "set up my daily job scan" and attach your CV (PDF or Google Drive). Claude asks what roles and locations you want, creates your private tracker sheet, runs a quick test, and schedules the daily scan.

Every day after that, your top 10 matches show up in the `Today` tab of your `Job Search Tracker` sheet, scored against your CV and with people to reach out to. You apply yourself. Nothing is ever submitted for you.

**Heads-up:** LinkedIn's user agreement doesn't allow automated access. The scan reads slowly and never clicks, messages or applies, but you use it at your own risk.

## Skills

| Skill | What it does |
|---|---|
| resume-jd-alignment-review | Scores and critiques a resume against a job description the way a senior recruiter would: overall fit score with sub-scores, section scores, gaps, missing keywords, an ATS format check and questions for you. Diagnosis only; it does not rewrite your resume. |
| tailor-application | Builds a 1 or 2 page resume for one job description from your master resume. A career coach decides what to select and how to reframe it, and a copywriter picks and rephrases your own sentences. It never merges or invents roles or projects. You get a Google Doc and PDF, a before and after score, and a one-page report showing why each line was included and what gaps remain. Cover letter on request. Never submits an application. |
| linkedin-daily-job-scan | Opens your saved LinkedIn searches in your own Chrome (read-only), scores each new posting against your CV with the alignment review's rubric, logs them to a "Job Search Tracker" Google Sheet, refreshes a `Today` tab with the day's top 10, and sends a push notification with the top matches. Built to run as a cloud scheduled task that scans once a day, the first hour after 8 AM that your Chrome is online. For the top 10 it also lists up to 3 people to reach out to (hiring team or recruiters), scored for usefulness, without contacting anyone. Stops if LinkedIn asks you to sign in or verify, and never applies. |
| setup-daily-scan | Gets you from install to a daily top 10: takes your CV, builds LinkedIn searches from the roles and locations you want, creates your private tracker sheet, has you pick your Chrome, runs a test scan and creates the cloud schedule in your time zone. Run it again any time to change your searches. |
| daily-application-pipeline | Takes today's top 10 jobs from the tracker through two stages each: recruiter review, then tailored resume. Writes a one-page report per stage and a ranked daily summary, all saved to `Job Search/<date>/` in Google Drive. You take it from there: review, reach out and apply yourself. |

## How to use

Ask something like "Review my resume against this JD" and attach or paste the job description and your resume.

Then ask "Tailor my resume for this job" with your master resume uploaded or attached from Google Drive. It asks you a few questions about gaps first, then saves the tailored resume (Google Doc and PDF) and a one-page tailoring report to `Job Search/<Company> - <Role>/` in your Google Drive (needs the Google Drive connector). Ask for a cover letter too if you want one.

To set up the daily LinkedIn scan, say "set up my daily job scan" (see Quick start). To scan once by hand, ask "Run the linkedin-daily-job-scan skill". It needs Claude in Chrome, with you signed in to LinkedIn, and the Google Drive and Google Sheets connectors.

After a scan, attach your master resume and ask "Run the daily application pipeline". It reviews and tailors your resume for the day's top 10 jobs and saves everything to `Job Search/<date>/` in Drive.

Optional: fill in `plugins/job-search-automator/references/profile.md` with your target roles, preferences and dealbreakers so every skill can use them.

## LinkedIn daily scan: change your filters and schedule

**Filters.** Your searches live in a private `Settings` tab in your `Job Search Tracker` Google Sheet, not in the plugin. That keeps your settings out of any public repo, lets cloud scheduled runs read them, and means plugin updates won't overwrite them. The setup-daily-scan skill creates the tab and asks for your searches. The layout is in `plugins/job-search-automator/config/settings.example.csv`.

- To add or change a search, run it on LinkedIn with the filters you want, copy the URL from the address bar, and add or edit a `search` row in the Settings tab (a short name in Value, the URL in URL). The skill uses each URL exactly as written. Delete a row to drop a search.
- Your master CV is not typed into the tab. Attach it in the chat (upload a PDF or attach it from Google Drive). An uploaded file is saved to `Job Search/Master CV/` in your Drive. Either way, its Drive link is stored as `cv_drive_link` and the file is fetched fresh on every run. Attaching a new CV replaces the old one.
- `browser_device_id` is the Chrome the scheduled scan may use. The skill asks you to pick one the first time.
- `max_jobs_per_search` (default 25), `sheet_tab` and `top_n` (default 10: how many top matches get contacts, appear in the notification and go through the daily pipeline) are optional.

**Schedule.** The setup-daily-scan skill creates the schedule for you. It's a cloud scheduled task that drives your own Chrome through the Claude in Chrome extension, so you don't need the desktop app. The task fires every hour from 8 AM to 8 PM in your time zone. The first time it finds your Chrome online, it runs the scan. Every later run that day sees the result in the tracker's `Runs` tab and stops at once. If your Chrome was never online, the 8 PM run tells you.

A cloud scheduled task loads the plugin from a GitHub repository your Claude account can read. So fork this repository (one click on GitHub), connect GitHub to Claude, and pick your fork when the schedule is created. To change the hours later, edit the task at [claude.ai/code/routines](https://claude.ai/code/routines) or run setup again. Scans only happen while Chrome is open with the extension connected and you're signed in to LinkedIn. See [Automate work with scheduled tasks](https://code.claude.com/docs/en/routines).

## Roadmap

- Application tracker in Google Sheets
- Gmail sweep for recruiter replies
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
