# Pending development

What is still to be built or checked, written down on 2026-12-30, right after v0.38.0. `CLAUDE.md` holds the rules for how to build; this file holds what is left. When an item ships, delete it here and add the README Version line.

This repository is public: keep names, employers, CV details, sheet links and anything else personal out of this file.

| # | Item | State | Waits for | Draft pull request |
|---|---|---|---|---|
| 1 | First full night on v0.36 to v0.38 | To check | The night of 2026-12-30 to 31 | none: checks, no code yet |
| 3 | ChatGPT and Codex | Agreed; built by another coding assistant, not by a Claude session | Nothing | [PR 46](https://github.com/sajeshsf/job-search-automator/pull/46) |
| 4 | Gemini app; full test of Antigravity | Antigravity added in 0.41.0; the Gemini app is built by another coding assistant | Item 3 merged and checked | none yet |
| 5 | Publishing | Agreed; built by another coding assistant | Item 4 merged and checked | [PR 47](https://github.com/sajeshsf/job-search-automator/pull/47) |
| 6 | Interview prep | Agreed, after January 5, 2027 | Items 12 and 8 | [PR 48](https://github.com/sajeshsf/job-search-automator/pull/48) |
| 7 | Prefilled application drafts | Pilot running outside the plugin | The pilot, then the maintainer's OK | [PR 49](https://github.com/sajeshsf/job-search-automator/pull/49) |
| 8 | Daily task files and run times | Agreed as a plugin skill, after January 5, 2027 | Item 12 | [PR 50](https://github.com/sajeshsf/job-search-automator/pull/50) |
| 9 | Fake-looking postings | On the roadmap | A plan and the maintainer's OK | [PR 51](https://github.com/sajeshsf/job-search-automator/pull/51) |
| 10 | Smaller checks and known limits | Open | Nothing | none: checks, no code yet |
| 11 | Search with fewer, larger steps | Agreed, after January 5, 2027 | A pilot that the maintainer tests | none yet |
| 12 | Remove repeated rules | Agreed in part, after January 5, 2027 | The date; the maintainer reviews two parts in the pull request | none yet |

Each draft pull request holds the plan (`plans/<name>.md` on its branch) and the questions for the maintainer. Build on that branch, take in `main` first, remove the plan file, then mark it ready.

Order for Claude sessions after January 5, 2027: item 12, then 8, then 6. Items 3 to 5 are built by another coding assistant on branches of its own; don't start them, and don't push to its branches. Item 1 stays with a Claude session, because it needs the user's sheets.

"Agreed" means the maintainer approved it. Everything else needs a short plan and the maintainer's OK first. One pull request per phase; the maintainer merges.

## 1. First full night on the new layout

Three releases went live on one day: small skills with recipes (0.36.0), Metadata pages (0.37.0) and the four sheets (0.38.0). Check after the first night:

- The full recipes ran with LinkedIn on, for a sheet with no `recipe_*` and no `linkedin_search` rows.
- Every file a run asked for was found on `main`.
- The runs found the four files and wrote to no old one.
- The views and formulas in `Jobs` show no errors.
- `inbox-status` and `log-application` added lines to Metadata pages, and `application-review` made pages.
- Each skill also runs alone in an empty chat. The packaging is tested in CI (`tools/build_skills.py --strict`), but no packaged skill has been run by a model yet.

## 3. ChatGPT and Codex

Already known: v0.33.0 installed unchanged in Codex CLI 0.180.0 through `.claude-plugin/marketplace.json` (install only, nothing was run). Codex's fallback limit for its whole skill list is 8,000 characters, which is why descriptions stay under 200.

To build:

- One guide for the tool: which tool does each plain action (read sheet rows, open a page, save a file), how runs are scheduled, and what `fast` and `best` mean there. Skills stay the same for every AI tool.
- A set of 40 made-up test jobs, with no real sheet or CV data.
- Run the "resume and letter" recipe first, then the daily list.

Before the guide: move wording that only fits Claude (`javascript_tool`, `get_page_text`, Claude in Chrome) out of `collector.md`, `running-in-chrome.md`, `job-postings.md`, `sponsor-lookup.md` and `chrome-shortcuts.md` into the guide for Claude, so the skills use plain actions only.

To test: writing to Google Sheets, and the LinkedIn collector in its browser extension.

Passes when its scores on the 40 jobs agree with Claude's top model at 0.80 or better and it misses no dealbreaker. For comparison, an earlier 40-job test gave 0.84 for `sonnet` and 0.72 for `haiku`.

The maintainer needs an account on the tool and has to run the test prompts there. Read the tool's own documentation again when the phase starts, because these products change quickly.

## 4. Gemini app, and a full test of Antigravity

Antigravity support is on `main` since 0.41.0: `plugin.json`, `agents/`, `rules/`, `hooks.json`, `scripts/` and `references/running-in-antigravity.md`.

Left to do:

- The same 40-job check as item 3, in Antigravity, plus long night runs and the PDF layout.
- `scripts/` in the plugin and `tools/run-scripts/` overlap (job boards, resume files). Keep one of each.
- The Gemini app, which takes each skill as a zip: a guide and the same check.

Microsoft Copilot is not planned for now.

## 5. Publishing

- One page for new users: pick your AI tool, pick a recipe, install.
- Later, if the maintainer wants it, submit the plugin to each tool's directory.
- Add a plugin icon first: `claude plugin validate` asks for a square PNG, 512 to 2048 px, at `.claude-plugin/icon.png`.
- Packs can't be marketplace entries of their own: the validator refuses a `skills` list beside this plugin's `plugin.json`. The release has one zip per pack instead.

## 6. Interview prep

A new skill that starts once a job is shortlisted (Status `Shortlisted`): company research, likely questions for the user's field, and the interview with reminders in Google Calendar. It can start from the interview questions on the job's Metadata page. `inbox-status` already sees interview invitations and leaves the calendar part to this skill.

## 7. Prefilled application drafts

The idea: fill in the application form on sites that save drafts, and stop before the end. The user reviews and submits. A pilot comes first; the skill comes only after it.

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

These exist as scripts (`tools/run-scripts/`) but not as a skill:

- A daily task sheet, made a week ahead and updated each morning: messages to recruiters, applications, referral requests, shortlisted jobs and CV improvements, ordered by value, each with its Job Ref, plus an activity log. All messages to people are one task type, and a task's link opens the place where it is done: the person's LinkedIn profile or an email for a message, the form for an application.
- One chain of runs through the evening and night, with a missed run done at the next chance.

Agreed: a new skill `daily-tasks` for every user, with matching defaults in `schedule-runs`.

## 9. Fake-looking postings

The last open part of the old `find-jobs` item: flag postings that look fake or are only collecting CVs. The signs to use, and whether a flag affects the score, are not decided. Mark a flag as a guess, never as a fact.

## 10. Smaller checks and known limits

- **Largest modules:** `tracker-sheet`, `job-board-search`, `save-postings` and `linkedin-search` hold 16,000 to 20,000 words each when packaged. In the first it is mostly old sheet migrations, which could become a separate skill or be dropped once no one uses a sheet from before v0.34; in the others it is the collector script.
- **`sponsor-lookup`:** the script that reads US and Canadian government files (`filings.js`) has not been seen working on the live pages. The Canadian files sit on another host that may refuse a script in the page.
- **Job boards:** a posting is found on a public board for about 1 in 7 jobs. Workday career sites aren't covered.
- **Country-wide remote searches:** the public list ignores LinkedIn's remote filter, so many matches are not really remote. The word "remote" in the search works better.
- **Shared city names:** `near_places` needs the state for cities that exist twice.
- **`Config` can't be exported** once `Postings` is large. Read it in row ranges; check that no skill relies on exporting it.
- **Old branches:** apart from `feat/antigravity-plugin` (item 4), the unmerged branches found on 2026-12-30 hold early or already included work: `claude/cloud-scan-1796604639` and `claude/project-thread-` with the endings `49hc9m`, `ahlgil`, `efbpye`, `govgra`, `gtbn7b`, `nsch4v`. Delete them only if the maintainer says so.

## 11. Search with fewer, larger steps

An evening search takes well over a hundred separate steps, and every step sends the whole conversation again. That, not the job texts, is most of what a run costs.

- One script in the page runs many searches in a row at the same LinkedIn pace and within the same request budget, collects cards and postings, and hands them over in large batches. Aim for 30 to 40 steps.
- Pilot first, beside the present search: same jobs found, no extra LinkedIn requests, steps and tokens counted. It replaces the present search only after the maintainer tested it.
- Document two habits in `autopilot.md` at the same time: start each scheduled run in a helper with an empty context, and search with the `fast` model.

## 12. Remove repeated rules

A comparison of the 36 skills found little copied text, but some rules are kept in several places and can drift apart. One pull request.

Agreed:

- **People rules in one shared file** in `references/`: never contact anyone, no guessing, public pages only, LinkedIn limits, and how a connection note is written. `find-contacts`, `network-tracker` and `recruiter-tracker` point to it and stay three skills, because they answer different questions. Keep only what differs in each: `network-tracker` doesn't use LinkedIn for its lookup.
- **Helper agents read common files.** `agents/job-scorer.md` and `agents/resume-tailor.md` repeat scoring and writing rules. Leave in them only the input, the output format and the limits of a helper, and point to the shared files and the skills for the rest.
- **Old notes in `CLAUDE.md`:** remove the layouts, names and versions that were replaced, and keep each rule that still holds, once.

In the same pull request, but not yet confirmed by the maintainer. List both clearly in its description, for review before the merge:

- `daily-autopilot` and the workflow skills both decide the order of work. Proposal: a short starter that hands over to them. Its name stays, because schedules use it.
- `scripts/` and `tools/run-scripts/` overlap (item 4), and `fh.py` and `fh2.py` in `top-100/queue/` search the same source. Proposal: one of each. Runs outside the repo keep their old copies until they have worked with the new ones.

Passes when the strict packaging check and the tests are green, and each changed skill keeps every hard rule it had.
