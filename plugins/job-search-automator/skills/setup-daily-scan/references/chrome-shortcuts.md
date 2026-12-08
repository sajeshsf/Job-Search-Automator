# Claude in Chrome shortcuts

The plugin's scheduled work runs as three saved shortcuts in the Claude in Chrome extension, each with its own schedule. Fill in `<repo>` (the GitHub repository the plugin comes from, for example `sajeshsf/job-search-automator` or the user's fork) and `<master sheet url>` (the user's `Job Search Master` URL). Show the user each finished prompt in a code block so they can copy it.

Every prompt has the same shape:

```
<What to run>. This is a scheduled run, so don't wait for my answers.
My master sheet: <master sheet url>
Instructions: open https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/<skill>/SKILL.md in a new tab, read it, and follow it exactly. Where it names a file under ${CLAUDE_PLUGIN_ROOT}/, read it from https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/ plus that path. Start with references/running-in-chrome.md, since you only have the browser here.
Never apply, message, connect, follow or save anything on LinkedIn.
```

| Shortcut name | What to run | `<skill>` | Schedule |
|---|---|---|---|
| `daily-job-scan` | Run my daily LinkedIn job scan | `linkedin-daily-job-scan` | Daily, 8:00 AM |
| `daily-resumes` | Make tailored resumes for today's top jobs | `daily-application-pipeline` | Daily, 10:00 AM |
| `weekly-job-review` | Run my weekly job search review | `weekly-search-review` | Weekly, Friday, 5:00 PM |

The resume shortcut waits for that day's scan: if the scan hasn't finished, it ends and the next scheduled run tries again. So if scans often run late, add a few later times for `daily-resumes` too (for example noon and 3 PM). It makes the resumes only once a day.

## Steps for the user
1. Open the Claude in Chrome side panel.
2. Paste a shortcut's text into the prompt box and save it as a shortcut with the name above (or type "/" and create a new shortcut).
3. Click the clock icon at the top right of the panel, pick the shortcut and set its schedule.
4. Repeat for the other two.
5. Run `daily-job-scan` once by hand to check that it works, then `daily-resumes`.

Chrome must be open for a scheduled shortcut to run. If the user often has Chrome closed at 8 AM, suggest adding more daily times (see the scan skill's `references/scheduled-runs.md`). Each job runs only once a day, however many times it's triggered.
