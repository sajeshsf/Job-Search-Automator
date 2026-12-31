# Scheduling the Autopilot in Google Antigravity

This guide is the Antigravity counterpart to `chrome-shortcuts.md` for `v0.38.0+` (32 small skills, `recipe_*` rows in `Config → Settings`, and the four-sheet layout in `references/files.md`). Antigravity schedules recurring runs via local cron sidecars under `~/.gemini/config/sidecars/<sidecar-id>/sidecar.json` (`"builtin": "schedule"` + `CRON_TZ` + `agentapi new-conversation`).

## The Four Schedules

Replace `<IANA_TZ>` with the user's IANA time zone (for example `America/Los_Angeles`), `<JOBS_URL>` with their `Jobs` (or legacy `Job Search Master`) spreadsheet URL, and `<PLUGIN_ROOT>` with the absolute path to the installed `job-search-automator` plugin directory.

| Sidecar ID | Display Name | Default Cron (`CRON_TZ=<IANA_TZ>`) | Recipe Row (`Config → Settings`) | Model | Needs Chrome? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `jsa-evening` | Job Search Evening Scan | `0 20 * * *` | `recipe_evening` (+ `recipe_weekly` Fridays) | `pro` | Only if `linkedin_search` is `on` or `sponsors.js` runs |
| `jsa-late-read` | Job Search Late Postings Read | `30 2 * * *` *(omit if PC sleeps)* | `save-postings` | `flash` | Only if LinkedIn postings remain |
| `jsa-analysis` | Job Search Analysis & Resumes | `0 0-7,10,12,14,16,18,23 * * *` | `recipe_night` / `recipe_day` | `pro` *(fans out `job-scorer` on `flash`)* | **No (100% headless)** |
| `jsa-housekeeping` | Job Search Morning Housekeeping | `0 9 * * *` | `recipe_housekeeping` | `pro` | **No (100% headless)** |

---

## Sidecar Templates

Create each file under `~/.gemini/config/sidecars/<sidecar-id>/sidecar.json`. Use snake_case fields (`restart_policy: "always"`, `display_name`, `agent_permissions.access_grants`) and the exact positional `args` format `["CRON_TZ=<IANA_TZ> <cron>", "agentapi", "new-conversation", "--model=<tier>", "--", "<prompt>"]`.

### 1. Evening Run (`~/.gemini/config/sidecars/jsa-evening/sidecar.json`)

```json
{
  "builtin": "schedule",
  "args": [
    "CRON_TZ=<IANA_TZ> 0 20 * * *",
    "agentapi",
    "new-conversation",
    "--model=pro",
    "--",
    "Scheduled job search evening run. Don't wait for answers. My time zone: <IANA_TZ>. My Jobs sheet: <JOBS_URL>. Follow the job-search-automator daily-autopilot skill for the evening recipe (recipe_evening, plus recipe_weekly on Fridays) using references/running-in-antigravity.md and the committed scripts in <PLUGIN_ROOT>/scripts/. Use chrome-devtools-plugin only if linkedin_search is on or sponsors.js is due. Never apply, message, connect, follow, or save anything on LinkedIn. Never send an email."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Evening Scan",
  "description": "Daily at 20:00 (<IANA_TZ>): runs recipe_evening (boards, optional LinkedIn scan, sponsors, postings) and recipe_weekly on Fridays.",
  "agent_permissions": {
    "access_grants": [
      "command(gdrive readonly)",
      "command(gdrive mutate mkdir)",
      "command(gdrive mutate upload)",
      "command(gdrive mutate mv)",
      "command(gsheets readonly)",
      "command(gsheets mutate batch)",
      "command(gsheets mutate write)",
      "command(gsheets mutate append)",
      "command(gdocs readonly)",
      "command(gdocs mutate import-md)",
      "command(gdocs mutate replace)",
      "command(node <PLUGIN_ROOT>/scripts/fetch-boards.mjs)",
      "command(node <PLUGIN_ROOT>/scripts/lookup-filings.mjs)",
      "command(python3 <PLUGIN_ROOT>/scripts/sheet_ops.py)"
    ]
  }
}
```

### 2. Late Postings Read (`~/.gemini/config/sidecars/jsa-late-read/sidecar.json`)

Optional: omit if the computer sleeps overnight or `linkedin_search` is `off`.

```json
{
  "builtin": "schedule",
  "args": [
    "CRON_TZ=<IANA_TZ> 30 2 * * *",
    "agentapi",
    "new-conversation",
    "--model=flash",
    "--",
    "Scheduled job search late read: run save-postings only for remaining postings without a saved copy. Don't wait for answers. My time zone: <IANA_TZ>. My Jobs sheet: <JOBS_URL>. Follow references/running-in-antigravity.md. Never apply, message, connect, follow, or save anything on LinkedIn."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Late Postings Read",
  "description": "Daily at 02:30 (<IANA_TZ>): saves postings left over after the evening LinkedIn request budget resets.",
  "agent_permissions": {
    "access_grants": [
      "command(gdrive readonly)",
      "command(gsheets readonly)",
      "command(gsheets mutate batch)",
      "command(gsheets mutate write)",
      "command(gsheets mutate append)",
      "command(node <PLUGIN_ROOT>/scripts/fetch-boards.mjs)",
      "command(python3 <PLUGIN_ROOT>/scripts/sheet_ops.py)"
    ]
  }
}
```

### 3. Night & Daytime Analysis (`~/.gemini/config/sidecars/jsa-analysis/sidecar.json`)

Runs completely headless (no Chrome required). Omit daytime hours (`10,12,14,16,18`) if `day_batch` is `0`.

```json
{
  "builtin": "schedule",
  "args": [
    "CRON_TZ=<IANA_TZ> 0 0-7,10,12,14,16,18,23 * * *",
    "agentapi",
    "new-conversation",
    "--model=pro",
    "--",
    "Scheduled job search analysis run. Don't wait for answers. My time zone: <IANA_TZ>. My Jobs sheet: <JOBS_URL>. Follow the job-search-automator daily-autopilot skill, Analysis runs section (recipe_night during night_start..night_end, recipe_day otherwise) using references/running-in-antigravity.md. Use scripts/sheet_ops.py and scripts/prepare_batches.py; fan out up to 3 job-scorer subagents on model flash for dealbreakers+scoring; run resume-tailor on model pro for Top 10 resumes, cover letters (Resume+CL/referrals), and unified Metadata pages. End immediately with no message if nothing is waiting. Never apply and never send email."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Analysis & Resumes",
  "description": "Hourly overnight (23:00–07:00) and every 2h daytime (10:00–18:00) (<IANA_TZ>): scores waiting jobs and prepares Top 10 MIT CAPD resumes, cover letters, and Metadata pages.",
  "agent_permissions": {
    "access_grants": [
      "command(gdrive readonly)",
      "command(gdrive mutate mkdir)",
      "command(gdrive mutate upload)",
      "command(gdrive mutate mv)",
      "command(gdrive mutate trash)",
      "command(gsheets readonly)",
      "command(gsheets mutate batch)",
      "command(gsheets mutate write)",
      "command(gsheets mutate append)",
      "command(gdocs readonly)",
      "command(gdocs mutate import-md)",
      "command(gdocs mutate batch)",
      "command(gdocs mutate replace)",
      "command(gdocs mutate format-paragraph)",
      "command(python3 <PLUGIN_ROOT>/scripts/sheet_ops.py)",
      "command(python3 <PLUGIN_ROOT>/scripts/prepare_batches.py)",
      "command(python3 <PLUGIN_ROOT>/scripts/build_doc.py)",
      "command(node <PLUGIN_ROOT>/scripts/verify-resume-pdf.mjs)",
      "command(pdffonts)",
      "command(pdftotext)"
    ]
  }
}
```

### 4. Morning Housekeeping (`~/.gemini/config/sidecars/jsa-housekeeping/sidecar.json`)

Runs completely headless (no Chrome required). Outbound `gmail mutate send`/`reply`/`forward`/`trash`/`archive`/`delete-draft` are never granted and are hard-blocked by both `AGY_UNATTENDED` and `hooks.json`.

```json
{
  "builtin": "schedule",
  "args": [
    "CRON_TZ=<IANA_TZ> 0 9 * * *",
    "agentapi",
    "new-conversation",
    "--model=pro",
    "--",
    "Scheduled job search housekeeping run. Don't wait for answers. My time zone: <IANA_TZ>. My Jobs sheet: <JOBS_URL>. Follow the job-search-automator daily-autopilot skill, Housekeeping section (recipe_housekeeping: inbox-status, reply-drafts, network-tracker) using references/running-in-antigravity.md and scripts/sheet_ops.py. Label Gmail messages with Application, Shortlisted, and Rejection only, and save reply drafts only—never send, archive, trash, or delete email. Never contact anyone on LinkedIn."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Morning Housekeeping",
  "description": "Daily at 09:00 (<IANA_TZ>): runs recipe_housekeeping (inbox-status, reply-drafts, network-tracker) headlessly.",
  "agent_permissions": {
    "access_grants": [
      "command(gmail readonly)",
      "command(gmail mutate create-label)",
      "command(gmail mutate add-label)",
      "command(gmail mutate create-draft)",
      "command(gdrive readonly)",
      "command(gsheets readonly)",
      "command(gsheets mutate batch)",
      "command(gsheets mutate write)",
      "command(gsheets mutate append)",
      "command(gdocs mutate replace)",
      "command(python3 <PLUGIN_ROOT>/scripts/sheet_ops.py)"
    ]
  }
}
```

---

## Enablement & Verification Flow

1. **All newly created sidecars start DISABLED.** Never edit `~/.gemini/config/config.json` or call mutation RPCs to enable them automatically.
2. After writing each `sidecar.json`, state prominently that it is **DISABLED** and render `<automation-card sidecar-id="<sidecar-id>"></automation-card>` on its own line so the user can review permissions and click **Enable**.
3. Offer a single interactive test run first to verify all `access_grants` (including any `mcp(chrome-devtools/...)` grants if LinkedIn scanning is enabled) before enabling.
4. For **Refill / Applied** (`recipe_applied`: "I applied to Acme", "I asked Priya for a referral", "the Acme job is closed"), no sidecar is needed—just say it in any Antigravity chat.
