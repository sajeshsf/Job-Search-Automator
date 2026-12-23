# Job postings: read once, reuse the copy

Each posting is opened on LinkedIn once. What it says is saved in the user's own Drive, and every later step works from that copy (Sam, 2026-12-23). That keeps the number of LinkedIn requests low, and the text stays readable after the posting is taken down.

## Where
The spreadsheet `Job Postings` in the `Job Search Automator` folder, with one tab, `Postings`, one row per job. It is separate from the master sheet, because full descriptions would make that slow. Create it, with this header row (row 1 frozen, columns A to M), the first time a posting has to be saved:

`Job ID | Saved on | Title | Company | Location | Posted | Apply type | State | Criteria | Work authorization lines | Experience lines | Hiring contact | Description`

- **Description** is the full text as posted. ` ¶ ` stands for a line break: put real line breaks back wherever the text is shown or saved in a Doc. A cell starts with `¶ ` when its text would otherwise look like a formula.
- **State** is `open` or `closed` on the day it was saved. It isn't kept up to date.
- **Hiring contact** is the job poster, when the page shows one: `Name (Title) link`. `None shown <date>` means the signed-in job page was read and had none.

Job ID is the key: never write a second row for a job. Never delete or sort rows.

## Before opening any posting
1. Look for the job in `Postings` by its Job ID (`All jobs` column R, or the number in its job link). If it is there, use that row and don't open LinkedIn.
2. If it isn't, but the job has a JD Doc (`All jobs` U), use the Doc, unless it says it is a summary.
3. Only otherwise read it from LinkedIn, with the collector: `JSA.fetchJDs([ids])` (the scan skill's `references/fast-collector.md`, step 6). It makes one request per posting, inside the request budget. Don't open the job page in a tab for this. Then save the copy (below).

Read only the rows needed: read column A first to find the row numbers, then those rows. Never load the whole tab into the conversation. In a Chrome shortcut, find the Job ID with Ctrl+F (Cmd+F on a Mac), select the row's Description cell and read it from the formula bar.

After a LinkedIn rate limit or with the budget used up, jobs that have a copy can still be scored and get their resumes. Only jobs without one have to wait.

## Saving a copy
The collector keeps each posting it reads in the browser until it is saved, so a run that is cut short loses nothing. `JSA.status()` shows how many are waiting as `postingsToSave`. Save them right after each `fetchJDs`, before scoring:

1. Leave out any Job ID already in column A. Run `JSA.postingRows(0, 25)` for the next 25 as tab-separated rows and put them in the sheet by the clipboard, as `running-in-chrome.md` describes under Paste rows, also in a session with a Sheets connector: retyping full descriptions through a connector is slow and costs a lot of usage. Copy and paste straight after each other, because the user shares the clipboard.
2. Read back columns A, B and G of the pasted rows, and check there are as many rows as postings and that each Job ID is in A.
3. Then run `JSA.postingsSaved()`, which clears the ones just given, and repeat until `postingsToSave` is 0.

If the clipboard doesn't work, write the rows with the connector if there is one. Otherwise leave them waiting in the browser and say so in the Runs notes: the next run saves them.

A posting read some other way (a page the user opened, or a job from outside LinkedIn) is saved as a row too when its full text was read.

## Closed postings
There are no routine checks of whether postings are still open (Sam, 2026-12-23): they used up to about 110 requests a day, and the user sees it when they go to apply. A job is marked closed only when:
- the posting says so the one time it is read (State `closed`), or
- the user reports it ("Acme is closed"), or asks for a check of certain jobs (`JSA.checkOpen`).

How to mark it: the scan skill's `references/sheet-and-notification.md`, under Closed postings.
