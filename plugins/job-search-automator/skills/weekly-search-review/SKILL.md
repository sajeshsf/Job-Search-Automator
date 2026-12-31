---
name: "weekly-search-review"
description: "Reviews a week of job search data: what the scores say, which searches work, what to change. Use for \"review my job search\", \"run my weekly review\" or \"is my strategy working?\"."
---

# Weekly Search Review

Turn a week of scored jobs into honest, specific advice on how the user can improve their search. This usually runs every Friday as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any sheet, Drive, Docs or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: in an unattended run, never wait for answers. Usually the `daily-autopilot` skill starts it on Fridays.

## Hard rules
- **Never invent experience.** Advice about the CV may only point to things the CV already shows (make them more visible) or say plainly that a skill is missing. If something might be true but isn't written, list it as a question for the user.
- Base every claim on the week's data. Give counts, such as "missing in 14 of 38 jobs".
- Don't change the user's settings, searches or CV. Suggest changes and let the user decide.

## In a chat without a sheet
Work from the jobs, scores and applications in the conversation, or from a table the user pastes. Do the parts of Step 2 the data allows, name what is missing, and give the review in the chat. The rest is about the sheet.

## Step 1: Load
1. Read the settings and the master CV, as `${CLAUDE_PLUGIN_ROOT}/references/config.md` and `master-cv.md` describe.
2. From the master sheet's `All jobs` tab, read every row whose Found date is in the last 7 days: title, company, location, Total score, CV fit, strengths, gaps, missing keywords, source search, Score type, Job Ref (set means it reached `Top jobs`) and Status. Analyse scores, skills and gaps from Deep rows only (a Quick row isn't scored; ignore its Estimate); use Quick rows for posting volume per search and title trends. From `Top jobs`, `Applied` and `Expired`, read Status, applied and expired counts for the week. From `Applied`, read every rejected row, whatever its age, with its Last update and Email. For days before the master tab existed (v0.14 or earlier), read the old `<YYYY-MM-DD> Jobs` day sheets instead.
3. From the `Runs` tab, read the same 7 days: cards read and new cards per run (`Scan` rows) and jobs scored (`Score` rows; before v0.21.0 the `Scan` row had both).
4. For the trend comparison, also read the 4 weeks before: `All jobs` rows (and the archive sheet, or old day sheets) found then, their `Runs` rows, and the earlier `Weekly` rows.

If fewer than 5 jobs were scored this week, write a short report that says so and gives only the search-strategy section, then stop.

## Step 2: Analyse
Follow `references/weekly-report.md` for each section. In short:
- **Missing skills and keywords:** count how often each missing keyword and each gap appears. Group near-duplicates (for example "AUTOSAR" and "AUTOSAR Classic").
- **Project and domain areas:** the kinds of projects or domains that keep showing up in gaps, such as safety certification or cloud connectivity.
- **Expertise to show more clearly:** skills the CV does show, but too faintly. Typical signs are a low language-match sub-score while experience depth is high (sub-scores are in the Analysis on the week's Metadata pages), or a keyword missing from the CV text while the CV describes the work.
- **Score patterns:** the average and spread of CV fit (use CV fit for every average, because the Total score moves as postings age), which sub-score is weakest most often in the Analysis on the week's Metadata pages, and how scores vary by title, seniority, company type and location.
- **Search performance:** for each search, the cards read, the jobs deep-scored, the average CV fit and how many reached a day's top list. Note searches with low yield or low scores. Count `Company: <name>` sources (jobs found by looking up one company) together as one line; they are not Settings searches.
- **Trends in the user's own data:** compare this week with the 4 weeks before (counts from the sheet, never estimates; with fewer than 2 earlier weeks, show this week only): postings per search, average fit by domain, keywords rising or falling in the JDs, remote and location mix, and the share of jobs blocked by work authorization or saying they sponsor.
- **Market trends and rejections:** take what `market-trends` and `rejection-reasons` found in this run or this week. If they are available and haven't run, run them first. If they aren't available, leave those sections out and say so in one line: don't search the web here.
- **Strategy check:** give one verdict, `On track`, `Adjust` or `Realign`, from the signals in `references/strategy-check.md`. It opens the report and the notification.
- **Search strategy:** 3 to 5 specific changes, drawing on the trends as well as this week's numbers, such as a title to add or drop, a seniority filter, a location, a domain keyword or a search to split. Base each one on the numbers above or a cited trend, and name the exact Settings row (a `search` row, `locations`, `work_mode`) or scoring input (the profile's domain words, the rank bonus for sponsorship or freshness) it changes.

## Step 3: Write the report
Create a Google Doc named `Weekly job search review – <YYYY-MM-DD>` in the week folder of the week it covers, `Job Search Automator/<YYYY>-W<ww> (<Mon d>-<d>)/` (create it if needed, see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`; reviews before v0.17 are in `Weekly reviews/`), using the layout in `references/weekly-report.md`. Keep it to about 3 pages. Then append a row to the `Weekly` tab: week ending, jobs analysed, average fit, top missing skill, top suggested change, the Doc link, a one-line market note, the strategy verdict with its main reason, and the project week, as `references/weekly-report.md` counts it (add the `Market note`, `Strategy` and `Project week` headers if an older tab lacks them; without `start_date`, don't add `Project week`).

## Step 4: Notify
Notify once, in one line under 200 characters: `Weekly review: <On track | Adjust | Realign>, <main reason>. <N> jobs, avg fit <X>. Top change: <change>. <doc url>`. When `daily-autopilot` sends the one notification, pass it the verdict and reason. End with a short summary and the Doc link.
