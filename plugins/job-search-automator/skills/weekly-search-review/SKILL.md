---
name: "weekly-search-review"
description: "This skill should be used when the user wants feedback on their job search from the jobs analysed recently, for example \"run my weekly job search review\", \"what skills am I missing\", \"why was I rejected\", \"how can I improve my job search\", \"review this week's jobs\", \"what are the job market trends for me\", \"does my job search strategy need to change\" or the Friday scheduled review. It reads the past week's scored jobs from the master sheet's Jobs tab and reports the most frequent missing skills and keywords, project and domain gaps, expertise to show more clearly, which searches work, the reasons applications were rejected, trends in its own data and in the job market (demand, skills, immigration and sponsorship, remote work), a verdict on whether the search strategy is on track or has to be realigned, and search strategy changes. It saves a Google Doc and never edits the CV."
---

# Weekly Search Review

Turn a week of scored jobs into honest, specific advice on how the user can improve their search. This usually runs every Friday as a scheduled Claude in Chrome shortcut, with only the browser available: follow `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` for any sheet, Drive, Docs or notification step whose tool isn't there. Follow `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: in an unattended run, never wait for answers. Usually the `daily-autopilot` skill starts it on Fridays.

## Hard rules
- **Never invent experience.** Advice about the CV may only point to things the CV already shows (make them more visible) or say plainly that a skill is missing. If something might be true but isn't written, list it as a question for the user.
- Base every claim on the week's data. Give counts, such as "missing in 14 of 38 jobs".
- Don't change the user's settings, searches or CV. Suggest changes and let the user decide.
- **Private by default.** Web searches for market trends use only generic terms (role family, seniority, domain and skill words, country, work-authorization type such as `H-1B`). Never put the user's name, employers, contact details or CV text in a query.
- Every market claim names its source and date. Mark a source older than 6 months as dated, and never present an opinion piece as data.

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
- **Expertise to show more clearly:** skills the CV does show, but too faintly. Typical signs are a low language-match sub-score while experience depth is high (sub-scores are in the week's analysis Docs, All jobs T), or a keyword missing from the CV text while the CV describes the work.
- **Score patterns:** the average and spread of CV fit (use CV fit for every average, because the Total score moves as postings age), which sub-score is weakest most often in the week's analysis Docs, and how scores vary by title, seniority, company type and location.
- **Search performance:** for each search, the cards read, the jobs deep-scored, the average CV fit and how many reached a day's top list. Note searches with low yield or low scores. Count `Company: <name>` sources (the scan's company lookup) together as one line; they are not Settings searches.
- **Trends in the user's own data:** compare this week with the 4 weeks before, as `references/market-trends.md` describes: postings per search, average fit by domain, keywords rising or falling in the JDs, remote and location mix, and the share of jobs blocked by work authorization or saying they sponsor.
- **Market trends:** run the few web searches `references/market-trends.md` lists, built from the CV's target profile and the settings (role family and level, domains, top skills, `locations`, `work_authorization`): hiring demand for the role, skills gaining or losing demand, the immigration and sponsorship climate for the user's status, and remote and location trends. In a Chrome shortcut, search in one new tab (`https://www.google.com/search?q=<query>`), read the results and up to 2 pages per topic, then close the tab. Skip this part, and say so in the report, if the web can't be reached.
- **Rejections:** why applications were turned down, from this week's rejection emails and the pattern over all of them, as `references/rejections.md` describes.
- **Strategy check:** give one verdict, `On track`, `Adjust` or `Realign`, from the signals in `references/strategy-check.md`. It opens the report and the notification.
- **Search strategy:** 3 to 5 specific changes, drawing on the trends as well as this week's numbers, such as a title to add or drop, a seniority filter, a location, a domain keyword or a search to split. Base each one on the numbers above or a cited trend, and name the exact Settings row (a `search` row, `locations`, `work_mode`) or scoring input (the profile's domain words, the rank bonus for sponsorship or freshness) it changes.

## Step 3: Write the report
Create a Google Doc named `Weekly job search review – <YYYY-MM-DD>` in the week folder of the week it covers, `Job Search Automator/<YYYY>-W<ww> (<Mon d>-<d>)/` (create it if needed, see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`; reviews before v0.17 are in `Weekly reviews/`), using the layout in `references/weekly-report.md`. Keep it to about 3 pages. Then append a row to the `Weekly` tab: week ending, jobs analysed, average fit, top missing skill, top suggested change, the Doc link, a one-line market note and the strategy verdict with its main reason (add the `Market note` and `Strategy` headers if an older tab lacks them).

## Step 4: Notify
Notify once, in one line under 200 characters: `Weekly review: <On track | Adjust | Realign>, <main reason>. <N> jobs, avg fit <X>. Top change: <change>. <doc url>`. When `daily-autopilot` sends the one notification, pass it the verdict and reason. End with a short summary and the Doc link.
