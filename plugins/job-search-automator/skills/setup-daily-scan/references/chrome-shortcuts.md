# Claude in Chrome shortcuts

The daily scan and the Friday review run as two saved shortcuts in the Claude in Chrome extension, each with its own schedule. Fill in `<repo>` (the GitHub repository the plugin comes from, for example `sajeshsf/job-search-automator` or the user's fork) and `<sheet url>` (the user's `Job Search Tracker` URL). Show the user the finished text in a code block so they can copy it.

## Shortcut 1: daily scan
Name: `daily-job-scan`

```
Run my daily LinkedIn job scan. This is a scheduled run, so don't wait for my answers.
My tracker sheet: <sheet url>
Instructions: open https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/linkedin-daily-job-scan/SKILL.md in a new tab, read it, and follow it exactly. Where it names a file under ${CLAUDE_PLUGIN_ROOT}/, read it from https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/ plus that path. Start with references/running-in-chrome.md, since you only have the browser here.
Never apply, message, connect, follow or save anything on LinkedIn.
```

Schedule: daily, 8:00 AM.

## Shortcut 2: Friday review
Name: `weekly-job-review`

```
Run my weekly job search review. This is a scheduled run, so don't wait for my answers.
My tracker sheet: <sheet url>
Instructions: open https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/weekly-search-review/SKILL.md in a new tab, read it, and follow it exactly. Where it names a file under ${CLAUDE_PLUGIN_ROOT}/, read it from https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/ plus that path. Start with references/running-in-chrome.md, since you only have the browser here.
```

Schedule: weekly, Friday, 5:00 PM (after that day's scan).

## Steps for the user
1. Open the Claude in Chrome side panel.
2. Paste the shortcut text into the prompt box and save it as a shortcut with the name above (or type "/" and create a new shortcut).
3. Click the clock icon at the top right of the panel, pick the shortcut and set the schedule above.
4. Do the same for the second shortcut.
5. Run `daily-job-scan` once by hand to check that it works.

Chrome must be open for a scheduled shortcut to run. If the user often has Chrome closed at 8 AM, suggest adding more daily times (see the scan skill's `references/scheduled-runs.md`). The scan runs only once a day however many times it's triggered.
