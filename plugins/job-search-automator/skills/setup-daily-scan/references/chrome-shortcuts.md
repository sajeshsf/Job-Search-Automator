# Scheduling the daily autopilot

All daily work (search, scoring, contacts, resumes, inbox sweep, Friday review) runs at a fixed time each day as **one** scheduled job that runs the `daily-autopilot` skill. It must run where Claude in Chrome tools reach the user's own Chrome. A fresh cloud session doesn't get those tools, so never schedule a job that starts a new cloud session for this.

Use the first option that this environment supports.

## Option A: a scheduled task bound to this session (no clicks for the user)
Use it when the current session has both Claude in Chrome tools and a tool that creates scheduled tasks that resume **this** session (not a new one each time). Create one daily task at the user's chosen time, in their time zone, with this prompt filled in:

```
Scheduled job search run. Don't wait for answers.
Use Claude in Chrome on the browser <browser name> (<browser_device_id>).
My master sheet: <master sheet url>
Run the job-search-automator:daily-autopilot skill. If the plugin's skills aren't loaded, read https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/daily-autopilot/SKILL.md and follow it, reading other plugin files from the same base URL.
If the Chrome tools or the browser aren't reachable, tell me in one line and stop.
Never apply, message, connect, follow or save anything on LinkedIn. Never send an email: Gmail drafts only.
```

Tell the user the task's name and time, and that their computer and Chrome must be on then. Tell them to say "I applied to <company>" in this chat after each application: that records it and gets more jobs ready when fewer than 10 are.

## Option B: one Claude in Chrome shortcut (one paste, one schedule)
Saving and scheduling an extension shortcut is the one step Claude can't do for the user: Claude can't open the extension's own pages. Fill in `<repo>` (for example `sajeshsf/job-search-automator` or the user's fork) and `<master sheet url>`, and show the prompt in a code block:

```
Run my job search autopilot. This is a scheduled run, so don't wait for my answers.
My master sheet: <master sheet url>
Instructions: open https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/daily-autopilot/SKILL.md in a new tab, read it, and follow it exactly. Where it names a file under ${CLAUDE_PLUGIN_ROOT}/, or another skill, read it from https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/ plus that path. Start with references/running-in-chrome.md, since you only have the browser here.
Never apply, message, connect, follow or save anything on LinkedIn. Never send an email: Gmail drafts only.
```

Steps for the user:
1. Open the Claude in Chrome side panel, paste the prompt and save it as a shortcut named `job-search-autopilot` (or type "/" and create a new shortcut).
2. Click the clock icon at the top right of the panel, pick the shortcut, and schedule it daily at the chosen time.

If Claude in Chrome asks for permission on `mail.google.com` the first time the inbox sweep runs, allow it, so later runs can read Gmail.

After applying, the user gets more jobs ready by saving a second shortcut, `job-search-refill`, with no schedule, and typing `/job-search-refill` with what they applied to:

```
Refill my job list. I applied to the jobs I name after this, or to those I already marked Applied in the sheet.
My master sheet: <master sheet url>
Instructions: open https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/daily-autopilot/SKILL.md in a new tab, read it, and follow only its Refill section. Where it names a file under ${CLAUDE_PLUGIN_ROOT}/, or another skill, read it from https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/ plus that path. Start with references/running-in-chrome.md, since you only have the browser here.
Never apply, message, connect, follow or save anything on LinkedIn. Never send an email: Gmail drafts only.
```

That's all. A sheet edit alone doesn't start a refill: without the shortcut, the next daily run catches up. A run the browser cuts short is finished by the next one.

## Older setups
Users from v0.7 or v0.8 may have three shortcuts (`daily-job-scan`, `daily-resumes`, `weekly-job-review`). They keep working. Suggest replacing them with the one autopilot shortcut, and deleting the old three in the extension settings.
