# project-setup: the whole project on a fresh Claude account

Back to the [main README](../README.md).

The plugin holds the skills. This folder holds everything around them: which conversations there are, what each one owns, what runs when, and the rules they share. With it, a new Claude project works the same way as the old one.

**This repo is public, so nothing here is about you.** Your own values stand as `{{name}}`. [values.example.json](values.example.json) lists them all. Fill in a private copy, never this one.

| File | What it holds |
|---|---|
| [project-instructions.md](project-instructions.md) | The text for the project's instructions |
| [threads.md](threads.md) | The five conversations, what each owns, and the first message for each |
| [schedules.md](schedules.md) | Every scheduled task: time, owner, prompt |
| [workflow.md](workflow.md) | The workflow document, as a template. It wins over everything else |
| [run-rules.md](run-rules.md) | Rules for every run: logging, missed runs, limits, helpers |
| [daily-tasks.md](daily-tasks.md) | How the daily task files are made and updated |
| [private-export.md](private-export.md) | What to take along from an old account, and how |

## Coming from an old account
Do these first, in the old project.

1. Say: "Make my private export, as in project-setup/private-export.md." You get one zip. Keep it in your own Drive or a private repo, never in this one.
2. Turn off every scheduled task there. Two accounts that run the same search write everything twice and use up LinkedIn's limit twice.

Your Google Drive doesn't move. The four sheets, the resumes and the day folders belong to your Google account, so a new Claude account that connects the same Google account finds them as they are.

## What only you can do
1. Make a new project in Claude.
2. Connect Google Drive, Google Sheets, Google Docs, Gmail and Google Calendar, with the Google account that holds your sheets. If you connect two Google accounts, say which one is for the job search.
3. Connect GitHub, if Claude should work on this repo: allow the repo for the Claude GitHub app.
4. Install the plugin, as the [main README](../README.md#install) says.
5. Install Claude in Chrome on the computer that will be on in the evening. Sign in to it with the new account, and to LinkedIn in the same browser.
6. In the project's cloud environment, allow these hosts besides the usual ones: `boards-api.greenhouse.io`, `api.lever.co`, `api.ashbyhq.com`, `freehire.me`, `www.dol.gov`, `open.canada.ca`, `opencanada.blob.core.windows.net`. Without them the job board and sponsor look-ups fail.
7. Paste [project-instructions.md](project-instructions.md) into the project's instructions.
8. Send the message below in the project chat. Attach your private export, or your CV if you start new.

> Set up this project from https://github.com/sajeshsf/job-search-automator, folder project-setup. Read its README and do the part "What Claude does". My private export (or my CV) is attached.

## What Claude does
Work through this in order, and say what is done after each step. Ask for missing values once, together, as a numbered list.

1. **Values.** Copy `values.example.json` to the project's files as `setup/values.json` and fill it from the private export, or from the user's answers. Leave out what isn't known yet.
2. **Private data.** With an export: put its files back where `private-export.md` says, and its notes into project memory. Tell the user about anything missing.
3. **The four sheets.** Look for `Jobs`, `Networking`, `Companies of Interest` and `Config` in the Drive folder `Job Search Automator`. Found: use them, never make new ones. Not found: run `job-search-setup`, which makes them. Their tabs and columns are in the plugin: `references/files.md`, and `sheet-layout.md` in `tracker-sheet`. `Config` gets two more tabs here: `Requests` and `Requests summary` (see `run-rules.md`).
4. **The workflow document.** Make it from `workflow.md` with the values filled in, as a document the user can edit. Put its link into the values.
5. **The rules.** Save `run-rules.md`, filled in, as `workflow/README.md` in the project's files, with an empty `workflow/runs/` folder and `workflow/days.json` holding `{}`. With an export, keep the export's `days.json`.
6. **The daily tasks.** Save `daily-tasks.md`, filled in, as `daily-tracker/README.md`, next to the three scripts from `tools/run-scripts/daily-tracker/`.
7. **The conversations.** Start the five in `threads.md`, each with its first message, and write their ids into the values and the rules.
8. **The scheduled tasks.** Each conversation makes its own from `schedules.md`, so that they wake that conversation. Before turning on any, ask the user whether the old account's tasks are off.
9. **Test.** Run once by hand, in this order: the inbox check, the task file, a search with 20 postings at most. Then show the user the list of tasks with their next times.

Never copy a filled-in file back into this repo.
