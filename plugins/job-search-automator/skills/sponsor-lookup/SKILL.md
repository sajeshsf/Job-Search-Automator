---
name: "sponsor-lookup"
description: "Looks up a company's visa sponsorship record in public US and Canadian government data. Use for \"does Acme sponsor H-1B?\", \"check sponsors for my jobs\" or \"who has LMIAs?\"."
---

# Sponsor Lookup

Say how likely an employer is to sponsor a work permit, from public government counts: H-1B approvals (USCIS), green card filings (US Department of Labor), and LMIAs, including the Global Talent Stream (Government of Canada).

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`. The data needs no sign-in. Send nothing about the user to these sites.

## Which companies
- **The user names them:** look up those, whatever Settings say.
- **In a run:** only when `work_authorization` says the user needs a permit. Take the companies of new jobs whose title matches, and the companies of open scored jobs, that have no current row in the master sheet's `Sponsors` tab. With none, end.

## Look up
Follow `references/sponsor-lookup.md`. It needs a browser that can run a script in the page. Without one, use the rows that exist; for a few companies in a chat, one web search each for a page that quotes the official counts, with its name and date.

## Give the result
In a sheet, save each company's row in `Sponsors`. In a chat, a table: `Company | H-1B approvals | of them transfers | PERM filings | Canada LMIAs | Global Talent Stream | Year`. Name the legal employer names that were matched.

Say what the numbers mean and don't mean: a record is a sign that a company sponsors, not a promise for this job. `none found` means unknown, not "doesn't sponsor". This isn't legal advice.
