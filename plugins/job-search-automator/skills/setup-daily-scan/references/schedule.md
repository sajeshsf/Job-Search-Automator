# Creating the daily schedule

The scan runs as a cloud scheduled task (Claude Code on the web). It drives the user's own Chrome through Claude in Chrome, so it works whenever that Chrome is open, with no desktop app needed.

## Settings for the task
- **Name:** `LinkedIn daily job scan`
- **Repository:** the user's copy of the Job Search Automator repository (see below)
- **Connectors:** Google Drive and Google Sheets
- **Notifications:** push on
- **New session each run:** yes
- **Schedule:** `CRON_TZ=<user's IANA time zone> 0 8-20 * * *`, every hour from 8 AM to 8 PM local time. Adjust the hours if the user asked.
- **Prompt:** the prompt in `${CLAUDE_PLUGIN_ROOT}/skills/linkedin-daily-job-scan/references/scheduled-runs.md`

## The repository
A cloud scheduled task clones a GitHub repository the user's Claude account can access, and loads the skills from it. If the user doesn't own the Job Search Automator repository:
1. Ask them to fork it on GitHub (the Fork button on the repository page, which takes one click).
2. Ask them to connect GitHub to Claude, so Claude can read their fork.
3. Use their fork as the task's repository. They can sync the fork on GitHub to get plugin updates.

## How to create it
- If this session has a tool for creating scheduled tasks, create it directly with the settings above. Check that it saved the connectors. If it didn't, tell the user to add Google Drive and Google Sheets to the task.
- Otherwise, give the user these steps: open claude.ai/code/routines, click **New task**, paste the prompt, pick their repository, set the schedule to **Custom** with the cron above, and add the Google Drive and Google Sheets connectors under Advanced settings. Or they can run `/schedule` in Claude Code and describe the same thing.

Then confirm the schedule back to the user in their local time.
