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
- Personal config (search URLs, CV location) lives outside the repo at `~/.job-search-automator/config.json`. The plugin ships only placeholder examples in `plugins/job-search-automator/config/`. The repo is public.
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
| 1 | tailor-application | Rewrite the resume and draft a cover letter for one JD, using the alignment review's gaps. Save outputs to Google Drive. |
| 2 | track-applications | Application tracker in Google Sheets. Build on the existing "Job Search Tracker" spreadsheet that linkedin-daily-job-scan creates; don't start a second one (company, role, link, date applied, status, next follow-up) plus a weekly summary. |
| 3 | find-jobs | **Mostly shipped in v0.3.0 as `linkedin-daily-job-scan`** (saved searches from user config, scored with the alignment rubric, logged to the "Job Search Tracker" sheet, tab "LinkedIn Daily", run daily as a local Desktop scheduled task). Still open: flag stale or fake-looking postings. |
| 4 | inbox-sweep | Scan Gmail for recruiter emails and application replies, update the tracker, and draft replies (drafts only). |
| 5 | interview-prep | Company research, likely questions for Sam's stack, and the interview plus reminders added to Google Calendar. |

Shared profile reference: a single file in the plugin with Sam's skills, experience and preferences, readable by every skill. Create it when a skill first needs it, and ask Sam for the details rather than filling them in.
