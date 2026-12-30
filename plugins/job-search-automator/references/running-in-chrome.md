# Running inside Claude in Chrome

The daily autopilot (search, scoring, resumes, Friday review) is built to run as a **Claude in Chrome shortcut**, scheduled in the extension. In that setting Claude has only the browser: no plugin folder on disk, no Google connectors. Use this file whenever a tool or file a skill mentions isn't available.

## Reading the plugin's files
When a skill points to a file under `${CLAUDE_PLUGIN_ROOT}/` and that path can't be read, open it in a background tab from GitHub instead:

`https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/<path>`

`<repo>` is given in the shortcut prompt (for example `sajeshsf/job-search-automator`, or the user's fork). Read the whole file, then close that tab.

## Google Sheets through the page
If no Google Sheets connector is available, use the spreadsheet in a tab. The shortcut prompt gives its URL.
- **Read a tab:** open the tab (its name is at the bottom of the page), then read the page text. If the grid is too long to read reliably, export the tab as CSV in the same tab: `https://docs.google.com/spreadsheets/d/<id>/export?format=csv&gid=<gid>` (the gid is in the address bar when the tab is open), read the text, then go back.
- **Paste rows:** for many rows (such as a search's new jobs), put the tab-separated text on the clipboard from the LinkedIn tab (`await navigator.clipboard.writeText(JSA.rows(found, from, 200))`; if Chrome refuses, click the page once and try again; if you copy from a text box instead, click into it before Ctrl+A and Ctrl+C. The user shares the clipboard, so copy and paste straight after each other), then in the sheet go to the first empty cell of column A with the Name Box. **Check that the jump worked before pasting:** `document.querySelector('#t-name-box').value` must be that cell, because right after a page load the jump can fail, and on 2026-12-24 a paste landed on A1. Then press Ctrl+V (Cmd+V on a Mac). If a paste lands in the wrong place, press Ctrl+Z at once and check the cells are back. Read the last pasted row back to check it landed in the right columns. If the clipboard can't be used, save only the jobs read in full and note `unscored jobs not saved` in the Runs row.
- **Append rows:** go to the tab, click the Name Box (top left, shows a cell reference such as `A1`), type the first empty cell of column A (for example `A245`) and press Enter. Then type each row with Tab between cells and Enter at the end of the row. Sheets returns to column A after Enter. Never type over cells that hold data.
- **Update one Settings value:** select that cell through the Name Box and type the new value.
- Keep text short. Replace any tab or line break inside a value with a space before typing it.
- After writing, read back the rows you wrote and fix any that landed in the wrong cells.

## Creating a sheet or folder through the page
- **Folder:** open the parent folder in Drive, click New > New folder, type the name and press Enter.
- **Sheet:** open the target folder in Drive and click New > Google Sheets, so it's created in that folder. Rename it by clicking the title at the top left.

## Google Drive and Docs through the page
- **Read the CV:** open `cv_drive_link`. For a Google Doc, read the page text. For a PDF, read the text from Drive's viewer. If the viewer shows no text, open the file's preview and read it page by page.
- **Create a Google Doc in a folder:** open the folder in Drive and click New > Google Docs. Click the title (top left) and type the name, then type the body. Use Format > Paragraph styles for headings, and start bullet lines with "- ".

## Gmail through the page
When no Gmail connector is available.
- **Search:** open `https://mail.google.com/mail/u/0/#search/<url-encoded query>` and read the page text for the list of threads. Open a thread by clicking it, read the page text, then go back.
- **Thread link:** the address bar while the thread is open.
- **Draft a reply:** open the thread, click **Reply** under the last message, type the draft and wait for "Draft saved", then go back to the inbox. Never click Send, never press Ctrl+Enter or Cmd+Enter, and never click the trash icon in the reply box.
- **Add a label:** the one change allowed, and only by the `inbox-status` skill.
- Never archive, delete, star, add any other label, mark read or unread, or move mail. Opening a thread marks it read in Gmail; that's expected.

## Notifications
When the skill says "notify", use the extension's notification if it offers one. Otherwise, the run's final message in the side panel is the notification.

## Pace on LinkedIn
The user's rule (Sam, 2026-12-24): **wait 2 seconds after every operation on LinkedIn before the next one.** It holds for every skill and every tab together:
- An operation is anything that touches linkedin.com: opening or reloading a page, clicking, scrolling, going to the next page, and every request a script makes. Reading text that is already loaded isn't one.
- One operation at a time. After each one, use the browser tool's wait action for 2 seconds, counted from when the page has finished loading. Never put two LinkedIn actions in one batch without a 2-second wait between them.
- Don't use a second LinkedIn tab while the collector is working. The collector waits by itself between its own requests. Before starting it, and after it finishes, wait 2 seconds.
- Never write another script that requests LinkedIn pages: use the collector.
- The wait doesn't replace the request budget or the stop at a sign-in, captcha, verification or rate limit.

## Pace and tabs
Open one new tab for LinkedIn (the collector runs there; a second LinkedIn tab only for Premium or AI page searches), at most one more for Google pages, and one for Gmail for the inbox check. Close them at the end. Never touch the user's other tabs.
