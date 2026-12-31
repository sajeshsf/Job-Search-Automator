# Job search workflow

Every scheduled run reads this page first and does what it says. To change the workflow, edit this page or tell Claude what to change. The search started on {{start_date}}, and totals are counted from that day.

## Schedule
Searching starts at 7 PM, scoring runs through the night, and the task sheet is ready by {{review_time}}. Times are in {{time_zone}}.

| Time | Step | Workflow | Needs your laptop |
|---|---|---|---|
| 7:02 PM daily | Find recruiters | Job-Crawler | Yes, Chrome open |
| 7:35 PM daily | Find new jobs | Job-Crawler | Yes, Chrome open |
| 8:38 PM to 4:38 AM, hourly | Part 1: read, analyze and score each new job | Job-Application | No |
| 2:50 AM daily | Read the postings the evening search could not finish | Job-Crawler | Yes, Chrome open |
| After each scoring round | Part 2 for every job that entered the top {{top_n}} | Job-Application | Only to fill in forms |
| 5:08 AM daily | Part 2 again, for any top job that still misses something | Job-Application | Only to fill in forms |
| 6:02 AM daily | Check email, update statuses, label mail | Job-Application | No |
| 6:31 AM daily | Finish the day's task sheet | Check-in | No |
| 5:12 PM Friday | Review the week and make next week's task files | Check-in | No |
| When you share something | Look up the person, job or company | Prospect-Locator | Sometimes |
| When you say "I applied" | Calendar event, status, people to contact | Job-Application | No |

## Job-Application
**Part 1, every new job:** add it to the job sheet as Pre-score; save its description; check for deal-breakers; compare it with your CV; give it a Total score out of 100; make its Metadata page if it scores {{metadata_min_score}} or more.

**Part 2, the top {{top_n}}, or on request ("full protocol"):** record the apply type; check whether you know someone there; tailor the resume; write and score a cover letter if one is taken; write the referral note, with the resume's Drive link and your full name, phone number and email at the end; fill in the application as a saved draft where the site allows it; add the job to the task sheet.

**After you apply:** mark it Applied and add it to your calendar; find up to three people there, with a note for each; watch the inbox; follow up after 7 days.

Claude never submits an application and never sends a message.

## Job-Crawler
**Recruiters first,** because messages to people bring more than cold applications. In this order:
1. The person who posted a job in your top {{top_n}}, or who recruits for that team.
2. Technical recruiters at companies with several open jobs that score 50 or more.
3. Recruiters who share a connection, a college or a former employer with you.
4. Recruiters for {{target_roles}} in {{target_places}}.
5. Agency recruiters who place people in your situation ({{work_authorization}}).

**Then jobs:** career sites of your companies of interest, then LinkedIn searches in the order of your priorities: {{priorities}}.

## Prospect-Locator
| You share | What happens first | Then |
|---|---|---|
| A job | It goes into the job sheet and gets Part 1 | Other matching jobs at the same company get Part 1 |
| A person | Their company is looked up and they are saved as a contact there | Matching jobs at that company get Part 1 |
| A company | It is added to Companies of Interest | Matching jobs there get Part 1 |

## Check-in
Every Friday the week is reviewed and the next seven task files are made. All seven get messages to people, the first three get jobs to apply to, because postings close. Every morning the day's file is brought up to date. If you are done early, take tasks from the next day's file.

## Where everything is recorded
| What | Where |
|---|---|
| Your tasks, and all activity of the day | The day's task file |
| Jobs, scores and statuses | Jobs |
| Recruiters, people at companies, your connections | Networking |
| Companies to watch | Companies of Interest |
| Settings, posting texts, run history, your requests | Config |
| One job's description, analysis, scores and steps | The job's Metadata page |
| Employer emails | Gmail labels Application, Shortlisted and Rejection |

## Missed runs and usage limits
A run that misses its time starts at the next chance, and nothing is dropped. After a usage limit it goes on from the last saved batch. Without your laptop it tries every 90 minutes until noon; then the next evening takes over. Two waiting runs of one step become one.

When usage is short, work is done in this order: the day's task file, Part 2, the inbox, Part 1 for new jobs, recruiters, jobs, old jobs without a score, everything else.

## Settings you can change
| Setting | Value |
|---|---|
| Jobs in the top list | {{top_n}} |
| Score from which a job gets its own Metadata page | {{metadata_min_score}} |
| Messages to recruiters per day | {{messages_per_day}} |
| New recruiters to find per evening | {{recruiters_per_evening}} |
| Applications per day | {{applications_per_day}} |
| Days filled ahead with messages | 7 |
| Days filled ahead with applications | 3 |
| Wait for a referral before you apply alone | 1 full day after you ask |
| Follow-up after an application | 7 days |
| People to contact per company you applied to | Up to 3 |
