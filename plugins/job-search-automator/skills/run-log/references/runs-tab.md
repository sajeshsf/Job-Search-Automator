# The Runs tab

The history: one row per run that did something. What is unfinished is in `Progress` (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`).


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
The collector moves all the searches forward together, one request at a time with 2 seconds after each : about 3 seconds per 10 cards, so a full budget of 250 requests (2,500 cards) takes 12 to 15 minutes. Only the first run of a new search reads its whole period; after that a run asks for jobs posted since the last one.

Each part saves its work before the next one starts: the search lists every new job in the sheet, the postings go to the `Job Postings` sheet, and the scoring works from those two. If a run is cut short, its row in the `Progress` tab says what is left, and the next one carries on from the sheet. To shorten the evening run, lower `max_linkedin_requests` or `min_cards_per_day` in Settings.
