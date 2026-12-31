---
name: "job-crawler"
description: "The evening search in one go: recruiters first, then new jobs and their postings. Use for \"run Job-Crawler\", \"find me new jobs and recruiters\" or \"do tonight's search\". Never applies or messages."
---

# Job Crawler

Find people and jobs, and save them for the scoring. This skill holds the order of work only; the small skills it starts hold the rules.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, and read the recipe rules in `${CLAUDE_PLUGIN_ROOT}/references/recipes.md`. With only a browser, follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`.

## Steps
1. **Unfinished work first.** Ask `run-log` what an earlier search left, and finish that in this run. Never search the same evening twice.
2. **Recruiters:** `recruiter-tracker`, for the companies with the best open jobs. They come first because a message to a person brings more than a cold application. Skip this step when the user asks only for jobs.
3. **Jobs:** the skills in the setting `recipe_evening`, in its order. In the full recipe these are `log-application`, `tracker-sheet`, `job-board-search`, `linkedin-search`, `sponsor-lookup`, `employer-list` and `save-postings`. A skill the user took out of the row is left out here too.
4. **What LinkedIn's limit left over:** save it with `save-postings` at least 6 hours later. Say so, and leave a `Progress` row.
5. **Report** in three lines at most: new recruiters, new jobs, postings saved and still missing. `job-application` is the next step.

## Rules
- Only one of these skills uses the browser at a time. Stop all LinkedIn work at any sign-in, captcha or verification page, and use none for 8 hours after a rate limit.
- `linkedin_search` set to `off` stops every LinkedIn page, for recruiters too: use company pages and web search instead.
- Never apply, message, connect, follow or save anything on LinkedIn.

## In a chat, without a sheet
Ask for the roles, places and companies that aren't in the chat yet, once and together. Give one table of jobs and one of recruiters.
