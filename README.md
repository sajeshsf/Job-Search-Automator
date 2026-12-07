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


## Skills

| Skill | What it does |
|---|---|
| resume-jd-alignment-review | Scores and critiques a resume against a job description the way a senior recruiter would: overall fit score with sub-scores, section scores, gaps, missing keywords, an ATS format check and questions for you. Diagnosis only; it does not rewrite your resume. |
| tailor-application | Builds a 1 or 2 page resume for one job description from your master resume. A career coach decides what to select and how to reframe it, and a copywriter picks and rephrases your own sentences. It never merges or invents roles or projects. You get a Google Doc and PDF, a before and after score, and a one-page report showing why each line was included and what gaps remain. Cover letter on request. Never submits an application. |
| linkedin-daily-job-scan | Opens your saved LinkedIn searches in your own Chrome (read-only), scores each new posting against your CV with the alignment review's rubric, logs them to a "Job Search Tracker" Google Sheet, and sends a push notification with the top matches. Built to run daily as a scheduled task. For the top 10 it also lists up to 3 people to reach out to (hiring team or recruiters), scored for usefulness, without contacting anyone. Stops if LinkedIn asks you to sign in or verify, and never applies. |
| daily-application-pipeline | Takes today's top 10 jobs from the tracker through two stages each: recruiter review, then tailored resume. Writes a one-page report per stage and a ranked daily summary, all saved to `Job Search/<date>/` in Google Drive. You take it from there: review, reach out and apply yourself. |

## How to use

Ask something like "Review my resume against this JD" and attach or paste the job description and your resume.

Then ask "Tailor my resume for this job" with your master resume uploaded or attached from Google Drive. It asks you a few questions about gaps first, then saves the tailored resume (Google Doc and PDF) and a one-page tailoring report to `Job Search/<Company> - <Role>/` in your Google Drive (needs the Google Drive connector). Ask for a cover letter too if you want one.

To scan LinkedIn, set up your config (below), then ask "Run the linkedin-daily-job-scan skill". It needs Claude in Chrome, with you signed in to LinkedIn, and the Google Drive and Google Sheets connectors.

After a scan, attach your master resume and ask "Run the daily application pipeline". It reviews and tailors your resume for the day's top 10 jobs and saves everything to `Job Search/<date>/` in Drive.

Optional: fill in `plugins/job-search-automator/references/profile.md` with your target roles, preferences and dealbreakers so every skill can use them.

## LinkedIn daily scan: change your filters and schedule

**Filters.** Your searches live in your own config file, `~/.job-search-automator/config.json`, not in the plugin. That keeps your settings out of any public repo, and plugin updates won't overwrite your settings. To start, copy `plugins/job-search-automator/config/searches.example.json` to that path, or just run the skill once and it will ask you for the values.

- To add or change a search, run it on LinkedIn with the filters you want, copy the URL from the address bar, and add it to `searches` with a short `name`. The skill uses each URL exactly as written.
- Your master CV is not set in this file. Attach it in the chat (upload a PDF or attach it from Google Drive). An uploaded file is kept as a private copy in `~/.job-search-automator/`, and a Drive file is stored as a link and fetched fresh on every scheduled run. Attaching a new CV replaces the old one.
- `max_jobs_per_search` (default 25), `sheet_name`, `sheet_tab` and `top_n` (default 10: how many top matches get contacts, appear in the notification and go through the daily pipeline) are optional.

**Schedule.** The scan needs your own Chrome, so it runs as a local scheduled task in the Claude desktop app, not in the cloud. In the Code tab, open **Scheduled**, click **New task**, and set:

- Instructions: `Run the linkedin-daily-job-scan skill.`
- Advanced settings: turn on **Only on this computer**, and pick any local folder.
- Trigger: **Daily** at the time you want, such as 8:00 AM. The time is in your computer's time zone.

To change the time later, open the task and edit its trigger. The task only runs while the app is open and your computer is awake, with Chrome open and signed in to LinkedIn. See [Schedule recurring tasks in Claude Code Desktop](https://code.claude.com/docs/en/desktop-scheduled-tasks).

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
