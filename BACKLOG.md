# Pending development

What is still to be built or checked, written down on 2026-12-30, right after v0.38.0. `CLAUDE.md` holds the rules for how to build; this file holds what is left. When an item ships, delete it here and add the README Version line.

This repository is public: keep names, employers, CV details, sheet links and anything else personal out of this file.

| # | Item | State | Waits for |
|---|---|---|---|
| 1 | First full night on v0.36 to v0.38 | To check | The night of 2026-12-30 to 31 |
| 2 | Project start date and project weeks | Agreed, not built | Item 1 |
| 3 | ChatGPT and Codex | Agreed, not started | Item 1 |
| 4 | Gemini app and Antigravity | Agreed, not started | Item 3 merged and checked |
| 5 | Publishing | Agreed, not started | Item 4 merged and checked |
| 6 | Interview prep | On the roadmap | A plan and Sam's OK |
| 7 | Prefilled application drafts | Pilot running outside the plugin | The pilot, then Sam's OK |
| 8 | Daily task files and run times | Runs outside the plugin | Sam's OK |
| 9 | Fake-looking postings | On the roadmap | A plan and Sam's OK |
| 10 | Smaller checks and known limits | Open | Nothing |

"Agreed" means Sam approved it. Everything else needs a short plan and Sam's OK first. One pull request per phase; Sam merges.

## 1. First full night on the new layout

Three releases went live on one day: small skills with recipes (0.36.0), Metadata pages (0.37.0) and the four sheets (0.38.0). Check after the first night:

- The full recipes ran with LinkedIn on, for a sheet with no `recipe_*` and no `linkedin_search` rows.
- Every file a run asked for was found on `main`.
- The runs found the four files and wrote to no old one.
- The views and formulas in `Jobs` show no errors.
- `inbox-status` and `log-application` added lines to Metadata pages, and `application-review` made pages.
- Each skill also runs alone in an empty chat. The packaging is tested in CI (`tools/build_skills.py --strict`), but no packaged skill has been run by a model yet.

## 2. Project start date and project weeks

Sam wants one start date for the whole search; every count and week number starts there. It already exists by hand in Sam's `Config` sheet. The plugin should:

- Read a `Settings` row `start_date` (`YYYY-MM-DD`, optional). Blank or missing: keep today's behaviour. Add it to `references/config.md` and the example config, and ask for it once in `job-search-setup`, with the setup day as the default.
- Keep a last column `Project week` in the `Weekly` tab. Weeks run Monday to Sunday, and week 1 is the week that holds `start_date`. `weekly-search-review` fills it and uses the same number in the report. Totals leave out anything before `start_date`.
- Add the column to `tracker-sheet` and its migrations. That skill is at the limit of 20 files, so extend `migrations.md` and add no new file.
- Leave the Drive week folders on ISO week names, so no link breaks.

## 3. ChatGPT and Codex

Already known: v0.33.0 installed unchanged in Codex CLI 0.180.0 through `.claude-plugin/marketplace.json` (install only, nothing was run). Codex's fallback limit for its whole skill list is 8,000 characters, which is why descriptions stay under 200.

To build:

- One guide for the tool: which tool does each plain action (read sheet rows, open a page, save a file), how runs are scheduled, and what `fast` and `best` mean there. Skills stay the same for every AI tool.
- A set of 40 made-up test jobs, with no real sheet or CV data.
- Run the "resume and letter" recipe first, then the daily list.

Before the guide: move wording that only fits Claude (`javascript_tool`, `get_page_text`, Claude in Chrome) out of `collector.md`, `running-in-chrome.md`, `job-postings.md`, `sponsor-lookup.md` and `chrome-shortcuts.md` into the guide for Claude, so the skills use plain actions only.

To test: writing to Google Sheets, and the LinkedIn collector in its browser extension.

Passes when its scores on the 40 jobs agree with Claude's top model at 0.80 or better and it misses no dealbreaker. For comparison, an earlier 40-job test gave 0.84 for `sonnet` and 0.72 for `haiku`.

Sam needs an account on the tool and has to run the test prompts there. Read the tool's own documentation again when the phase starts, because these products change quickly.

## 4. Gemini app and Antigravity

Same guide and same 40-job check as item 3. The Gemini app takes each skill as a zip; Antigravity installs from the GitHub link.

[PR 36](https://github.com/sajeshsf/job-search-automator/pull/36) (branch `feat/antigravity-plugin`) adds Antigravity for v0.31.0 and the old 11 skills. Leave it unmerged and take over what is useful on the new layout:

- `references/running-in-antigravity.md` and `antigravity-automations.md`, the guides
- `scripts/verify-resume-pdf.mjs`, the check of the resume PDF
- `scripts/safety-guard.mjs` with `hooks.json`, the guard against sending email
- Look at whether these are still needed: `fetch-boards.mjs`, `gsheets-batch.mjs`, `lookup-filings.mjs`, and the `agents/` files

Close PR 36 when this ships. To test: long night runs and the PDF layout. Microsoft Copilot is not planned for now.

## 5. Publishing

- One page for new users: pick your AI tool, pick a recipe, install.
- Later, if Sam wants it, submit the plugin to each tool's directory.
- Add a plugin icon first: `claude plugin validate` asks for a square PNG, 512 to 2048 px, at `.claude-plugin/icon.png`.
- Packs can't be marketplace entries of their own: the validator refuses a `skills` list beside this plugin's `plugin.json`. The release has one zip per pack instead.

## 6. Interview prep

A new skill: company research, likely questions for the user's field, and the interview with reminders in Google Calendar. It can start from the interview questions on the job's Metadata page. `inbox-status` already sees interview invitations and leaves the calendar part to this skill.

## 7. Prefilled application drafts

The idea: fill in the application form on sites that save drafts, and stop before the end. The user reviews and submits. A pilot on three Workday forms is running by hand; the skill comes only after it.

Rules agreed for the pilot, to carry over:

- The user signs in and creates accounts. Never handle passwords, agreements, signatures, voluntary (demographic) questions or Submit.
- Answers come only from the master CV and answers the user gave.
- Not where the site forbids automation (MyGreenhouse's terms do), and not for a job that waits for a referral.
- Check that the user hasn't applied already.

Learned so far:

- Workday, Oracle, iCIMS and SuccessFactors document saved drafts.
- Workday signs out when idle and drops unsaved edits, so save after each page. A page with an empty required field can't be saved.
- A cloud session can't upload a file through Chrome, so the user attaches the resume.

## 8. Daily task files and run times

Sam's own setup now has parts that the plugin doesn't offer to other users:

- A daily task sheet, made a week ahead and updated each morning: messages to recruiters, applications, referral requests, shortlisted jobs and CV improvements, ordered by value, each with its Job Ref, plus an activity log.
- One chain of runs through the evening and night, with a missed run done at the next chance.

To decide: a new skill (for example `daily-tasks`) and matching defaults in `schedule-runs`, or keep both outside the plugin.

## 9. Fake-looking postings

The last open part of the old `find-jobs` item: flag postings that look fake or are only collecting CVs. The signs to use, and whether a flag affects the score, are not decided. Mark a flag as a guess, never as a fact.

## 10. Smaller checks and known limits

- **Largest modules:** `tracker-sheet`, `job-board-search`, `save-postings` and `linkedin-search` hold 16,000 to 20,000 words each when packaged. In the first it is mostly old sheet migrations, which could become a separate skill or be dropped once no one uses a sheet from before v0.34; in the others it is the collector script.
- **`sponsor-lookup`:** the script that reads US and Canadian government files (`filings.js`) has not been seen working on the live pages. The Canadian files sit on another host that may refuse a script in the page.
- **Job boards:** a posting is found on a public board for about 1 in 7 jobs. Workday career sites aren't covered.
- **US remote searches:** the weakest group. In the first run, 38 of 88 title matches were really country-wide. The public list ignores LinkedIn's remote filter; the word "remote" in the search works better. Sam wants to revisit the searches once the new workflow has settled.
- **Shared city names:** `near_places` needs the state for cities that exist twice.
- **Collector:** `JSA.postingRows()` marks every row it returns as given, so calling it only to look can lose postings. Add a call that looks without marking.
- **`Config` can't be exported** once `Postings` is large. Read it in row ranges; check that no skill relies on exporting it.
- **`CLAUDE.md` roadmap** still lists skills by their names from before v0.36.0. Tidy it with the next release.
- **Old branches:** apart from `feat/antigravity-plugin` (item 4), the unmerged branches found on 2026-12-30 hold early or already included work: `claude/cloud-scan-1796604639` and `claude/project-thread-` with the endings `49hc9m`, `ahlgil`, `efbpye`, `govgra`, `gtbn7b`, `nsch4v`. Delete them only if Sam says so.
