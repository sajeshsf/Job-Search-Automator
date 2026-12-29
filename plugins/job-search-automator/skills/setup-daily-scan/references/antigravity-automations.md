# Scheduling the Autopilot in Google Antigravity

This guide is the Antigravity counterpart to `chrome-shortcuts.md`. Instead of manually copy-pasting Claude in Chrome shortcuts, Antigravity schedules recurring runs via local cron sidecars under `~/.gemini/config/sidecars/<sidecar-id>/sidecar.json` (using `"builtin": "schedule"` and `agentapi new-conversation`).

## The Four Schedules

Replace `<IANA_TZ>` with the user's IANA time zone (for example `America/Los_Angeles` or `Asia/Kolkata`, never `PST` or `+05:30`), `<MASTER_URL>` with their `Job Search Master` spreadsheet URL, and `<PLUGIN_ROOT>` with the absolute path to the installed `job-search-automator` plugin directory.

| Sidecar ID | Display Name | Default Cron (`CRON_TZ=<IANA_TZ>`) | Model | Needs Chrome? |
| :--- | :--- | :--- | :--- | :--- |
| `jsa-evening` | Job Search Evening Scan | `0 20 * * *` | `pro` | Yes (`chrome-devtools-plugin` on local Chrome) |
| `jsa-late-read` | Job Search Late Postings Read | `30 2 * * *` *(omit if PC sleeps)* | `flash` | Yes (`chrome-devtools-plugin` on local Chrome) |
| `jsa-analysis` | Job Search Analysis & Resumes | `0 0-7,10,12,14,16,18,23 * * *` | `pro` *(fans out `job-scorer` on `flash`)* | **No (100% headless)** |
| `jsa-housekeeping` | Job Search Morning Housekeeping | `0 9 * * *` | `pro` | **No (100% headless)** |

---

## Sidecar Templates

Create each file under `~/.gemini/config/sidecars/<sidecar-id>/sidecar.json`. Use snake_case fields (`restart_policy: "always"`, `display_name`, `agent_permissions.access_grants`) and keep `args` in the exact positional format `["CRON_TZ=<IANA_TZ> <cron>", "agentapi", "new-conversation", "--model=<tier>", "--", "<prompt>"]`.

### 1. Evening Scan (`~/.gemini/config/sidecars/jsa-evening/sidecar.json`)

```json
{
  "builtin": "schedule",
  "args": [
    "CRON_TZ=<IANA_TZ> 0 20 * * *",
    "agentapi",
    "new-conversation",
    "--model=pro",
    "--",
    "Scheduled job search evening run. Don't wait for answers. My time zone: <IANA_TZ>. My master sheet: <MASTER_URL>. Run the job-search-automator daily-autopilot skill (Steps 1 to 3: Companies of Interest via node <PLUGIN_ROOT>/scripts/fetch-boards.mjs, LinkedIn searches via chrome-devtools-plugin with collector.js, save full postings, and Friday review if due). Never apply, message, connect, follow, or save anything on LinkedIn. Never send an email: Gmail drafts only."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Evening Scan",
  "description": "Daily at 20:00 (<IANA_TZ>): scans Companies of Interest and LinkedIn, saves full postings to Drive, and runs the Friday weekly review.",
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
      "command(node <PLUGIN_ROOT>/scripts/fetch-boards.mjs)",
      "command(node <PLUGIN_ROOT>/scripts/lookup-filings.mjs)",
      "command(node <PLUGIN_ROOT>/scripts/gsheets-batch.mjs)"
    ]
  }
}
```

### 2. Late Postings Read (`~/.gemini/config/sidecars/jsa-late-read/sidecar.json`)

Optional: omit if the computer is off at night.

```json
{
  "builtin": "schedule",
  "args": [
    "CRON_TZ=<IANA_TZ> 30 2 * * *",
    "agentapi",
    "new-conversation",
    "--model=flash",
    "--",
    "Scheduled job search late read: only save the postings still missing (daily-autopilot Step 2 item 3). Don't wait for answers. My time zone: <IANA_TZ>. My master sheet: <MASTER_URL>. Use chrome-devtools-plugin with collector.js and gsheets/gdrive CLIs. Never apply, message, connect, follow, or save anything on LinkedIn."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Late Postings Read",
  "description": "Daily at 02:30 (<IANA_TZ>): saves full postings left over after the evening LinkedIn request budget resets.",
  "agent_permissions": {
    "access_grants": [
      "command(gdrive readonly)",
      "command(gsheets readonly)",
      "command(gsheets mutate batch)",
      "command(gsheets mutate write)",
      "command(gsheets mutate append)",
      "command(node <PLUGIN_ROOT>/scripts/fetch-boards.mjs)",
      "command(node <PLUGIN_ROOT>/scripts/gsheets-batch.mjs)"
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
    "Scheduled job search analysis run. Don't wait for answers. My time zone: <IANA_TZ>. My master sheet: <MASTER_URL>. Run the job-search-automator daily-autopilot skill, Analysis runs section only. Work from saved postings using gsheets, gdrive, and gdocs CLIs (no Chrome required). Fan out up to 3 job-scorer subagents on model flash for batch scoring, and run resume-tailor on model pro for the first pipeline_n Top jobs. If nothing is waiting, end at once with no message. Never apply and never send email."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Analysis & Resumes",
  "description": "Hourly overnight (23:00–07:00) and every 2h daytime (10:00–18:00) (<IANA_TZ>): scores waiting jobs and prepares Top 10 MIT CAPD resumes and analyses.",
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
      "command(gdocs mutate format-paragraph)",
      "command(node <PLUGIN_ROOT>/scripts/gsheets-batch.mjs)",
      "command(node <PLUGIN_ROOT>/scripts/verify-resume-pdf.mjs)",
      "command(pdffonts)",
      "command(pdftotext)"
    ]
  }
}
```

### 4. Morning Housekeeping (`~/.gemini/config/sidecars/jsa-housekeeping/sidecar.json`)

Runs completely headless (no Chrome required). Note that `gmail mutate send`, `reply`, `forward`, `trash`, `archive`, and `delete-draft` are **never** granted here and are additionally hard-blocked by `AGY_UNATTENDED` and this plugin's `hooks.json`.

```json
{
  "builtin": "schedule",
  "args": [
    "CRON_TZ=<IANA_TZ> 0 9 * * *",
    "agentapi",
    "new-conversation",
    "--model=pro",
    "--",
    "Scheduled job search housekeeping run. Don't wait for answers. My time zone: <IANA_TZ>. My master sheet: <MASTER_URL>. Run the job-search-automator daily-autopilot skill, Housekeeping section only (inbox-sweep via gmail CLI + network-tracker via search_web and gsheets CLI). Never send, archive, trash, or delete any email: Gmail drafts and Applied/Rejection labels only. Never contact anyone on LinkedIn."
  ],
  "restart_policy": "always",
  "display_name": "Job Search Morning Housekeeping",
  "description": "Daily at 09:00 (<IANA_TZ>): sweeps Gmail for application updates (labels + reply drafts only) and adds leaders to Network Tracker.",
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
      "command(node <PLUGIN_ROOT>/scripts/gsheets-batch.mjs)"
    ]
  }
}
```

---

## Enablement & Verification Flow

1. **All newly created sidecars start DISABLED.** Never edit `~/.gemini/config/config.json` or call mutation RPCs to enable them automatically.
2. After writing each `sidecar.json`, surface its disabled state prominently and render `<automation-card sidecar-id="<sidecar-id>"></automation-card>` on its own line so the user can review permissions and click **Enable**.
3. Offer a single interactive test run first to verify all `access_grants` (including any `mcp(chrome-devtools/...)` grants discovered during the evening scan test) before the user enables the schedule.
4. For **Refill** ("I applied to Acme", "the Acme job is closed"), no sidecar or shortcut is needed—simply tell Antigravity in any chat to trigger the `daily-autopilot` Refill section.
