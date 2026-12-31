# Job postings: read once, reuse the copy

Every job whose title matches is read in full (Sam, 2026-12-23: "You have to read all the jobs, its a non negotiable"), and each posting is read once. What it says is saved in the user's own Drive, and every later step works from that copy (Sam, 2026-12-23). That keeps the number of LinkedIn requests low, and the text stays readable after the posting is taken down.

## Where
The tab `Postings` of the spreadsheet `Config` (the separate file `Job Postings` before v0.38, see `files.md`), one row per job. It isn't in `Jobs`, because full descriptions would make that slow and too large to export. Create it, with this header row (row 1 frozen, columns A to M), the first time a posting has to be saved:

`Job ID | Saved on | Title | Company | Location | Posted | Apply type | State | Criteria | Work authorization lines | Experience lines | Hiring contact | Description`

- **Description** is the full text as posted. ` ¶ ` stands for a line break: put real line breaks back wherever the text is shown or saved in a Doc. A cell starts with `¶ ` when its text would otherwise look like a formula.
- **Criteria** starts with `Read from: <link>` when the text came from anywhere but LinkedIn.
- **State** is `open` or `closed` on the day it was saved. It isn't kept up to date.
- **Hiring contact** is the job poster, when the LinkedIn page shows one: `Name (Title) link`. Empty for a posting read elsewhere. `None shown <date>` means the signed-in job page was read and had none.

Job ID is the key: never write a second row for a job. A job found outside LinkedIn has an ID such as `greenhouse/acme/12345`. Never delete or sort rows.

## Which jobs are read, and in what order
**Every** `Pre-score` job in `All jobs` with a blank Gaps (M) is read, however many there are. There is no count to stop at. Only two kinds are left out: a title that is clearly another field (the search marks those `Title not a match` in M; clearing that cell puts the job back) and an exact repost (same company, title and place). A company, a place or missing sponsorship is never a reason to skip reading.

**Reading order** (Sam, 2026-12-23). It decides only which job is read first. It never changes a score:
1. New jobs (found in the last 3 days) before older ones that are still waiting.
2. Within each, the same order as the searches: jobs at group 1 of `Companies of Interest` (H-1B and green card sponsors, and companies the user added), then jobs in Canada at group 2 (Canadian employers with LMIAs), then all others.
3. Within those: the order of the `search` rows in Settings, matched to Source search (P); an unknown source comes last. Then the highest Estimate (AL), then the newer posting.

## Before opening any posting
1. Look for the job in `Postings` by its Job ID (`All jobs` column V, or the number in its job link). If it is there, use that row and don't open LinkedIn.
2. If it isn't, but the job has a JD Doc (`All jobs` X), use the Doc, unless it says it is a summary.
3. If neither, the `save-postings` skill finds it: run it when it is there. Without it, use a posting the user pastes, or the company's own page. Then save the copy (below). Don't open the LinkedIn job page for this.

Read only the rows needed: read column A first to find the row numbers, then those rows. Never load the whole tab into the conversation, and never export the file: with some thousands of postings it is over Google's export limit (seen 2026-12-30 with 6,245 rows). A script that needs many texts reads them in row ranges. In a Chrome shortcut, find the Job ID with Ctrl+F (Cmd+F on a Mac), select the row's Description cell and read it from the formula bar.

After a LinkedIn rate limit or with the budget used up, jobs that have a copy, or whose posting is on the company's site or job board, can still be scored and get their resumes. Only the others have to wait.

## Saving a copy
The collector keeps each posting it reads in the browser until it is saved, so a run that is cut short loses nothing. `JSA.status()` shows how many are waiting as `postingsToSave`. The browser has room for about 200: past that the collector pauses, `JSA.wait()` returns at once and `paused` says so. Save the waiting postings and it goes on by itself; don't reload the tab before that. Every job is saved to the user's Drive as it is found (Sam, 2026-12-23), so save them right after each `fetchBoards`, and during a long `openings`, `fetchBoards` or `fetchJDs` whenever 50 or more are waiting, never only at the end of the run:

1. Leave out any Job ID already in column A. Run `JSA.postingRows(0, 25)` for the next 25 as tab-separated rows and put them in the sheet by the clipboard (check in the Name Box that the jump to the first empty cell worked before pasting), also in a session with a Sheets connector: retyping full descriptions through a connector is slow and costs a lot of usage. Copy and paste straight after each other, because the user shares the clipboard.
2. Read back columns A, B and G of the pasted rows, and check there are as many rows as postings and that each Job ID is in A.
3. Then run `JSA.postingsSaved()`, which clears the ones just given (to only look at what is waiting, use `JSA.postingsWaiting()`: a row from `postingRows()` counts as given), and repeat until `postingsToSave` is 0.

**Without the clipboard** (a Claude Code session with the Drive and Sheets connectors; done with 104 postings on 2026-12-23):
1. Show the rows in the page: `JSA.show(JSA.postingRows(0, 35).replace(/\t/g, '~|'), 60000)`, then `get_page_text` with a limit of 240000 characters, so the result is saved to a file instead of the conversation. Go on with `postingRows(35, 35)` and so on. Use fewer rows if a page comes back cut off.
2. With a script, split the files on line breaks and `~|`, check for 13 columns in every row and no repeated Job ID, leave out Job IDs already in column A, and write a CSV with the header row.
3. Upload the CSV with the Drive connector, which turns it into a spreadsheet. Copy its tab into the file that holds `Postings`; if there is no such tab yet, name the copy `Postings` and freeze row 1. Otherwise add rows there if it is short of them, copy the new rows with `copyPaste` (`PASTE_VALUES`) to the first empty row of `Postings`, then delete the copied tab and move the upload to the trash. Never replace the sheet with the upload: other runs add rows to it.
4. Read back columns A, B and G, and compare the description lengths with the CSV. Then run `JSA.postingsSaved()`.

If neither way works, leave them waiting in the browser and say so in the Runs notes: the next run saves them.

A posting read some other way (a page the user opened, or a job from outside LinkedIn) is saved as a row too when its full text was read.
