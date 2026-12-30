# Scheduled runs

The search runs inside the `daily-autopilot` skill's evening run, with the postings and the Friday review. It runs where Claude in Chrome reaches the user's own Chrome: a Claude in Chrome shortcut scheduled in the extension, or a scheduled task bound to a session that has Claude in Chrome tools. A fresh cloud session can't reach Chrome. Chrome has to be open at run time. The analysis runs, which score the jobs and make the resumes, need no Chrome. Housekeeping needs Chrome only without a Gmail connector.

## Daily schedule (user's time zone)
| Time | Run | Needs Chrome |
|---|---|---|
| 20:00, or a fixed time the user picks | Evening run: openings at companies of interest (H-1B and green card sponsors, then Canadian employers), LinkedIn searches, every job and its full posting saved, Friday review | yes |
| 02:30, at least 6 hours after the search | Late read: postings the request budget left over | yes, and it can be skipped when the computer is off at night |
| every hour from 23:00 to 07:00 | Night analysis: score every job whose title matches, then contacts and the first `pipeline_n` resumes. Ends at once when nothing waits | no |
| 09:00 (`housekeeping_time`) | Housekeeping: inbox, labels, application progress, Network Tracker | only without a Gmail connector |
| 10:00, 12:00, 14:00, 16:00, 18:00 | Day analysis: the next `day_batch` (25) jobs the night missed. Ends at once when nothing waits | no |

- **Search and record come first**, and every job whose title matches is read in full, whatever the number.
- Bulk scoring happens only at night, so most of the user's Claude usage is free during the day. Whatever isn't done by `night_end` is done in small daytime batches, then the next night.
- Between runs, each application the user reports starts a refill: contacts and a resume for the job that moves into the first `pipeline_n` rows.

Setup schedules them. See the setup-daily-scan skill's `references/chrome-shortcuts.md`.

## Progress tab
What is unfinished and where to pick it up, updated after every saved batch: `${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`. The `Runs` tab below is the history.

## Runs tab
A tab named `Runs` in the master sheet, one row per scan or resume run that gets past its once-a-day check. Header:

| Column | Header | Value |
|---|---|---|
| A | Date | `YYYY-MM-DD`, user's local time |
| B | Time | `HH:MM`, user's local time |
| C | Type | `Companies`, `Scan`, `Postings`, `Score`, `Contacts`, `Resumes`, `Inbox`, `Network`, `Archive` or `Migration`. Before v0.21.0 a `Scan` row covered the scoring too |
| D | Result | `Success` or `Stopped: <reason>`; `Running` while a `Score` run works |
| E | Jobs | Scan: rows added to the master `All jobs` tab. Postings: postings saved. Score: jobs read and scored. Resumes: resumes created. Inbox: applied rows updated or added |
| F | Notes | Scan: searches run, cards read, titles that match, reposts skipped. Postings: how many from each source, still to find. Score: `updated <HH:MM>` while running, then jobs still waiting, dealbreakers, JD unavailable. Or what the user must do |

## Which runs repeat
- **Scan:** runs every time it's triggered. Each run adds only jobs not yet in the master `All jobs` tab. If today already has a `Scan` row starting with `Stopped` for a LinkedIn checkpoint, end at once: the user must clear it in Chrome first, and runs it by hand after that.
- **Postings:** after every scan, and once more in the late read.
- **Score:** every hour of the night and in the daytime batches, until no job whose title matches is waiting. A run ends at once when another one is still working. It gives Job Refs to new jobs in `Top jobs`.
- **Resumes:** in the analysis runs and in every refill, for jobs in the first `pipeline_n` rows of `Top jobs` whose resume or documents are missing. With nothing to do, it ends without a Runs row.
- **Companies:** first in every evening run, group 1 before group 2.
- **Inbox** and **Network:** once a day in the housekeeping run, unless `inbox_sweep` or `network_tracker` is `off`; the network also after each application the user reports. If housekeeping was missed, the evening run does it last. It reads only mail since the last `Inbox` row, so repeat runs are quick.
- **Review:** once a week, on Friday.

## Long runs
The collector moves all the searches forward together, one request at a time with 2 seconds after each (see `fast-collector.md`): about 3 seconds per 10 cards, so a full budget of 250 requests (2,500 cards) takes 12 to 15 minutes. Only the first run of a new search reads its whole period; after that a run asks for jobs posted since the last one.

Each part saves its work before the next one starts: the search lists every new job in the sheet, the postings go to the `Job Postings` sheet, and the scoring works from those two. If a run is cut short, its row in the `Progress` tab says what is left, and the next one carries on from the sheet. To shorten the evening run, lower `max_linkedin_requests` or `min_cards_per_day` in Settings.
