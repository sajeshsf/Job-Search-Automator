---
name: "employer-list"
description: "Keeps the list of companies to watch, such as visa sponsors. Use for \"add Acme to my companies of interest\", \"which employers should I watch?\" or \"fill my company list\"."
---

# Employer List

Keep the `Companies of Interest` file: the employers whose openings are looked up first. The user can name them, and for a user who needs a work permit the list also fills itself with companies whose public record shows they sponsor.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, and `${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md` for the file's columns and its two groups.

## When the user names companies
Add each one that isn't there (match names without `Inc`, `LLC` and the like), with Search blank, which means yes. To drop one, set its Search to `no`; delete a row only when the user asks for that. Without a sheet, keep the list in the chat as a table with the same columns, and offer the file once.

## Filling it from the jobs found
Only when `work_authorization` says the user needs a permit, and only from public counts: the master sheet's `Sponsors` tab, which `sponsor-lookup` fills. A company without a row there has no known count: leave it out, never guess. If `sponsor-lookup` is available and hasn't run for the new companies, run it first.

Take the companies of matching jobs that aren't in the file yet:
- **US jobs,** when the user needs sponsorship for the US: add each company with both H-1B approvals and PERM filings above 0. Where the PERM count is missing, add those with 10 or more H-1B approvals and leave PERM filings blank.
- **Jobs in Canada,** when `locations` includes a place in Canada and the user needs a work permit there: add each company with a positive LMIA in the latest 4 quarters. An LMIA is the labour market assessment most Canadian employers need before they can hire a foreign worker.

If a company is in the file already, only fill its blank or older counts. Never add a staffing agency, and never add back a company the user removed: `Sponsors` still has it, which is how to tell. If the file is missing, create it, with the companies in `Sponsors` that qualify.

Return one line: companies added, and to which group.
