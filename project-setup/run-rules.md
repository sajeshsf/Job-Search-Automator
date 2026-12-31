# Rules for every run and conversation

The workflow document is the truth: {{workflow_document}}. Read it at the start of a run. Where an older prompt, file or note differs, the document wins. Prospect-Locator keeps this file and the document.

## The sheets
| File | Link | Tabs |
|---|---|---|
| Jobs | {{jobs_sheet}} | `Top jobs`, `Applied`, `Expired`, `All jobs`, `Sponsors`, `Scoring` |
| Networking | {{networking_sheet}} | `People at companies`, `Recruiters`, `Connections`, `How it is rated`, `Summary` |
| Config | {{config_sheet}} | `Settings`, `Requests`, `Requests summary`, `Runs`, `Progress`, `Weekly`, `Postings` |
| Companies of Interest | {{companies_sheet}} | `Companies` |

Never make a fifth sheet. Write to `All jobs`, never to the tabs that show parts of it. Find a row by its Job link right before writing. Only the scoring run sorts.

`Requests` has the columns No., Request, Status, Needed from you, Asked, Result, Where it stands, Last update, Conversation, Area, Your notes. Status is one of Waiting on you, In progress, Planned, Ongoing, Done, Not doing.

## Who owns what
| Conversation | Steps |
|---|---|
| Job-Crawler | `recruiters`, `jobs`, `postings` |
| Job-Application | `part1`, `part2`, `inbox`, and "I applied" |
| Check-in | `taskfile`, `weekly` |
| Prospect-Locator | `requests`, and whatever the user shares |
| Development | the plugin, the sheets' structure, scripts |

When the user pauses a workflow, write it here with the date. Nobody restarts it or does its steps elsewhere until the user says so.

## Log every activity
After each finished piece of work, add one row to the tab `Activity log` of that day's task file (`workflow/days.json` has the ids): Time, Who (the user or Claude), Workflow, What was done (one plain sentence with numbers), Link, Minutes. No file for that day yet: write the row as a JSON line to `workflow/pending-log-<step key>.jsonl`, and Check-in adds it later. For one job, also add a line to its Metadata page.

## Run records and missed runs
Each step has its own file, `workflow/runs/<step key>.json`, written only by its owner: `{"last_ok": "<time>", "covers": "<YYYY-MM-DD>", "status": "ok|partial|waiting", "left": "<what is not done, in words>"}`.
- Read it at the start. Do what is left first, then today's, as one run. Never the same day twice.
- Save after every batch, so a stop loses one batch at most.
- No Chrome: write `waiting`, try again every 90 minutes until noon, and tell the user once.
- The morning task file run reads all records and tells the owner of each step that is missing or partial.

## One clean helper per run
A long conversation reads itself again at every step, and that costs more than the work. So each scheduled search, scoring and resume run is done by one helper agent that starts blank and gets the steps and the files to read. It reports in 10 lines at most. Searching and scoring use the fast model. Everything written in the user's name uses the best one.

## Limits
Never submit an application, send a message, connect or follow. Emails are drafts only. LinkedIn: one request at a time, 2 seconds after each, inside the collector's budget, stop at the first refusal, and only one run in Chrome at a time. Facts come only from the master CV and what the user confirmed.
