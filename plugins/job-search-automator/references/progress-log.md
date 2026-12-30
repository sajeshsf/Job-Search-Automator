# Progress log: picking up unfinished work

Work can stop half way: a usage limit, a closed laptop, a dropped browser, a sign-in page, a few days away. The `Progress` tab of the master sheet says at any moment what is unfinished and where to go on, so any later run, in any session or tool, picks it up without asking the user (Sam, 2026-12-30). `Runs` stays the history of what each run did; `Progress` is about what is left.

## The tab
One row per piece of work, header in row 1:

| Column | Header | Value |
|---|---|---|
| A | Started | `YYYY-MM-DD HH:MM`, user's local time |
| B | Work | What it is, always in the same words: `Companies`, `Search`, `Postings`, `Scoring`, `Contacts`, `Resumes`, `Cover letters`, `Inbox`, `Network`, `Weekly review`, `Sheet update`, or the name of a one-off task |
| C | State | `In progress`, `Unfinished`, `Waiting for you` or `Done` |
| D | Done so far | Numbers and the last item finished, such as `40 of 120 scored, saved up to row 812` |
| E | Left to do | What remains, such as `80 jobs with Status Pre-score and a saved posting` |
| F | Pick up here | The exact next step, for someone who knows nothing about this run: the skill and step, the tab or file with the list, and what not to repeat |
| G | Updated | `YYYY-MM-DD HH:MM` |

Never put personal details, message texts or anything secret in it. Create the tab with this header when it is missing.

## Every run
1. **At the start,** read the rows whose State isn't `Done`.
   - `In progress` and updated less than 45 minutes ago: another run is working on it. Leave that work alone.
   - `In progress` and older: that run was cut off. Check what the sheet and Drive really hold (saved rows count, not the log), set the row right, and go on from there if this run does that kind of work.
   - `Unfinished`: when this run does that kind of work, do it **before** new work of the same kind, oldest first. Update the same row; don't start a second one.
   - `Waiting for you`: check whether the user has done it. If not, name it once in the final message.
2. **Before each piece of work,** add its row with State `In progress`, or take over the unfinished one.
3. **After every saved batch** (each batch of scores, each resume, each group of companies, each block of postings), update D, E and G, and F when the next step changed. Save the work first, then the log, so the log never claims more than is saved.
4. **When it ends:** `Done` when nothing is left. When something is, `Unfinished`, or `Waiting for you` when only the user can go on (sign in, open Chrome, answer a question), with F telling what to do.

One row is enough for work that repeats: a night's scoring is one `Scoring` row that each hourly run updates, not eight.

If the usage limit may stop the run at any moment, the row must be right without a last word: that is why it is updated after every batch and not at the end.

## After some days away
Old work can be out of date. Before picking up a row last updated more than 3 days ago:
- **Search:** don't resume it; a new search reads everything posted since the last saved sweep.
- **Postings and Scoring:** go on, new jobs first (`job-postings.md`).
- **Contacts, Resumes, Cover letters:** only for jobs still in the first rows of `Top jobs`; the rest is no longer needed.
- **Inbox:** the next sweep starts from the last `Inbox` row in `Runs`, however long ago.
- **Weekly review:** write the missed week only if it is the latest one.
Set a row that is no longer needed to `Done` with `Not needed any more: <reason>` in D.

## Keeping it short
Once a week, with the Archive step, delete `Done` rows last updated more than 30 days ago. Never delete a row in another State.

In a Chrome shortcut, write the row through the page (`running-in-chrome.md`). If the log can't be written, go on with the work: the log helps the work, never the other way round.
