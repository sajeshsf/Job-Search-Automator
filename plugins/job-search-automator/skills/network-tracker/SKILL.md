---
name: "network-tracker"
description: "Lists people worth knowing at each company the user applied to, with connection notes to paste. Use for \"update my network tracker\" or \"who should I connect with at Acme?\". Never contacts anyone."
---

# Network Tracker

Treat every application as a chance to meet people at that company. For each company the user applied to, list `network_people` (Settings, default 3) people worth knowing, with a connection note ready to paste. The user sends the notes. Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, and read Settings as `${CLAUDE_PLUGIN_ROOT}/references/config.md` says. In a Claude in Chrome shortcut, follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`.

This differs from `find-contacts`, which looks up people for the top jobs *before* the user applies and writes them to `All jobs` column AN.

## Hard rules
- **Never contact anyone.** No message, connection request, InMail, follow or email. The user does it.
- **Don't use LinkedIn for the lookup.** Use web search result titles, company pages and public pages. That keeps LinkedIn requests for the job search and shows no profile views.
- **No guessing.** Write a person only if a page names them at this company, and a title only as a page gives it. Otherwise write `Title not found`. Never write an email address, phone number or home address, even when a page shows one.
- **Public pages only.** Skip any page that asks for a sign-up, sign-in, payment or captcha, and any page that refuses automated reading.
- **Nothing invented about the user.** Every fact in a note must be in the master CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`).
- **The user owns their columns.** In rows that exist, never change Status, Date sent, Follow up on or an edited note, and never delete, reorder or sort rows.
- Never write to the job tabs, `Recruiters` or `Connections`. Only read them, and add the Runs row.

**In a chat without a sheet,** take the companies the user names, do Steps 3 and 4, and give a table: Company, Name, Title, Connection note, Link, Check first. The rest is about the sheet.

## Step 1: Open the tracker
In a scheduled run, end if `network_tracker` is `off`.

Find the `People at companies` tab of the spreadsheet `Networking`, or its old place (`${CLAUDE_PLUGIN_ROOT}/references/files.md`). If neither exists, create it as `references/tracker-sheet.md` describes. If two files have that name, use the one that has rows, and tell the user.

## Step 2: Choose the companies
1. Read the master sheet's `Applied` view: every row counts, whatever its Status. If the user named companies, use those.
2. Group the rows by company. Treat names that differ only in a suffix or spelling (`Eos Energy` and `Eos Energy Enterprises, Inc.`) as one company.
3. Skip a company that already has a row in the tracker. If it has a new application, add that Job Ref to the Job Refs of its rows and change nothing else.
4. Take the rest in this order: open applications before rejected ones, then the highest Total score. Do at most `network_companies_per_run` (Settings, default 15) per run. The next run takes the others.

With no company to add, end without a Runs row.

## Step 3: Find the people
For each company, use the sources in `references/finding-leaders.md` and stop once there are enough good people. If the job's Connection (J, a first-degree connection), Contacts (AN) or the job description names a poster or hiring manager, check that person first.

## Step 4: Write the notes
Write one note per person as `references/connection-notes.md` describes, on the most capable model available, never on a lighter helper (`${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, Which model does what). Count the characters: a note over `network_note_limit` (Settings, default 300) can't be sent.

## Step 5: Add the rows
Append the rows below the last filled row, in the columns of `references/tracker-sheet.md`: the best person at every new company first, then every second person, then every third. Continue the Send order numbers. Read the new rows back and fix any that landed in the wrong cells.

## Step 6: Record and report
Append a `Runs` row with Type `Network`: date, time, `Success` (or `Stopped: <reason>`), people added, and notes (companies added, companies left for the next run, companies with fewer people than asked).

Report the companies and people added, the tracker's link, and how many notes are still `To send`. Suggest about 15 a day in Send order: LinkedIn publishes no weekly number, but it restricts accounts that send many invitations in a short time or whose invitations are often ignored. Remind the user that nothing was sent.
