---
name: "recruiter-tracker"
description: "Lists recruiters in the user's field, rated on how likely they are to help. Use for \"find recruiters for me\", \"update my recruiter tracker\" or \"who should I message first?\". Never contacts anyone."
---

# Recruiter Tracker

Keep a list of recruiters who place or hire people like this user, each rated out of 100, with a short note to paste. The user sends the notes. For people at one job, `find-contacts` fits better; for companies already applied to, `network-tracker`.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`. The sheet, its columns and the rating are in `references/recruiter-sheet.md`.

## Hard rules
- **Never contact anyone:** no message, connection request, InMail, follow or email.
- **No guessing.** List only people a page names, with the title and company it gives. Never write an email address, phone number or home address.
- **LinkedIn only when `linkedin_search` is `on`** in Settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`; a sheet that has `search` rows but no `linkedin_search` row counts as `on`), or the user asks for it in this chat: people search result pages only, no profiles, 2 seconds after every page load, click and scroll, and stop at any sign-in, captcha or verification page (`${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`). Otherwise use the web.
- Every fact about the user in a note comes from the CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`). No visa status, salary or rating in a note.
- **The user owns** Status, Date sent, Follow up on, and any note they changed. Never delete, reorder or replace rows.

## Steps
1. **What to look for:** the user's field, level and places, from Settings and the CV, or from what they say. Ask once if the field or place is unclear.
2. **Open the list:** the `Recruiters` tab of the spreadsheet `Networking`, or its old place (`${CLAUDE_PLUGIN_ROOT}/references/files.md`). Create it when there is neither. In a chat without Drive, use a table with the same columns.
3. **Find people:** in-house recruiters at employers that fit first (companies of interest, companies in `Top jobs`), then agency recruiters who say they work in this field. Search `technical recruiter <field> <place>` and the like. Take 10 to 20 new people a run unless the user gives a number, skip anyone listed already, and check that the source shows them in the job now.
4. **Rate** each as the reference says, and write one line on why.
5. **Write a note** of at most `network_note_limit` characters (default 300): who the user is in one fact, why this recruiter, one clear ask. Use the `best` model.
6. **Add the rows** below the last one, read them back, and put the highest ratings first only in your answer, not by sorting the sheet.

Return how many were added, the five to message first and why, and a reminder that nothing was sent. Suggest a pace of about 15 a day at most, since LinkedIn restricts accounts that send many invitations quickly.
