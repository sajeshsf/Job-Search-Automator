# Recipes: which skills run, and in what order

A recipe is a list of skill names, separated by `;`. Each scheduled run has its own row in `Settings`, so a user changes what happens by editing one cell. Skills pass work on only through the job record (`job-record.md`), so any of them can be left out: the next ones work with what is there.

| Setting | Run | The full recipe |
|---|---|---|
| `recipe_evening` | once a day, Chrome open | `log-application; tracker-sheet; job-board-search; linkedin-search; sponsor-lookup; employer-list; save-postings` |
| `recipe_night` | hourly from `night_start` to `night_end` | `job-board-search; save-postings; check-dealbreakers; score-jobs; apply-type; rank-jobs; find-contacts; tailor-resume; resume-file; write-cover-letter; score-cover-letter; application-review` |
| `recipe_day` | every 2 hours in the day | `save-postings; check-dealbreakers; score-jobs; apply-type; rank-jobs; find-contacts; tailor-resume; resume-file; write-cover-letter; score-cover-letter; application-review` |
| `recipe_housekeeping` | daily at `housekeeping_time` | `inbox-status; reply-drafts; network-tracker` |
| `recipe_applied` | when the user reports an application | `log-application; application-calendar; network-tracker; rank-jobs; find-contacts; tailor-resume; resume-file; write-cover-letter; score-cover-letter; application-review` |
| `recipe_weekly` | Fridays, after the evening run | `rejection-reasons; market-trends; weekly-search-review` |

A **missing** row means the full recipe, so a sheet from before v0.36 keeps doing what it did. An **empty** value means the run does nothing. A name that isn't an available skill is skipped and named once in the final message, never replaced by a guess.

## Rules when a recipe runs
- Start the skills in the order written. Pass on only what the next one needs, such as the CV already read or the open tab, and keep one result line per skill.
- **Skills that work as one step** when they stand next to each other: `check-dealbreakers; score-jobs` read each posting once, together. `tailor-resume; resume-file` finish one resume, file included, before the next. `write-cover-letter; score-cover-letter` score each draft before it is saved.
- A skill with nothing to do ends at once, without a `Runs` row or a message.
- A skill that stops (a sign-in page, a rate limit, a missing CV) doesn't stop the others, unless they need what it would have made. A LinkedIn checkpoint stops everything that uses LinkedIn.
- The settings that switch one part off (`inbox_sweep`, `inbox_drafts`, `network_tracker`, `calendar_log`, `cover_letters`, `linkedin_search`) still count, whatever the recipe says.

## Ready-made recipes
Offer these at setup, and take the one that fits what the user said. A run that isn't named gets an empty value.

1. **Resume and letter only.** No sheet, no browser, no schedule. In a chat: `resume-jd-alignment-review; tailor-resume; resume-file; write-cover-letter; score-cover-letter`.
2. **A daily list, no visa needed.** The full recipes without `sponsor-lookup`, and `employer-list` only when the user names companies.
3. **A daily list with visa sponsorship.** The full recipes.
4. **Already applying.** `recipe_evening` empty, `recipe_night` empty, `recipe_day` empty, `recipe_housekeeping` = `inbox-status; reply-drafts`, `recipe_applied` = `log-application; application-calendar`, `recipe_weekly` = `rejection-reasons; weekly-search-review`.
5. **People first.** `recipe_evening` = `log-application; job-board-search; save-postings`, `recipe_night` = `score-jobs; rank-jobs; find-contacts`, `recipe_day` empty, `recipe_housekeeping` = `inbox-status; reply-drafts; network-tracker`, `recipe_applied` = `log-application; network-tracker`, `recipe_weekly` empty. `recruiter-tracker` runs when the user asks.

In a chat without a sheet, a recipe is just the order to work in: run each skill on the result of the one before.
