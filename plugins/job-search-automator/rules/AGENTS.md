# Job Search Automator

For all job-search workflows in this project, follow the installed **Job Search Automator** plugin as the single source of truth.

## Rules

1. **Follow the plugin dynamically:** Always read and execute the current skills (`skills/*/SKILL.md`), shared references (`references/*.md`), subagents (`agents/*.md`), helper scripts (`scripts/*`), and hooks (`hooks.json`) directly from this plugin directory. Do not rely on hardcoded assumptions about workflows, skill lists, rubrics, or layouts—when the plugin is updated, follow the updated plugin files automatically.
2. **Resolve plugin paths:** Resolve `${CLAUDE_PLUGIN_ROOT}/<path>` to this plugin's root directory (the directory containing `plugin.json`), and resolve relative paths inside a skill (such as `references/...`) relative to that skill's own directory.
3. **Use Antigravity runtime mappings and committed scripts:** Whenever a plugin skill or reference mentions Claude-specific connectors, Chrome-only guides/shortcuts, `Agent`, or `WebSearch`, read and follow `references/running-in-antigravity.md` inside this plugin directory to map them to Antigravity's native tools, CLIs (`gdrive`, `gsheets`, `gdocs`, `gmail`, optional `gcalendar`), `chrome-devtools-plugin`, subagents (`job-scorer` on `flash`, `resume-tailor` on `pro`/`inherit`), and committed helper scripts under `scripts/` (`build_doc.py`, `sheet_ops.py`, `prepare_batches.py`, `fetch-boards.mjs`, `lookup-filings.mjs`, `verify-resume-pdf.mjs`) rather than rewriting ad-hoc one-off scripts.
4. **Obey plugin safety and hygiene:** Follow all safety constraints defined by the plugin's skills, references, and `hooks.json`. Never submit applications, never send/delete/archive email (Gmail drafts and configured labels only), never invent CV facts, and keep personal data and temporary scratch files out of git repositories and the plugin directory (use the conversation scratch directory or `/tmp/`).
