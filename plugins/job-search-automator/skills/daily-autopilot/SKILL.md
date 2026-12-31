---
name: "daily-autopilot"
description: "Runs the user's job search recipes: evening, analysis, housekeeping, and after an application. Use for \"run my job search autopilot\", \"do today's job search\" or \"I applied to Acme\". Never applies."
---

# Daily Autopilot

Start the right skills at the right time. What each run does is a list in Settings, the recipe, so the user can change it; `${CLAUDE_PLUGIN_ROOT}/references/recipes.md` has the format, the full recipes and the rules between skills.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never wait for answers, and use the `best` model for everything written for the user. With only a browser, follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`.

**Finding a skill:** start it by its name. Where the plugin's skills aren't loaded (a Chrome shortcut, a scheduled session), its instructions are in `skills/<name>/SKILL.md` next to this skill's folder, at the same address this file was read from. Read the files it names from there too.

| Run | When (user's time zone) | Recipe |
|---|---|---|
| **Evening run** | once a day, default 20:00 | `recipe_evening`, and on Fridays `recipe_weekly` |
| **Late read** | once, at least 6 hours later | `save-postings` only, when it is in `recipe_evening` |
| **Analysis, night** | hourly from `night_start` (23:00) to `night_end` (08:00) | `recipe_night` |
| **Analysis, day** | every 2 hours, 10:00 to 18:00 | `recipe_day` |
| **Housekeeping** | `housekeeping_time` (09:00) | `recipe_housekeeping` |
| **Refill** | when the user reports an application or a closed job | `recipe_applied` |

A prompt that says "analysis" or "night run" means Analysis runs; "housekeeping" means Housekeeping; "late read" means the late read; an application, a closed job or "refill" means Refill; anything else is the evening run.

## Hard rules
- Every hard rule of the skills applies. **Never submit an application,** never message, connect, follow or save anything on LinkedIn, never send an email, and never invent resume experience.
- Stop all LinkedIn work at any sign-in, captcha or verification page. After a rate limit (429), use no LinkedIn for 8 hours: do everything else, and say when it can be used again.

## At the start of every run
1. Find the sheets (`${CLAUDE_PLUGIN_ROOT}/references/files.md`; the prompt may give links) and read `Settings` (`${CLAUDE_PLUGIN_ROOT}/references/config.md`), `Runs` and `Progress`. With no sheet at all, say in one line that `job-search-setup` makes one, and that single skills also work in a chat.
2. **Unfinished work first** (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`): take over what this kind of run can finish before starting new work of the same kind, and keep the row up to date after every saved batch.
3. Read the recipe for this run. A missing row means the full recipe.

## Evening run
1. Run `recipe_evening` in order. The full recipe looks at companies of interest first, then LinkedIn, and saves every job on the way. Skip `linkedin-search` if today already stopped at a LinkedIn checkpoint: the user must clear it first.
2. **If housekeeping was missed** (no `Inbox` row in `Runs` in the last 36 hours, and `inbox-status` is in its recipe), run it now.
3. **On Fridays,** or the first run after a Friday that had none, run `recipe_weekly`, unless this week has a row in the `Weekly` tab.
4. **Notify once,** under 200 characters: `Jobs 2026-12-08: 214 new, 120 match by title, 96 postings saved. Scoring starts at 11 PM. <sheet url>`. If the review's verdict is `Adjust` or `Realign`, lead with it. If a step stopped, say which and what the user must do. End with a reminder that nothing was submitted.

## Analysis runs
It is night from `night_start` on and before `night_end`, also when that crosses midnight.
1. **Is there work?** If no job is waiting to be scored, the first `pipeline_n` rows of `Top jobs` lack nothing the recipe makes, and it isn't the first run of the night, end at once with no message and no `Runs` row. If another analysis run is still working, end too.
2. **Before the scoring:** run the recipe's skills that come before it. `job-board-search` only in the first run of the night, for the companies the evening didn't get to on the web.
3. **Score:** at night until the list is empty, whatever the number; in the day `day_batch` jobs, then stop. If the usage limit ends the run, the next one goes on from the sheet.
4. **After the scoring:** run the skills that come after it, for the first `pipeline_n` rows of `Top jobs`. At night do this when the list is empty, or from 2 hours before `night_end`, then go on scoring if jobs are left; run `rank-jobs` at the end of every run that scored something. Make every missing resume before any other document. Never leave a job in those rows for the next night.
5. **Notify once per night,** when all is done or in the last run before `night_end`: `Good morning: 187 jobs read, 12 new in Top jobs, 10 of 10 resumes ready. Top: 88 Head of FW @ Acme. <sheet url>`, with how many jobs are left, then a table of those rows (Job Ref, score, title, company, resume link, best contact). A daytime run says nothing, unless a new job entered them: then one line.

These runs need no browser: they work from the saved postings.

## Housekeeping
Run `recipe_housekeeping`. It uses no LinkedIn, and can run while an analysis run works, because it writes other cells. Without a Gmail connector or a browser, skip the inbox and say so.

Notify only if something changed, interviews and offers first: `Interview request from Acme (draft reply ready). 2 rejections, 3 confirmations, 6 people added to your Networking sheet.` Name every job that became `Shortlisted`, then give the table of changes, follow-ups due today, and a reminder that no email was sent.

## Refill
For "I applied to X", "X is closed", or a request for more jobs to be ready. It never searches.
1. Run `recipe_applied` in order. `log-application` always comes first, even when nothing else can run, and `application-calendar` and `network-tracker` only for jobs applied to.
2. If `Top jobs` has fewer than `pipeline_n` rows and jobs are waiting, run `score-jobs` for 5 jobs per missing row, 10 at the least, before `rank-jobs`. Otherwise score nothing.
3. If another run is working, record the application and leave the rest to that run.
4. **Reply** in one or two lines: what was recorded, how many jobs are ready, and the next one to apply to with its link.

Several applications in one message are one refill.

## Changing a recipe
When the user asks for something to be added, dropped or moved ("stop finding contacts", "no cover letters"), change that recipe's row, creating it from the full recipe if it is missing, and say in one line what each run does now.
