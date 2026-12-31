# Running Job Search Automator in Google Antigravity

This guide is the Antigravity counterpart to `running-in-chrome.md`. All 32 small skills under `skills/*/SKILL.md` and shared guides under `references/*.md` work unmodified in Antigravity by routing Google Workspace, browser automation, subagent fan-out, reusable scripts, and scheduling through Antigravity's native primitives.

## Prerequisites

1. **Google Workspace CLI plugins** (installed and signed in to the Google account holding `Job Search Automator/`):
   - `gdrive` — folder management, Master CV download/upload, HTML/DOCX→Google Doc upload, PDF upload.
   - `gsheets` — reading/writing the four sheets (`Jobs`, `Networking`, `Companies of Interest`, `Config`, or pre-v0.38 sheets per `files.md`).
   - `gdocs` — reading/creating/updating `Metadata` pages (including `Activity log` appends), `JD` Docs, `Weekly job search review` Docs, editable Resume/Cover Letter Docs, and PDF exports.
   - `gmail` — `inbox-status` and `reply-drafts` searches, message-level labeling (`Application`, `Shortlisted`, `Rejection`), and thread reply drafts.
   - `gcalendar` *(optional)* — only needed for `application-calendar` when `calendar_log` is `on`.
2. **Chrome DevTools plugin (`chrome-devtools-plugin`)** *(only for LinkedIn `linkedin-search` / `save-postings` / `find-contacts` on LinkedIn and USCIS H-1B `sponsors.js`)*:
   - Required because Antigravity's built-in `browser` subagent blocks arbitrary in-page JS (`evaluate_script`), which `references/collector.js` needs.
   - Enable remote debugging in your signed-in Chrome at `chrome://inspect/#remote-debugging`.
3. **Local binaries** (on `PATH`): `python3` (3.10+), `node` (v20+), `pdffonts` / `pdftotext` (Poppler utils), and optional `libreoffice` (`soffice`) for local DOCX→PDF preview.

---

## 1. Committed Helper Scripts (`scripts/`)

Prefer the committed, tested scripts under `<plugin-root>/scripts/` over writing ad-hoc throwaway scripts:

| Script | Purpose | Replaces Ad-Hoc Work |
| :--- | :--- | :--- |
| `scripts/safety-guard.mjs` | `PreToolUse` hook (`hooks.json`) hard-blocking Gmail sends/deletes/archives and destructive Drive/Sheets/Docs deletes, plus repo-hygiene checks. | Prompt-only guardrails |
| `scripts/sheet_ops.py` | Header-aware Google Sheets ops builder & runner (`unscored`, `build-updates`, `mark-referrals`, `append-tsv`, `audit`) supporting `v0.38.0` 4-sheet layout (`Jobs`, `Networking`, `Config`, `Companies of Interest`) and legacy sheets. Never overwrites formula columns (`Total score`, `Score breakdown`) and never uses `copyPaste`/`sortSpecs`. | One-off CSV/batch-ops/referral/apply-type Python scripts |
| `scripts/prepare_batches.py` | Scans saved postings against `dealbreakers.md` (work auth, ITAR, strict security clearance excluding FDA/safety/mechanical clearance, years of experience) and splits waiting postings into 25-job `### <job ID>` batch files for parallel `job-scorer` workers. | One-off `strict_auth_check.py`, `dump_jds.py`, `filter_ats.py` |
| `scripts/build_doc.py` | Pure-stdlib Python MIT CAPD `.docx` generator (`resume` and `cover-letter`) + optional headless LibreOffice PDF preview, matching `resume-layout.md` and `cover-letter-guide.md`. | One-off `build_docx.py`, `build_cover_letter.py`, `build_resumes.py` |
| `scripts/verify-resume-pdf.mjs` | Uploads HTML→Google Doc via `gdrive`, exports PDF via `gdocs`, verifies Times New Roman (`pdffonts`), page count (1–2 full pages for resumes; 1 page for cover letters), and word counts (`pdftotext`). | Manual `pdffonts`/word-count checks |
| `scripts/fetch-boards.mjs` | `node:vm` wrapper executing `references/collector.js` headlessly for public Greenhouse, Lever, and Ashby job boards (`openings`, `fetch-boards`). Never touches LinkedIn. | Opening Chrome for public ATS boards |
| `scripts/lookup-filings.mjs` | Node wrapper executing `skills/sponsor-lookup/references/filings.js` natively for US DOL PERM and Government of Canada positive LMIA datasets. | Opening Chrome for PERM/LMIA XLSX files |

---

## 2. Google Drive & the Four Sheets (`files.md`)

Always follow `references/files.md` (and fall back to pre-v0.38 file names when the 4-sheet migration hasn't been run):
- **`Jobs`** (or `Job Search Master`): `Top jobs`, `Applied`, `Expired`, `All jobs`, `Sponsors`, `Scoring`.
- **`Networking`** (or `Network Tracker` / `Recruiter Tracker`): `People at companies`, `Recruiters`, `Connections`, `How it is rated`, `Summary`.
- **`Companies of Interest`**: `Companies`.
- **`Config`** (or `Job Search Master` / `Job Postings`): `Settings`, `Runs`, `Progress`, `Weekly`, `Postings`.

### Safe Sheets Patterns (`gsheets` + `scripts/sheet_ops.py`)
- **Find columns by row-1 header name, never hardcoded letters.**
- Export large tabs (`All jobs`, `Postings`) to `<scratch>/` CSV (`gsheets readonly export <ID> <scratch>/all_jobs.csv --format csv --sheet "All jobs"`) and process with `python3 <plugin-root>/scripts/sheet_ops.py`:
  - Waiting unscored jobs (`Pre-score` with blank `Gaps`, plus applied `Quick` rows):
    ```bash
    python3 <plugin-root>/scripts/sheet_ops.py unscored --sheet-id <JOBS_ID> --scratch <scratch> --out <scratch>/unscored.json
    ```
  - Targeted cell updates by `Job ID` / `Job link` and header name:
    ```bash
    python3 <plugin-root>/scripts/sheet_ops.py build-updates --csv <scratch>/all_jobs.csv --updates <scratch>/updates.json --out <scratch>/ops.json --apply <JOBS_ID>
    ```
  - Referral marking from `Networking → Connections` (`referrals.md` rules):
    ```bash
    python3 <plugin-root>/scripts/sheet_ops.py mark-referrals --all-jobs <scratch>/all_jobs.csv --connections <scratch>/connections.csv --out <scratch>/ref_ops.json --apply <JOBS_ID>
    ```
  - Chunked TSV appends (`JSA.rows()`, `JSA.postingRows()`):
    ```bash
    python3 <plugin-root>/scripts/sheet_ops.py append-tsv --sheet-id <ID> --tab "All jobs" --tsv <scratch>/rows.tsv --value-input RAW
    ```
- Use `gsheets readonly read-links` (or `read-all --markdown-links`) when hyperlinks are needed. Never use `copyPaste`, `repeatCell`, or `sortSpecs` on `All jobs`.

---

## 3. Google Docs, Metadata Pages, Resumes & Cover Letters (`gdocs` + `gdrive`)

- **Resumes (`tailor-resume`, `resume-file`, `doc-and-pdf.md`):**
  - Build the MIT CAPD HTML (following `skills/resume-file/references/resume-layout.md`) and run:
    ```bash
    node <plugin-root>/scripts/verify-resume-pdf.mjs build --mode resume --html <scratch>/resume.html --name "<Job Ref><Company> - <Role>" --folder <DAY_FOLDER_ID> --scratch <scratch>
    ```
  - Or when producing a local/uploadable `.docx` directly (e.g., if Google Docs HTML import drops formatting), run:
    ```bash
    python3 <plugin-root>/scripts/build_doc.py resume --input <scratch>/resume.json --docx <scratch>/<name>.docx --pdf <scratch>/<name>.pdf
    ```
    Then upload the `.docx` to Drive with `--mime-type "application/vnd.google-apps.document"` for the editable Google Doc, export its PDF from Google Docs, verify with `verify-resume-pdf.mjs check --mode resume --pdf <pdf>` + `read_file` visual inspection (exact 1 or 2 full pages, Times New Roman), and upload the final PDF without conversion.
- **Cover letters (`write-cover-letter`, `score-cover-letter`):**
  - Build via `verify-resume-pdf.mjs build --mode cover-letter` (or `build_doc.py cover-letter`), confirm 1 page and 250–400 body words, upload final PDF, and record `Final CL link` + `Final CL Fit Score`.
- **Unified `Metadata` page (`application-review`, `job-metadata.md`):**
  - Create `<Job Ref><Company> - <Role> - Metadata` in the job's day folder via `gdocs mutate import-md <scratch>/metadata.md --title "<Title>" --pageless=false --auto-fit-tables` + `gdrive mutate mv <DOC_ID> <DAY_FOLDER_ID>`.
  - To append a new entry to an existing `Metadata` page's `Activity log`, replace the marker cleanly via `gdocs mutate replace <DOC_ID> "(new entries go above this line)" "<YYYY-MM-DD>: <what happened>.\n(new entries go above this line)"` (never create a page solely for the log).

---

## 4. Gmail (`inbox-status` & `reply-drafts`)

- Run the searches in `references/job-mail.md` via `gmail readonly search` / `read` / `get-thread`.
- Thread links: `https://mail.google.com/mail/u/0/#all/<THREAD_ID>`.
- Apply the three configured labels (`inbox_applied_label` default `Application`, `inbox_shortlisted_label` default `Shortlisted`, `inbox_rejection_label` default `Rejection`) at the **message** level via `gmail mutate create-label` / `gmail mutate add-label <MESSAGE_ID> <LABEL_ID>`.
- Save reply drafts via `gmail mutate create-draft --message <MESSAGE_ID> --body-file <scratch>/draft.txt`. Never send, reply, forward, archive, trash, or delete emails (enforced structurally by `hooks.json` and `AGY_UNATTENDED`).

---

## 5. LinkedIn & Browser Tools (`chrome-devtools-plugin`)

- Attach via `chrome-devtools-plugin` to local Chrome (`chrome://inspect/#remote-debugging`). Skip `browser_device_id`, `list_connected_browsers`, and `select_browser`.
- Open one new tab at `https://www.linkedin.com/jobs/`, stop immediately at any sign-in/CAPTCHA/verification checkpoint, wait 2s, navigate to `https://www.linkedin.com/robots.txt`, and evaluate `references/collector.js` via `evaluate_script`.
- Enforce the 2-second wait after every LinkedIn operation, 6-hour request budget (`max_linkedin_requests`), and 8-hour 429 cooldown.
- For `apply-type` (`skills/apply-type/references/apply-forms.js`) and `sponsor-lookup` (`skills/sponsor-lookup/references/sponsors.js` on USCIS Tableau), run in a Chrome DevTools tab when browser cookies/DOM are needed; use `scripts/fetch-boards.mjs` and `scripts/lookup-filings.mjs` headlessly for public ATS boards and DOL PERM / Canada LMIA files.

---

## 6. Model Tiering & Parallel Subagents (`invoke_subagent`)

Map `references/autopilot.md`'s `fast` and `best` model tiers natively:
- **`fast` tier (`check-dealbreakers` + `score-jobs`):** Split waiting postings with `scripts/prepare_batches.py split-batches` (25 jobs/file), then launch up to `parallel_scoring` (max 3) concurrent `job-scorer` subagents via `invoke_subagent` with `TypeName: "job-scorer"` and `Model: "flash"` (or `"pro"` if overridden in `Settings`).
- **`best` tier (`tailor-resume`, `resume-file`, `write-cover-letter`, `score-cover-letter`, `application-review`, `network-tracker` notes, `reply-drafts`):** Always run on `Model: "pro"` (or `"inherit"` when already on the flagship model). For batch top-10 prep, launch up to 2 concurrent `resume-tailor` subagents (`TypeName: "resume-tailor"`, `Model: "pro"`).

---

## 7. Scheduling (`schedule-runs`)

Follow `skills/schedule-runs/references/antigravity-automations.md` to create per-user local cron sidecars under `~/.gemini/config/sidecars/jsa-*/sidecar.json` (`CRON_TZ`, `agentapi new-conversation`, least-privilege `agent_permissions`). All sidecars start **DISABLED** until test-run and enabled by the user via `<automation-card>`.
