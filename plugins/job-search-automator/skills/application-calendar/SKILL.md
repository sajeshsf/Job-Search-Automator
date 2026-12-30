---
name: "application-calendar"
description: "Adds a private calendar event for each job applied to. Use for \"log my applications on my calendar\" or \"put today's applications in Google Calendar\". Invites no one."
---

# Application Calendar

Give the user a record of when they applied to what, in their own calendar. Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`.

**In a run,** only when `calendar_log` is `on` in Settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`), for the applications just recorded. **When the user asks,** for the applications they name, or those with today's Applied Date.

For each application:
1. Look at that day's events first. If there is one for the same job, stop: never add a second.
2. Add one event to the user's own calendar, in their time zone:
   - Title: `Applied: <Company> - <Role>`
   - Length: `calendar_log_minutes` (default 5), or as long as they say it took
   - End: the time they applied (what they say, else the confirmation email's time, else now). Put several applications back to back rather than on top of each other.
   - Description: job link, Job Ref and resume link, where there are any
   - Private, no guests, no reminders
3. Never change or delete an event this skill didn't make.

Without a calendar tool, give the entries as a short list with times, or as an `.ics` file if the user wants to import them. Return the count and the days.
