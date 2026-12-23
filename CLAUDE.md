# CLAUDE.md

Guidance for Claude sessions working in this repository. Read this file and the whole repo before changing anything.

## What this repo is

A Claude Code plugin marketplace that ships one plugin, **Job Search Automator**, built by Sam ([@sajeshsf](https://github.com/sajeshsf)).

```
.claude-plugin/marketplace.json          # marketplace "sajeshsf-plugins"; lists the plugin + version
README.md                                # mirrors the plugin README (keep in sync)
plugins/job-search-automator/
  .claude-plugin/plugin.json             # plugin manifest + version
  README.md                              # plugin README
  LICENSE                                # MIT
  skills/<kebab-name>/SKILL.md           # one folder per skill
  skills/<kebab-name>/references/        # optional long-form detail for that skill
```

## Conventions

### Skills
- Every new capability is a skill at `plugins/job-search-automator/skills/<kebab-name>/SKILL.md`.
- SKILL.md starts with YAML frontmatter containing `name` and `description`.
- The `description` is written in the third person and includes clear trigger phrases (what the user would say that should load the skill).
- Keep SKILL.md lean: under about 3,000 words. Move long detail (rubrics, templates, examples) into a `references/` folder inside the skill and point to it from SKILL.md.
- Write skill bodies as imperative instructions to Claude ("Read the JD. Ask for..."), not as documentation for the user.
- Personal config (search URLs, CV link, browser ID) lives in the `Settings` tab of the user's `Job Search Master` Google Sheet, so scheduled Claude in Chrome shortcuts can read it through the page. (The Drive connector can't rewrite a file's content, so a JSON file in Drive won't work.) Every skill follows `plugins/job-search-automator/references/config.md`. The plugin ships only placeholder examples in `plugins/job-search-automator/config/`. The repo is public.
- The master CV is uploaded or attached from Google Drive in the chat by the user. Every skill follows `plugins/job-search-automator/references/master-cv.md`: an uploaded file is saved to Drive `Job Search Automator/Master CV/` (a Drive link is stored as a link only, never copied), and the CV is stored as `cv_drive_link` and fetched fresh on every run. Nothing is kept on the local disk, because scheduled runs are Claude in Chrome shortcuts with only the browser.
- Drive layout (v0.9.0, Sam's design): everything under `Job Search Automator/` in the user's My Drive: `Job Search Master` sheet (since v0.15.0, Sam 2026-12-19: Settings, Runs, Weekly, `All jobs` = every job the scan sees (since v0.17.0, Sam 2026-12-19: Quick rows from the card, Deep rows read in full), in Sam's column order Job Ref, Status, Fit score, Title, Job link, Final Resume link, Apply type, Company, Location, Contacts, Posted, Strengths, Gaps, Missing keywords, Source search, Found, Notes, then grouped run columns, one Status per job; old Quick/closed/rejected rows move weekly to a `Job Search Archive <YYYY>` sheet; `Top jobs` = the best `top_n` (25) OPEN jobs from any day, so unapplied jobs carry over; `Applied`; `Expired` = closed postings and `Not interested`. Since v0.18.0 (Sam, 2026-12-20: no job stored twice) `Top jobs`, `Applied` and `Expired` are live read-only formula views of `All jobs` (formulas in linkedin-daily-job-scan `references/sheet-views.md`; application and expiry columns AA to AH, Rank score AI); runs and the user write only to `All jobs`, never with copyPaste/repeatCell or sortSpecs (they misplace rows under the user's filter); `references/migration-v0.18.md`. Each run checks postings with `JSA.checkOpen`. v0.15/v0.16 called the tab `Jobs`; `references/migration-v0.17.md` renames and reorders it (and merges a v0.8 `All Jobs` tab). Up to v0.14 there was one `<YYYY-MM-DD> Jobs` day sheet per day; `references/migration-v0.15.md` moves them in once), `Master CV/`, and one ISO week folder `<YYYY>-W<ww> (<Mon d>-<d>)/` per week (since v0.17.0, Sam) holding that week's Friday review and one `<YYYY-MM-DD>/` folder per Job Ref date holding, for the first `pipeline_n` (10) jobs of `Top jobs` only, a tailored resume as a formatted PDF (what the links point to) with its editable Google Doc source (Sam, 2026-12-09: Docs alone weren't presentable; MIT CAPD format, max 2 pages, one full page or two full pages, never a page that stops part way (Sam, 2026-12-19); layout in tailor-application `references/resume-layout.md`; analysis Doc about 2 pages, max 4), an `- Analysis` Doc (the full recruiter review, for Sam to read), a `- Resume Review` Doc (v0.11.0, Sam's format: the tailored resume's revised fit and gap, CV content left out, why each line is on the resume, keyword audit, interview Q&A per point; about 4 pages, max 6; `daily-application-pipeline/references/resume-review-template.md`) and a `- JD` Doc (the job description as posted, for interview prep; linked at the top of the analysis). Since v0.19.0 (Sam, 2026-12-23, muscle memory) Top jobs, Applied and Expired start with All jobs' A to Q in the same order, and each view's extra columns come after Q (`references/migration-v0.19.md`). Never create a second folder for the same day. A job gets a Job Ref `DDMMYYYYHHMMxx_` (start time of the run where it entered the top list + its rank then), kept for good, used as the resume's file-name prefix. The Resume Review replaces the old tailoring report everywhere, and no per-job folders. See `plugins/job-search-automator/references/drive-layout.md`.
- One resume per company for very similar roles (v0.19.0, Sam 2026-12-23: different resumes to one employer give a wrong impression): very similar jobs at one company in `Top jobs` share one resume and one Resume Review; any other role keeps its own, and when in doubt jobs are not grouped (Sam: only club very similar jobs); a resume already sent there is reused unchanged; staffing agencies aren't grouped. The scan looks up other openings at the top companies (`JSA.companies`). See `plugins/job-search-automator/references/company-groups.md`.
- Search first, score after (v0.21.0, Sam 2026-12-23): `linkedin-daily-job-scan` runs all searches together and lists the jobs in `All jobs`; the separate `score-jobs` skill sorts that list (the `To score` view) and scores several jobs at once. Never more than 3 LinkedIn requests at once: it's the user's own account, and LinkedIn has rate-limited runs. The collector asks only for postings since each search's last saved sweep (`JSA.commit()` after the rows are in the sheet, never before). Applying is Sam's bottleneck, so documents are only for the first `pipeline_n` (10) Top jobs, always the full set, with every missing resume made before any other document.
- Location preference (v0.13.0, Sam): setup asks it explicitly; Settings rows `locations`, `work_mode`, `relocation` drive both the search URLs and scoring (never guessed from the CV unless blank). A hybrid/on-site job outside them is a `Dealbreaker: location`, kept out of `Top jobs`. Ranking is rank score = fit score + bonus (freshness, and visa sponsorship when the user needs it); the fit score itself stays the pure JD match. Easy Apply points (v0.22.0, Sam 2026-12-23, to raise application volume): +5 in the rank score only, setting `easy_apply_points`, added by the AI formula from the Apply type column, never written in Y. Sponsorship points (v0.19.0, Sam 2026-12-23, setting `visa_points`, `10; 6; 3`, never with slashes: Sheets makes them a date): the posting says it sponsors / the company had 10+ H-1B approvals last fiscal year / 1 to 9, looked up in the public USCIS data (scan skill `references/sponsor-lookup.md`, `sponsors.js`, master tab `Sponsors`); Y holds `visa <n> (reason)` and the AI formula reads the number. The day's first scan reads at least `min_cards_per_day` (1000) cards. (The v0.13.0 slim-day top-up was replaced in v0.15.0 by the carry-over Top jobs list.)
- Hands-free (v0.9.0, Sam's goal): after a one-time setup the user only reviews and applies. Every skill follows `plugins/job-search-automator/references/autopilot.md`: run to the end without "shall I continue?", use defaults instead of questions, ask anything truly unknown once and together, and stop only for a LinkedIn checkpoint, a missing CV, or a step only the user can do. Daily work is one scheduled `daily-autopilot` run (scan, resumes, Friday review).
- Skills that run on a schedule (linkedin-daily-job-scan, score-jobs, daily-application-pipeline, weekly-search-review) must also work inside a Claude in Chrome shortcut with only the browser: no plugin folder and no connectors. They follow `plugins/job-search-automator/references/running-in-chrome.md` (plugin files read from raw GitHub URLs, Sheets and Docs used through the page). A fresh cloud session does NOT get Claude in Chrome tools, so never build on cloud scheduled tasks for browser work.
- Profile data shared by every skill lives in one shared reference file inside the plugin (see Roadmap). Skills read it; they do not duplicate it. Never invent its contents: ask Sam for the details.

### READMEs
- The root `README.md` and `plugins/job-search-automator/README.md` must stay identical, including the developer note. Edit one, copy to the other, then confirm with `diff README.md plugins/job-search-automator/README.md`.

### Releases
For every release:
1. Bump the version (semver) in **both** `plugins/job-search-automator/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`.
2. Add a line to the `## Version` section of the README (both copies).
3. Update the Skills table in both READMEs (and the Roadmap list if an item ships).

Tagging and publishing are automatic. When a version bump lands on `main`, `.github/workflows/release.yml` creates the `vX.Y.Z` tag and a GitHub Release, with the README Version line as notes and the plugin folder zipped as an asset. Don't create tags or releases by hand. Write the README Version line as `X.Y.Z: summary`, because the release notes come from it. `.github/workflows/validate.yml` runs `claude plugin validate` and checks that the two manifest versions match, on every PR and push.

### Validation and commits
- Before every commit, run `claude plugin validate .` at the repo root **and** in `plugins/job-search-automator/`. Fix every error before committing.
- Make small, focused commits with clear messages.
- Push to `main` only after Sam confirms. Do not open a PR unless Sam asks.

## Safety defaults (apply to every skill)

Bake these into every skill's instructions:
- **Never submit a job application.** Prepare everything; Sam clicks Apply themselves.
- **Email replies are saved as Gmail drafts only, never sent.**
- **Never invent experience on a resume.** Only reframe facts already in Sam's master resume. If something might be true but isn't written, ask.

## Roadmap

Build one skill at a time, in this order unless Sam says otherwise. Show Sam a short plan and wait for Sam's OK before writing each skill.

| # | Skill | Scope |
|---|---|---|
| 0 | resume-jd-alignment-review | **Shipped in v0.1.0.** Recruiter-style resume vs JD scoring. Diagnosis only. |
| 1 | tailor-application | **Shipped in v0.2.0, reworked in v0.4.0.** Career coach directs a copywriter who selects and rephrases master-resume lines only (one source line per output line; never merge or invent roles or projects). Google Doc + PDF + one-page tailoring report. Cover letter on request. |
| 1b | daily-application-pipeline | **Shipped in v0.4.0, reworked in v0.8.0.** Runs after each scan (in the daily autopilot): the first `pipeline_n` (10) `Top jobs` without a resume, from the master sheet → recruiter analysis Doc `<Job Ref><Company> - <Role> - Analysis` → tailored resume PDF + Google Doc named `<Job Ref><Company> - <Role>` in the Job Ref's day folder. Sam reviews and applies manually. |
| 3a | score-jobs | **Shipped in v0.21.0** (Sam, 2026-12-23). Split out of the scan: reads the best unread jobs from the `To score` view, scores batches in parallel with helper agents where there are any, then the expiry check, company lookup and Job Refs. Can run alone from the sheet. |
| 3b | setup-daily-scan | **Shipped in v0.6.0, reworked in v0.7.0.** Onboarding for any user: CV, searches built from the CV, tracker sheet in their time zone, test scan, Claude in Chrome shortcuts scheduled in the extension (daily scan, Friday review). The plugin must work for anyone, not only Sam: no personal values in skills. |
| 3d | daily-autopilot | **Shipped in v0.9.0.** One scheduled run that does whatever is due (scan, resumes, Friday review). Setup asks once, then chains test scan, sample resumes and scheduling. |
| 3c | weekly-search-review | **Shipped in v0.7.0.** Friday Google Doc from the week's scored jobs: missing skills, project areas, expertise to surface, search performance and strategy. Since v0.16.0 (Sam, 2026-12-19): market trends, both own-data (this week vs 4 before) and web (role demand, skills, immigration/sponsorship for the user's status, remote), with generic queries only and dated sources, feeding search changes that name the Settings row. `references/market-trends.md`. Since v0.19.0 (Sam, 2026-12-23) the report and notification open with a strategy verdict, On track / Adjust / Realign (`references/strategy-check.md`). |
| 2 | track-applications | Application tracker in Google Sheets. Build on the master sheet's Applied tab (filled from the daily top list Status since v0.9.0, kept current from Gmail by inbox-sweep since v0.14.0) and the master `All jobs` tab (v0.17.0); don't start a second one (company, role, link, date applied, status, next follow-up) plus a weekly summary. |
| 3 | find-jobs | **Mostly shipped in v0.3.0 as `linkedin-daily-job-scan`** (saved searches from user config, scored with the alignment rubric, two-pass since v0.7.0: sweep up to 1,000 cards per search, deep-score the top 75; since v0.9.0 every run appends to the day's one Jobs sheet and rebuilds its top list with Job Refs, several runs a day; since v0.12.0 a read-only in-page collector, `references/collector.js`, fetches result lists and JDs, 2 searches at a time). Since v0.15.0 closed postings are detected and moved to `Expired`. Still open: flag fake-looking postings. |
| 4 | inbox-sweep | **Shipped in v0.14.0.** Runs in every autopilot run: Gmail since the last `Inbox` Runs row (page or connector), matched to the master `Applied` tab, Status moved forward only on the ladder Applied → Received → Assessment → Interview → Offer (Rejected), Last update + Email columns O and P, follow-up dates, untracked applications added from confirmation emails, reply drafts for interview requests and recruiters (never sent). Adds a Gmail label to application confirmations and to rejection emails (Sam, 2026-12-23; settings `inbox_applied_label`, default `Applied`, and `inbox_rejection_label`, default `Rejection`), the only change it makes to an email. |
| 4b | find-contacts | **Shipped in v0.19.0** (Sam, 2026-12-23, "Build as planned"). Runs after the scan, before the resumes, in every autopilot run: for the first `contacts_n` (10) Top jobs, up to 3 people (job poster/hiring manager, team leader, recruiter) from the LinkedIn job page, LinkedIn people search, web search, company pages and public org-chart/news pages, scored 1-5 with the source, into `All jobs` J. Read-only, never opens profiles, public pages only. |
| 5 | interview-prep | Company research, likely questions for Sam's stack, and the interview plus reminders added to Google Calendar. |

Shared profile reference: a single file in the plugin with Sam's skills, experience and preferences, readable by every skill. Create it when a skill first needs it, and ask Sam for the details rather than filling them in.
