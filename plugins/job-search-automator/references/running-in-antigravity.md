# Running Job Search Automator in Google Antigravity

This guide is the Antigravity counterpart to `running-in-chrome.md`. Every skill in `skills/*/SKILL.md` works unmodified in Antigravity by routing Google Workspace, browser automation, subagent fan-out, and scheduling through Antigravity's native primitives.

## Prerequisites

1. **Google Workspace CLI plugins** (installed and signed in to the Google account holding `Job Search Automator/`):
   - `gdrive` — folder management, Master CV download/upload, HTML→Doc upload, PDF upload.
   - `gsheets` — reading/writing `Job Search Master`, `Job Postings`, `Companies of Interest`, `Network Tracker`, and yearly archive sheets.
   - `gdocs` — reading/creating/formatting Analysis, Resume Review, JD, Weekly Review, and editable Resume Docs; exporting PDFs.
   - `gmail` — `inbox-sweep` searches, message-level labeling (`Applied`, `Rejection`), and draft replies.
   - `gcalendar` *(optional)* — only needed if `calendar_log` is `on` in `Settings`.
2. **Chrome DevTools plugin (`chrome-devtools-plugin`)** *(only for LinkedIn scans & USCIS H-1B `sponsors.js`)*:
   - Required because Antigravity's built-in `browser` subagent intentionally blocks arbitrary in-page JavaScript (`evaluate_script`), which `collector.js` needs.
   - Launch Google Chrome with your signed-in LinkedIn profile and enable remote debugging at `chrome://inspect/#remote-debugging`.
3. **Local binaries** (on `PATH`): `node` (v20+) and `pdffonts` / `pdftotext` (Poppler utils, used by `scripts/verify-resume-pdf.mjs`).

---

## 1. Google Drive (`gdrive` CLI)

- **Find the root folder and sheets:**
  ```bash
  gdrive readonly search --name-exact "Job Search Automator"
  gdrive readonly ls <FOLDER_ID> --json
  ```
- **Find or create ISO week and day folders:**
  Check existing folders first (`gdrive readonly ls <ROOT_ID> --json`), match the `<YYYY>-W<ww>` prefix, and only create with `gdrive mutate mkdir "<name>" --parent <PARENT_ID>` if absent. Never create a second folder for the same week or day.
- **Read the Master CV (`cv_drive_link`):**
  - Extract `<FILE_ID>` from `/d/<FILE_ID>` in `cv_drive_link`.
  - If Google Doc: `gdrive readonly export <FILE_ID> <scratch>/master-cv.md --format md` (or `gdocs readonly read <FILE_ID>`).
  - If PDF/DOCX: `gdrive readonly download <FILE_ID> --out <scratch>/master-cv.pdf`, then inspect with `read_file` (so visual layout is checked too, not just raw text).
  - Never save the CV into a git repository or plugin directory.

---

## 2. Google Sheets (`gsheets` CLI + `scripts/gsheets-batch.mjs`)

- **Read tabs safely:**
  - Read `Settings` / `Runs` / `Weekly` / `Top jobs` / `Applied` / `Expired`:
    ```bash
    gsheets readonly read <MASTER_ID> "'Settings'!A1:C100" --json
    gsheets readonly read-links <MASTER_ID> "'Top jobs'!A1:T35" --json
    ```
  - Use `gsheets readonly read-links` (or `read-all --markdown-links`) whenever you need embedded hyperlinks (`Job link`, `Final Resume link`, `Analysis`, `Email`).
  - For large tabs (`All jobs`, `Job Postings`), export the single tab to `<scratch>/` as CSV/TSV (`gsheets readonly export <ID> <scratch>/all-jobs.csv --format csv --sheet "All jobs"`) and filter with a short script rather than dumping thousands of rows into model context.
- **Write rows safely (preserving user filters):**
  - Never call `copyPaste`, `repeatCell`, or `sortSpecs` on `All jobs` (they misplace rows when a user filter is active).
  - Prefer `node <plugin-root>/scripts/gsheets-batch.mjs` (or `gsheets mutate batch <ID> -f <scratch>/ops.json` using `"data"`, never `"values"`).
  - Always re-read target row(s) by Job ID immediately before updating Status or links, and read back the last written row to confirm column alignment.
- **Sheet setup & formulas (`setup-daily-scan` Step 4):**
  - Set spreadsheet timezone with `gsheets mutate change-settings <MASTER_ID> --timezone "<IANA-tz>"`.
  - Install `All jobs` `C1` (Total score), `AK1` (Score breakdown), and `A2` view formulas on `Top jobs`, `Applied`, `Expired` via `gsheets mutate write` (checking formula syntax with `gsheets readonly read ... --value-render-option FORMULA`).
  - Protect read-only view tabs with warning-only protection via `gsheets mutate raw-batch`.

---

## 3. Google Docs & MIT CAPD Resume PDFs (`gdocs` + `gdrive` + `scripts/verify-resume-pdf.mjs`)

1. Write the MIT CAPD HTML resume to `<scratch>/<name>.html` following `skills/tailor-application/references/resume-layout.md`.
2. Run the bundled helper to upload the HTML as a Google Doc, tighten spacing/margins/heading borders via `gdocs` API batch updates, export PDF, verify Times New Roman with `pdffonts`, and report page count + words per page:
   ```bash
   node <plugin-root>/scripts/verify-resume-pdf.mjs build \
     --html <scratch>/resume.html \
     --name "<Job Ref><Company> - <Role>" \
     --folder <DAY_FOLDER_ID> \
     --scratch <scratch>
   ```
3. Visually inspect every page of the exported PDF with `read_file` to confirm exact 1-full-page or 2-full-page fill (90%+ of last page used, ~450–550 words/page).
4. Once verified, upload the final PDF with `gdrive mutate upload <scratch>/<name>.pdf --parent <DAY_FOLDER_ID>` (leaving conversion off so it stays `application/pdf`). Never overwrite existing PDFs—append ` (v2)`, ` (v3)` if needed.
5. For `- Analysis`, `- Resume Review`, `- JD`, and `Weekly job search review` Google Docs: write markdown to `<scratch>/<doc>.md`, create a paged Google Doc with `gdocs mutate import-md <scratch>/<doc>.md --title "<Title>" --pageless=false --auto-fit-tables`, move it into the target Drive folder with `gdrive mutate mv <DOC_ID> <FOLDER_ID>`, and capture its clickable URL from the command output (`gdocs readonly get-url <DOC_ID>`).

---

## 4. Gmail (`gmail` CLI — `inbox-sweep`)

- Run the exact queries from `skills/inbox-sweep/references/email-rules.md`:
  ```bash
  gmail readonly search "<query>" --max 50
  gmail readonly read "<query>" --max 10
  gmail readonly get-thread <THREAD_ID>
  ```
- **Thread links:** `https://mail.google.com/mail/u/0/#all/<THREAD_ID>`.
- **Message-level labeling (`Applied` / `Rejection`):**
  ```bash
  gmail readonly labels
  gmail mutate create-label "Applied"      # only if missing
  gmail mutate add-label <MESSAGE_ID> <LABEL_ID>
  ```
  Always label the specific **message**, never the whole thread (matching `email-rules.md`).
- **Draft replies only:**
  Write draft body to `<scratch>/draft.txt`, then run:
  ```bash
  gmail mutate create-draft --message <MESSAGE_ID> --body-file <scratch>/draft.txt
  ```
  Never call `send`, `reply`, `forward`, `send-draft`, `send-with-attachment`, `trash`, `archive`, or `delete-draft`. Both `AGY_UNATTENDED` and this plugin's `hooks.json` hard-block those commands.

---

## 5. LinkedIn & `collector.js` (`chrome-devtools-plugin`)

Use Chrome DevTools MCP (`chrome-devtools-plugin`) attached to the user's running Chrome (default profile signed into LinkedIn):

1. **Open one new tab** at `https://www.linkedin.com/jobs/` and check for any sign-in, CAPTCHA, or security verification page. If seen, **stop immediately** and notify the user.
2. Wait 2 seconds, then navigate that same tab to `https://www.linkedin.com/robots.txt`.
3. Read `<plugin-root>/skills/linkedin-daily-job-scan/references/collector.js` and evaluate it in the tab via `evaluate_script` (confirm `"JSA ready"`).
4. Execute `JSA.start(...)` and poll `await JSA.wait(40)` until `running` is `false` (same `localStorage` budget: `max_linkedin_requests` = 250 per 6h, 2s wait per request, 8h cooldown on 429).
5. Extract results in clean chunks via `evaluate_script` (e.g., `JSA.rows(found, offset, 100)` or `JSA.postingRows(0, 25)`), save directly to `<scratch>/`, and write to Google Sheets via `node <plugin-root>/scripts/gsheets-batch.mjs`—no clipboard pasting required.
6. Verify the last written row in `All jobs`, then call `JSA.commit()` (or `JSA.postingsSaved()` for `Job Postings`).
7. Close only the tab(s) opened by this run. Never touch the user's existing tabs.

---

## 6. Headless Node.js Helpers (No Chrome Needed)

- **Public ATS Job Boards (Greenhouse / Lever / Ashby):**
  Run `node <plugin-root>/scripts/fetch-boards.mjs` instead of opening Chrome for `Companies of Interest` board sweeps (`JSA.openings`) and `JSA.fetchBoards`. It executes the exact board-fetching code from `collector.js` inside Node.js.
- **Public Government Filings (DOL PERM & Canada LMIA):**
  Run `node <plugin-root>/scripts/lookup-filings.mjs --kind perm|lmia --companies <json-file>` to run `filings.js` natively in Node.js.
- **USCIS H-1B Employer Data Hub (`sponsors.js`):**
  Because USCIS's Tableau view requires browser session cookies (`credentials: 'include'`), continue running `sponsors.js` in a Chrome DevTools tab when updating `Sponsors`.

---

## 7. Parallel Subagents (`invoke_subagent`)

- **Bulk job scoring (`score-jobs`):**
  1. Export waiting postings and CV/settings into `<scratch>/scoring/batch-1.txt`, `batch-2.txt`, `batch-3.txt` (about 25 jobs per file) and `<scratch>/scoring/cv-context.md`.
  2. Launch up to `parallel_scoring` (max 3) concurrent `job-scorer` subagents via `invoke_subagent` with `TypeName: "job-scorer"` and `Model: "flash"` (or `"pro"` if `Settings` specifies `pro`).
  3. Validate every returned TSV line (all IDs present once, sub-scores sum to total unless capped at 40, dealbreakers intact), add rank bonus, and write each batch to `All jobs` via `gsheets-batch.mjs`.
- **Top-10 document pipeline (`daily-application-pipeline`):**
  1. Gather JDs in the main run first (from `Job Postings` or Chrome DevTools), so no subagent touches Chrome/LinkedIn.
  2. Launch up to 2 concurrent `resume-tailor` subagents via `invoke_subagent` with `TypeName: "resume-tailor"` and `Model: "pro"` (or `"inherit"` when already on the flagship model).
  3. Collect returned links and scores; never load full generated Docs back into the parent run.
