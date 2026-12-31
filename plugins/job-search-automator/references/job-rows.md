# Rows in All jobs: writing, adding, closing

For any skill that writes to the `All jobs` tab. Which field belongs to which skill is in `job-record.md`.

## Before every write
- Look each column up by its header name in row 1. If E1 isn't `Status`, the sheet has an older layout: write nothing, and say that the `tracker-sheet` skill has to update it first.
- Find the row by Job ID or Job link right before writing, never by a row number read earlier: the tab is re-sorted, and the user may be editing it. Re-read the cells you are about to change.
- Never write `Total score` or `Score breakdown`: formulas fill those columns, and one value in them breaks the whole column.
- `Top jobs`, `Applied` and `Expired` are read-only views of `All jobs`. Never write there.
- Read the rows back afterwards and fix any value that landed in the wrong cell.

## Writing safely
The user often keeps a filter on this tab. Write with the values API (`update_values`, `batch_clear_values`) or `updateCells`, never with `copyPaste`, `cutPaste` or `repeatCell`, which skip rows a filter hides and so land on the wrong job. Never set a filter or sort with `sortSpecs`: it sorts at once. **Keep the filter over every row:** after adding rows, if the tab has a basic filter that ends above the last filled row, set it again (`setBasicFilter`) with the same `criteria`, the same columns and no `endRowIndex`, and leave `sortSpecs` out. Otherwise the user's sorting and filtering miss the newest jobs. Without a connector, leave the filter and note it in the Runs row. Don't add a filter where there is none. Find the next free row by reading column G (Job link) for the last filled row; don't use the values append call, because the D and AM formulas make it write after the last grid row. Write dates as `YYYY-MM-DD` text.
- Never reorder rows: only `rank-jobs` sorts, at the end of its run. Only `tracker-sheet` removes rows, when it archives.

## Adding a job
Check first that it isn't there yet: not its Job ID, not its Job link, not its repost key among rows found in the last 30 days, and not its Job ID in this year's archive sheet (`Job Search Archive <YYYY>`). Then fill:
- **From a search or a job board:** Status `Pre-score`, Score type `Quick`, Company, Title, Location, Job link, Job ID, Source search, Posted Date, Found Date (when the run started, `YYYY-MM-DD HH:MM`, the user's local time) and the quick score in Estimate. `Title not a match` in Gaps when the title is clearly another field. Everything else stays blank.
- **An application made elsewhere:** Status `Applied`, Score type `Manual`, Source search `Manual` or `Email`, Company, Title, a link (else the careers page), Found Date now, Applied Date, and Next follow-up 7 days later. Give it a Job Ref, `DDMMYYYYHHMMxx_`, from this run's start time in the user's time zone, with rank `00` for `xx`.

## Posted date
LinkedIn shows relative times. Convert to a calendar date in the user's local time zone, counting back from the run date:
- minutes or hours ago → the run date
- `N days ago` → run date minus N days
- `N weeks ago` → run date minus 7×N days
- `N months ago` → run date minus 30×N days
- "Reposted N … ago" → the same rule, applied to the repost time
If the job page shows an exact date, use it instead. Store as `YYYY-MM-DD`.

## Repost key
A reposted job gets a new Job ID, so also match on company, title and place:
- **Company**: lowercase; drop trailing `inc`, `inc.`, `llc`, `ltd`, `limited`, `corp`, `corporation`, `co`, `gmbh`, `plc`; drop punctuation; collapse spaces.
- **Title**: lowercase; replace everything except letters, digits, `+` and `#` with a space; drop the words `remote`, `hybrid`, `onsite` and `on-site`; collapse spaces. Keep the part after a dash and in parentheses: `Engineering Manager - Firmware` and `Engineering Manager - Web` are different jobs.
- **Place**: the location as listed, the same way (without dropping words). The same title in another city is another job (Sam, 2026-12-23: only exact duplicates may be skipped).
- Key = `<company>|<title>|<place>`. For example, `Acme, Inc.` + `Head of Firmware (Remote)` + `Austin, TX` → `acme|head of firmware|austin tx`.

Two listings with the same key are the same role. The key is only compared with `All jobs` rows found in the last 30 days, so a role that reopens later is read and scored again.

## Closing a job
No run checks routinely whether postings are still open. A job is marked closed when its State is `closed` the one time its posting is read, when the user reports it, or when the user asks for a check of certain jobs with `JSA.checkOpen` (the collector of `save-postings`). Write to `All jobs` only:
- **An open job:** re-read its row, then set Was to its Status, Status to `Expired`, Expired on to today and Reason to why (`No longer accepting applications`, or `Posting removed` when it is gone). It drops out of `Top jobs` by itself.
- **An applied job:** keep its Status (a closed posting is not a rejection) and set Posting to `Closed <date>`, Expired on to today, Reason to `Posting closed` and Was to its Status.
- **A check that gives `unknown`:** change nothing.

Whichever of these it is, add a `Status:` line (or `Posting closed.`) to the job's Activity log when it has a Metadata page, as `job-record.md` says.

When a posting is read or checked and is open, set Checked to today.

**A job the user doesn't want** (they say so, or they set `Expired` themselves): Status `Expired`, Was its earlier Status, Expired on today, Reason `Not interested` or their word (`Withdrawn`, `Duplicate of <Job ID or Job Ref>`).
