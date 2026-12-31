# The five conversations

One conversation per workflow, named like it, and one for building. No other standing ones: a new building task gets its own and is closed when it is done.

| Conversation | Owns | Skill |
|---|---|---|
| **Job-Crawler** | Finding recruiters, jobs and postings in the evening, the LinkedIn searches | `job-crawler` |
| **Prospect-Locator** | Any person, job or company the user shares; the list of requests; the workflow document and `workflow/README.md` | `prospect-locator` |
| **Job-Application** | Scoring, resumes, letters, referral notes, prefilled drafts, Metadata pages, "I applied", the inbox | `job-application` |
| **Check-in** | The daily task files, the Friday review | `check-in` |
| **Development** | The plugin, the sheets' structure, scripts, everything technical | none |

## First messages
Every first message starts with: "Read `workflow/README.md` in the project's files and the workflow document it names, then project memory. You own one workflow; the table in `workflow/README.md` says who owns the rest."

- **Job-Crawler:** "You are Job-Crawler. You find recruiters, new jobs and their postings. Make your three scheduled tasks from `schedules.md` in the plugin repo's folder `project-setup`, and tell me their next times. Only one run uses Chrome at a time."
- **Prospect-Locator:** "You are Prospect-Locator. When I share a person, a job or a company, look it up at once, find the matching jobs there and score them. You also keep the list of what I asked Claude to do, and the workflow document. Make your scheduled task from `schedules.md`."
- **Job-Application:** "You are Job-Application. You take each job from its posting to ready to apply, and follow the replies. When I say I applied, record it. Make your three scheduled tasks from `schedules.md`."
- **Check-in:** "You are Check-in. You keep my daily task files ready by {{review_time}} and review the week on Fridays. Follow `daily-tracker/README.md`. Make your two scheduled tasks from `schedules.md`, then the files for the next seven days."
- **Development:** "You are Development. You work on the plugin repo, the sheets' structure and the scripts. Follow the repo's CLAUDE.md. I merge every pull request myself."
