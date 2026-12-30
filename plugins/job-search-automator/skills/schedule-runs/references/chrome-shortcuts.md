# Scheduling the autopilot runs

Four schedules run the `daily-autopilot` skill (times in the user's time zone, `night_start`, `night_end` and `housekeeping_time` from Settings):

| Schedule | Default | Needs the user's Chrome | Prompt says |
|---|---|---|---|
| Evening run | daily at 20:00, or the user's time | yes | autopilot run |
| Late read | daily at 02:30, at least 6 hours after the evening run | yes; leave it out if the computer is off at night | late read |
| Analysis | every hour from 23:00 to 07:00, then at 10:00, 12:00, 14:00, 16:00 and 18:00 | no | analysis run |
| Housekeeping | daily at 09:00 | only without a Gmail connector | housekeeping |

The first two must run where Claude in Chrome tools reach the user's own Chrome. A fresh cloud session doesn't get those tools, so never schedule them as a job that starts a new cloud session. The analysis runs work from the saved postings with the Google connectors, so a new session each time is best: it keeps each run small. Have only one analysis schedule.

Use the first option that this environment supports.

## Option A: a scheduled task bound to this session (no clicks for the user)
Use it when the current session has both Claude in Chrome tools and a tool that creates scheduled tasks that resume **this** session (not a new one each time). Create the evening run and the late read as daily tasks in this session, with this prompt filled in (for the late read, the first line is `Scheduled job search late read: only save the postings still missing.`):

```
Scheduled job search run. Don't wait for answers.
Use Claude in Chrome on the browser <browser name> (<browser_device_id>).
My master sheet: <master sheet url>
Run the job-search-automator:daily-autopilot skill. If the plugin's skills aren't loaded, read https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/daily-autopilot/SKILL.md and follow it, reading other plugin files from the same base URL.
If the Chrome tools or the browser aren't reachable, tell me in one line and stop.
Never apply, message, connect, follow or save anything on LinkedIn. Never send an email: Gmail drafts only.
```

Then create the analysis as one task that runs every hour from `night_start` to one hour before `night_end`, and every 2 hours in the day (`0 0-7,10,12,14,16,18,23 * * *` in the user's time zone; leave the daytime hours out when `day_batch` is 0; if the scheduler moves on-the-hour times, any fixed minute is fine) that starts a **new session** each time, if the environment offers that and the session gets the Google Drive, Sheets and Docs connectors. Otherwise bind it to this session too. Prompt:

```
Scheduled job search analysis run. Don't wait for answers. My time zone: <time zone>.
My master sheet: <master sheet url>. My Google account: <the account of the connectors to use>.
Read https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/daily-autopilot/SKILL.md and follow its Analysis runs section, reading other plugin files from the same base URL. Chrome isn't available: use the connectors and the saved postings.
Use helper agents: the scoring_model setting for scoring jobs, the most capable model for resumes and everything else written for me.
If nothing is waiting, end without a message.
Never apply, message, connect or follow. Never send an email.
```

Last, create the housekeeping as a daily task at `housekeeping_time`, the same way as the analysis if a new session gets the Gmail, Sheets and Drive connectors, otherwise bound to this session. Its prompt is the one above, with the first line `Scheduled job search housekeeping run. Don't wait for answers. My time zone: <time zone>.` and `follow its Housekeeping section`. The Gmail connector must be for the mailbox the user applies with.

Tell the user each task's name and time, and that their computer and Chrome must be on for the evening run (and the late read). Tell them to say "I applied to <company>" in this chat after each application: that records it and gets the next job in the list ready.

## Option B: Claude in Chrome shortcuts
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
3. Do the same with a second shortcut, `job-search-analysis`, scheduled daily at `night_start`, with Chrome open and the computer awake. If the extension allows more schedules, add 03:00 and 06:00, so a run cut short by the usage limit is carried on, and 12:00 and 16:00 for the daytime batches. Pick the most capable model for it if it makes the resumes too. Its prompt is the one above with the first line `Run my job search analysis. This is a scheduled run, so don't wait for my answers.` and, in the Instructions line, `follow its Analysis runs section`. It reads the postings still missing from LinkedIn itself, once 6 hours have passed since the search, so no late read is needed.
4. Do the same with a third shortcut, `job-search-housekeeping`, scheduled daily at `housekeeping_time`, with the first line `Run my job search housekeeping. This is a scheduled run, so don't wait for my answers.` and `follow its Housekeeping section`. If the user doesn't want a third one, leave it out: the evening run then does the housekeeping.

If Claude in Chrome asks for permission on `mail.google.com` the first time the inbox check runs, allow it, so later runs can read Gmail.

After applying, the user gets the next job ready by saving another shortcut, `job-search-refill`, with no schedule, and typing `/job-search-refill` with what they applied to:

```
Refill my job list. I applied to the jobs I name after this, or to those I already marked Applied in the sheet.
My master sheet: <master sheet url>
Instructions: open https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/skills/daily-autopilot/SKILL.md in a new tab, read it, and follow only its Refill section. Where it names a file under ${CLAUDE_PLUGIN_ROOT}/, or another skill, read it from https://raw.githubusercontent.com/<repo>/main/plugins/job-search-automator/ plus that path. Start with references/running-in-chrome.md, since you only have the browser here.
Never apply, message, connect, follow or save anything on LinkedIn. Never send an email: Gmail drafts only.
```

That's all. A sheet edit alone doesn't start a refill: without the shortcut, the next analysis run catches up. A run the browser cuts short is finished by the next one.

## Older setups
Users from v0.7 or v0.8 may have three shortcuts (`daily-job-scan`, `daily-resumes`, `weekly-job-review`). They name skills that no longer exist since v0.36.0, so they stop working. Replace them with the shortcuts above, and have the user delete the old three in the extension settings.

Users from v0.9 to v0.27 have one daily autopilot run. It becomes the evening run as it is. Add the analysis schedule (and the late read), or new jobs wait unscored, and the housekeeping.
