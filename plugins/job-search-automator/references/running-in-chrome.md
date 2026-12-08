# Running inside Claude in Chrome

The daily scan and the weekly review are built to run as **Claude in Chrome shortcuts**, scheduled in the extension. In that setting Claude has only the browser: no plugin folder on disk, no Google connectors. Use this file whenever a tool or file a skill mentions isn't available.

## Reading the plugin's files
When a skill points to a file under `${CLAUDE_PLUGIN_ROOT}/` and that path can't be read, open it in a background tab from GitHub instead:

`https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/<path>`

`<repo>` is given in the shortcut prompt (for example `sajeshsf/job-search-automator`, or the user's fork). Read the whole file, then close that tab.

## Google Sheets through the page
If no Google Sheets connector is available, use the spreadsheet in a tab. The shortcut prompt gives its URL.
- **Read a tab:** open the tab (its name is at the bottom of the page), then read the page text. If the grid is too long to read reliably, export the tab as CSV in the same tab: `https://docs.google.com/spreadsheets/d/<id>/export?format=csv&gid=<gid>` (the gid is in the address bar when the tab is open), read the text, then go back.
- **Append rows:** go to the tab, click the Name Box (top left, shows a cell reference such as `A1`), type the first empty cell of column A (for example `A245`) and press Enter. Then type each row with Tab between cells and Enter at the end of the row. Sheets returns to column A after Enter. Never type over cells that hold data.
- **Rewrite the Today tab:** select `A2:Z1000` through the Name Box, press Delete (this clears values only), then type the new rows from `A2`.
- **Update one Settings value:** select that cell through the Name Box and type the new value.
- Keep text short. Replace any tab or line break inside a value with a space before typing it.
- After writing, read back the rows you wrote and fix any that landed in the wrong cells.

## Google Drive and Docs through the page
- **Read the CV:** open `cv_drive_link`. For a Google Doc, read the page text. For a PDF, read the text from Drive's viewer. If the viewer shows no text, open the file's preview and read it page by page.
- **Create a Google Doc:** open `https://docs.new`, type the title over "Untitled document" (top left), then type the body. Plain paragraphs and "- " bullets are enough. Move it into the right folder with File > Move, if the shortcut asks for a folder.

## Notifications
When the skill says "notify", use the extension's notification if it offers one. Otherwise, the run's final message in the side panel is the notification.

## Pace and tabs
Open one new tab for LinkedIn and at most one more for Google pages. Close them at the end. Never touch the user's other tabs.
