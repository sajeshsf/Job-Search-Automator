# H-1B sponsor lookup

Few postings mention sponsorship, so a silent posting says little. The company's record says more: USCIS publishes every employer's H-1B approvals in its H-1B Employer Data Hub. Use this only when `work_authorization` names H-1B, for US jobs. The data is public and needs no sign-in. Send nothing about the user to the site.

## Reuse first
Read the master sheet's `Sponsors` tab (columns in `sheet-and-notification.md`; create it if missing). Match companies as the company part of the repost key does. The `Companies of Interest` file (`${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md`) holds the same record: for a company with a number in `H-1B filings` there and no row in `Sponsors`, take that number and its US year as the approvals, and don't look the company up again. A recruiter or job site can share a name with an employer: when the description says it was posted for another company ("X is collaborating with Y to connect them with..."), use that company's record, or no points when it isn't named. Look up only companies in neither, with no row, or whose Fiscal year is older than the latest full one (US fiscal years end on September 30). If every company has a current row, skip the steps below.

## Look up
1. Open one new tab at `https://bigdataanalyticspub-sb.uscis.dhs.gov/views/H1BEmployerDataHub-Final/H1BPublic?:embed=y` and wait until the table shows.
2. Run `sponsors.js` in that tab with `javascript_tool`, the whole file, the same way as `collector.js`.
3. `SPON.load(<latest full fiscal year>)`, then `await SPON.wait(38)` until `state` is `ready`. It reads the whole year (about 100 MB, about 40 seconds) once and keeps only counts. If it fails with `no rows`, load the year before.
4. `SPON.show(SPON.find([<company names>]))`, then `get_page_text`. Each line gives the exact match, then employers whose name starts with the company's name, with total approvals, transfers (a change of employer, the kind someone who already holds H-1B needs) and new hires.
5. Close the tab.

## Green card filings
A company that also files for green cards is a stronger sponsor. No list of I-140 petitions by employer was found: USCIS counts them by class and country. The step before most of them is public, though: the Department of Labor publishes every PERM labor certification with the employer's name. Call the number PERM filings, never I-140 approvals.

Do this for companies with H-1B approvals and a blank or older `PERM filings` cell:
1. Open one new tab at `https://www.dol.gov/agencies/eta/foreign-labor/performance` and run `filings.js` in it, the whole file.
2. `FILINGS.load('perm')`, then `await FILINGS.wait(38)` until `state` is `ready`. It reads the newest full-year PERM file linked on the page and counts certified cases. If it fails with `no perm file linked on this page`, look for the PERM disclosure file on the page and run `FILINGS.load('perm', ['<its link>'])`.
3. `FILINGS.show(FILINGS.find([<company names>]))`, then `get_page_text`. Close the tab.

(Tested on a file made to the published FY2026 record layout, 2026-12-23, not yet on the live page.) If it fails after one retry, leave the cells blank and note `PERM lookup failed` in the Runs row.

Companies with H-1B approvals and PERM filings both above 0 go into the `Companies of Interest` file (`${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md`), whose openings and jobs come first. PERM filings give no points: the sponsorship points stay as `two-pass-scoring.md` has them.

## Canadian employers (LMIA)
Only when `locations` includes a place in Canada and the user needs a work permit there, and only for companies of jobs in Canada. Employment and Social Development Canada publishes every quarter which employers got a positive LMIA, by program stream, occupation and place. One of the streams is the Global Talent Stream. The data is public and needs no sign-in. Personal names are left out, so a very small employer can be missing.

Do this for companies with a blank or older `Canada latest quarter`:
1. Open one new tab at `https://open.canada.ca/data/en/dataset/90fed587-1364-4f33-a9ee-208181dc0b97` and run `filings.js` in it, the whole file.
2. `FILINGS.load('lmia')`, then `await FILINGS.wait(38)` until `state` is `ready`. It reads the newest 4 quarters linked on the page and adds up the approved LMIAs per employer.
3. `FILINGS.show(FILINGS.find([<company names>]))`, then `get_page_text`: LMIAs, and how many of them are in the Global Talent Stream. Close the tab.

The download links lead to another host, which may refuse a script in the page (`Failed to fetch`). In a session with a shell and network access, run the same file with node instead: load it, call `FILINGS.load('lmia', [<the 4 file links>])`, `await FILINGS.wait(300)`, then `FILINGS.find([...])`. If neither works, leave the cells blank, note `LMIA lookup failed` in the Runs row and go on: companies already in the file keep their group. (Tested on files made in the expected layout, 2026-12-23, not yet on the real ones.)

LMIAs give points only to jobs in Canada (the levels in `two-pass-scoring.md`), and they decide which jobs are looked for and read first. An employer without an LMIA may still hire foreign workers through an LMIA-exempt permit, so never call a job in Canada a dealbreaker for a missing LMIA.

## Choose the match
- Take the exact match. Add "starts with" employers only when they are clearly the same employer (`OpenAI` and `OPENAI OPCO LLC`, `Amazon` and `AMAZON WEB SERVICES INC`), and add up their counts.
- A short or common name (`Mill`, `Axiom`, `Apex`) matches unrelated companies. Check the industry and place in the JD, and when it isn't clear, treat the company as not found.
- Many companies file under a legal name that differs from their brand. If the JD states the legal name, look that up too.
- Staffing agencies, recruiters and hidden employers (`Stealth`, "our client"): never use the agency's own record. Treat as not found, unless the JD names the client.

## Save
Append one row per company to `Sponsors`: company as listed, approvals, transfers, new hires, fiscal year, the matched names, today's date, the PERM filings with their fiscal year, and the Canadian counts with their latest quarter. Not found: `0`, with `none found` in Matched names. Then set the points from `two-pass-scoring.md` and write Y, such as `visa 6 (57 approvals FY2026)`.

Whenever a company's row is added or refreshed, also update Y on its other open Deep rows in `All jobs`, keeping their `fresh` part and any `visa <n> (posting)`.

## If it doesn't work
If the page or script fails after one retry, use the rows already in `Sponsors`, give posting points only for the rest, and note `sponsor lookup failed` in the Runs row. Never guess a company's record from memory. The next run looks up the missing companies among the open jobs in `Top jobs`.
