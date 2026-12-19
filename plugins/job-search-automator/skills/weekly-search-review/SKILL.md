---
name: "weekly-search-review"
description: "This skill should be used when the user wants feedback on their job search from the jobs analysed recently, for example \"run my weekly job search review\", \"what skills am I missing\", \"how can I improve my job search\", \"review this week's jobs\" or the Friday scheduled review. It reads the past week's scored jobs from the master sheet's Jobs tab and reports the most frequent missing skills and keywords, project and domain gaps, expertise to show more clearly, which searches work, and search strategy changes. It saves a Google Doc and never edits the CV."
---

# Weekly Search Review

Turn a week of scored jobs into honest, specific advice on how the user can improve their search. This usually runs every Friday as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any sheet, Drive, Docs or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: in an unattended run, never wait for answers. Usually the `daily-autopilot` skill starts it on Fridays.

## Hard rules
- **Never invent experience.** Advice about the CV may only point to things the CV already shows (make them more visible) or say plainly that a skill is missing. If something might be true but isn't written, list it as a question for the user.
- Base every claim on the week's data. Give counts, such as "missing in 14 of 38 jobs".
- Don't change the user's settings, searches or CV. Suggest changes and let the user decide.

## Step 1: Load
1. Read the settings and the master CV, as `${CLAUDE_PLUGIN_ROOT}/references/config.md` and `master-cv.md` describe.
2. From the master sheet's `Jobs` tab, read every row whose Found date is in the last 7 days: title, company, location, fit score and sub-scores, strengths, gaps, missing keywords, source search, Job Ref (set means it reached `Top jobs`) and State. From `Top jobs`, `Applied` and `Expired`, read Status, applied and expired counts for the week. For days before the master `Jobs` tab existed (v0.14 or earlier), read the old `<YYYY-MM-DD> Jobs` day sheets instead.
3. From the `Runs` tab, read the same 7 days: cards read, new cards and deep-scored per run.

If fewer than 5 jobs were scored this week, write a short report that says so and gives only the search-strategy section, then stop.

## Step 2: Analyse
Follow `references/weekly-report.md` for each section. In short:
- **Missing skills and keywords:** count how often each missing keyword and each gap appears. Group near-duplicates (for example "AUTOSAR" and "AUTOSAR Classic").
- **Project and domain areas:** the kinds of projects or domains that keep showing up in gaps, such as safety certification or cloud connectivity.
- **Expertise to show more clearly:** skills the CV does show, but too faintly. Typical signs are a low language-match sub-score while experience depth is high, or a keyword missing from the CV text while the CV describes the work.
- **Score patterns:** the average and spread of fit scores, which sub-score is weakest most often, and how scores vary by title, seniority, company type and location.
- **Search performance:** for each search, the cards read, the jobs deep-scored, the average fit score and how many reached a day's top list. Note searches with low yield or low scores.
- **Search strategy:** 3 to 5 specific changes, such as a title to add or drop, a seniority filter, a location, a domain keyword or a search to split. Base each one on the numbers above.

## Step 3: Write the report
Create a Google Doc named `Weekly job search review – <YYYY-MM-DD>` in the `Job Search Automator/Weekly reviews/` folder (create it if needed), using the layout in `references/weekly-report.md`. Keep it to about 2 pages. Then append a row to the `Weekly` tab: week ending, jobs analysed, average fit, top missing skill, top suggested change, and the Doc link.

## Step 4: Notify
Notify once, in one line under 200 characters: `Weekly review: <N> jobs, avg fit <X>. Top gap: <skill>. Top change: <change>. <doc url>`. End with a short summary and the Doc link.
