# Scheduled tasks

Times are in {{time_zone}}. The order matters: people and jobs in the evening, scoring at night, resumes before dawn, the inbox before the task file. Move them together. Odd minutes keep them off the busy full hour.

Each conversation makes its own tasks, set to wake that same conversation.

| Step key | Name | When | Conversation | Needs Chrome |
|---|---|---|---|---|
| `recruiters` | Job-Crawler: evening recruiter search | 7:02 PM daily (`2 19 * * *`) | Job-Crawler | yes |
| `jobs` | Job-Crawler: nightly job search | 7:35 PM daily (`35 19 * * *`) | Job-Crawler | yes |
| `part1` | Job-Application part 1: score new jobs | 8:38 PM to 4:38 AM, hourly (`38 0-4,20-23 * * *`) | Job-Application | no |
| `postings` | Job-Crawler: early-morning posting reads | 2:50 AM daily (`50 2 * * *`) | Job-Crawler | yes |
| `part2` | Job-Application part 2: get the top jobs ready | 5:08 AM daily (`8 5 * * *`) | Job-Application | only for forms |
| `requests` | Request list: daily update | 5:46 AM daily (`46 5 * * *`) | Prospect-Locator | no |
| `inbox` | Job-Application: inbox check | 6:02 AM daily (`2 6 * * *`) | Job-Application | no |
| `taskfile` | Task file: ready by {{review_time}} | 6:31 AM daily (`31 6 * * *`) | Check-in | no |
| `weekly` | Weekly check-in | Friday 5:12 PM (`12 17 * * 5`) | Check-in | no |

## The start of every prompt
Put this first in each prompt below, with the step key filled in:

> First read `workflow/README.md` in the project's files (its file table wins) and the workflow document it names; they win over this prompt. Read `workflow/runs/<step key>.json`: finish a partial or skipped run first, never the same day twice. A late start still runs. Use only the connectors of {{google_account}}. If I have said to stop or change this, follow that instead.

And this last:

> Write `workflow/runs/<step key>.json` after every batch, and one row in the Activity log of today's task file. Anything needed from me goes in a numbered list. If nothing needs me, don't post.

## The prompts

**recruiters:** "Run the `recruiter-tracker` skill in one clean helper on the best model, because it writes notes in my name. Find {{recruiters_per_evening}} new recruiters, in the order the workflow document gives, two per company at most. LinkedIn people search read-only, one page at a time, no profiles opened, stop at the first refusal or sign-in page. No duplicates; append only. Then, for companies in Top jobs that have no row in the tab Connections, look for people I already know there, 15 companies at most. Finish before the job search."

**jobs:** "Run the `job-crawler` skill without its recruiter step, in one clean helper on the fast model. Start only after the recruiter search has finished. Save each posting as it is read, add rows in batches of about 50, never sort, never write formula columns. Then post me one short message: new jobs, postings saved, postings missing, sheet link."

**part1:** "Run Part 1 of the `job-application` skill: score every job that has a posting and no score, newest first, with up to three helpers on the fast model. Check the best scores against their postings yourself, then sort All jobs. For each job that newly entered the first {{top_n}}, run Part 2. Make Metadata pages for jobs that score {{metadata_min_score}} or more. If nothing waits, end at once."

**postings:** "Run `save-postings` for the jobs the evening could not read, in one clean helper on the fast model, inside LinkedIn's budget, one request at a time. No requests if LinkedIn refused or asked for a sign-in in the last 8 hours, or another run uses Chrome."

**part2:** "Run Part 2 of the `job-application` skill for the first {{top_n}} jobs that still lack something: every missing resume first, then the rest, highest score first, saved after each job. Start no new job in the last hour before the inbox check. Then tell Check-in which jobs are ready, with their Job Refs."

**requests:** "Update the tab Requests in Config from the project's conversations since the last run: new requests, status, what is needed from me, result links. Keep my own edits and my notes. Never act on the requests themselves."

**inbox:** "Run `inbox-status` and `reply-drafts`, then `network-tracker` for new applications. Drafts only, never send. If one email fits two jobs equally, change neither and tell me. Then tell Check-in in one line what changed."

**taskfile:** "Follow 'Morning update' in `daily-tracker/README.md`, in place, for today and the next two days. By {{review_time}} post me one short message: today's file linked, the one or two tasks that matter most, one sentence on how the search is going, and any step that didn't run."

**weekly:** "Run `weekly-search-review` for the week, counted from {{start_date}}, and add which messages and referrals worked. Skip it if this week's review exists. Then make the missing task files for the next seven days, as 'Week ahead' in `daily-tracker/README.md` says. Tell Job-Crawler if too few rated recruiters are left. Post me one short message with the review and what to change."
