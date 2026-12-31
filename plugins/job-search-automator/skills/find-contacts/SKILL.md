---
name: "find-contacts"
description: "Finds people to reach out to about a job: hiring manager, team leader, recruiter, own connections. Use for \"who is the hiring manager?\" or \"find contacts for my top jobs\". Never contacts anyone."
---

# Find Contacts

Find the people the user could reach out to about each top job: the person who will decide (hiring manager or the team's leader) and the person who runs the hiring (recruiter or talent partner). Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`: never stop to ask. In a Claude in Chrome shortcut, only the browser is available: read the pages and the sheet through the browser, as `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` describes.

## Hard rules
- **Read only.** Never connect, message, InMail, follow, endorse, react, save or "request" anything on LinkedIn or any other site. Never send an email, and never write a draft unless the user asks for one.
- **LinkedIn only when `linkedin_search` is `on`** in Settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`; a sheet that has `search` rows but no `linkedin_search` row counts as `on`), or the user asks for it in this chat. Without it, use the web sources only.
- **Don't open LinkedIn profiles.** Opening a profile tells the person who looked. Read names, titles and profile links from the job page, search results and company pages instead. Open a profile only when the user asks about that one person.
- **Public pages only.** Never sign up, sign in, start a trial, unlock a paid contact, or pass a captcha on a third-party site. If a site asks for any of these, skip it.
- **No guessing.** Write only people a page names, with the title the page gives. Never guess an email address, phone number or a title. If a page might be out of date (an old news item), say so.
- **No personal details** beyond name, work title, company and a public profile or page link. Skip home addresses, personal phones and personal emails even when a site shows them.
- Stop at any LinkedIn sign-in, captcha or verification page and report it.
- In the sheets (`${CLAUDE_PLUGIN_ROOT}/references/files.md`), write only `All jobs` columns AN (Contacts), J (Connection), F (Apply type, only to `Referral`), AJ (Was, the type it replaces) and the Runs row, and new rows in `Connections`; in `Postings`, only the Hiring contact. Top jobs is a read-only view of `All jobs`.

## Step 1: Choose the jobs
**In a chat without a sheet,** take the job or company the user names, do Steps 2 to 4 for it, and give the people as a table: Name, Title, Why them, Link, Source. The rest of this file is about the sheet.

If the user named jobs, use those, and refresh their Contacts even if AN is filled. Otherwise read the master `Top jobs` view and take, from its first `contacts_n` rows (Settings, default 10), the jobs whose Contacts (AN, read in `All jobs`) are blank. With none, end without a Runs row.

Group the jobs by company: one company's people are looked up once and used for each of its jobs (a staffing agency's jobs are not grouped, see `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`). From each job, note the title, team or function (data, payments, platform, design...), location, and whether the poster is a staffing agency.

## Step 2: Look for a connection first
A first-degree connection who works at the company can refer the user, which beats any cold application. For each company, open one LinkedIn people search limited to first-degree connections, as `references/sources.md` describes. When it shows someone whose headline or listed job says they work there now, write their profile link in Connection (J) of each of the company's jobs in the list, add them to the `Connections` tab, and mark the company's open jobs `Referral`, as `${CLAUDE_PLUGIN_ROOT}/references/referrals.md` says. When the user wants the request written, follow "The note to the friend" there: it always carries the resume's Drive link. A company already in the tab with someone to ask needs no search. With several, take the one closest to the role's team, then the most senior, and list the others in Contacts. With none, leave J and F as they are. Never write anyone in J who isn't a first-degree connection. Skip this for a staffing agency, and when LinkedIn can't be used in this run: then leave J blank and note it in the Runs row, so a later run with Chrome does it.

## Step 3: Search, in this order
Work through the sources in `references/sources.md`, stopping for a job once it has 3 good people (score 4 or 5) or the source list ends. At most 6 page loads per company, one page at a time. On LinkedIn, wait 2 seconds after every page load, click and scroll (`${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`, Pace on LinkedIn).
1. The job poster in the job's `Postings` row (Hiring contact, see `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`). Only when that is blank, open the LinkedIn job page once for "Meet the hiring team" or the job poster, and write what it shows, or `None shown <YYYY-MM-DD>`, in that cell, so the page is never opened again for this.
2. LinkedIn people search at the company, for the team's manager and for the recruiter.
3. Web search (the search engine's results page only), for the team's leader and the company's recruiters.
4. The company's own pages: team, leadership, about, press releases, engineering blog.
5. Public org-chart and news pages, read only as far as they show without signing in.

For a staffing agency job, the agency recruiter who posted it is the contact; the client is unknown, so don't search for its managers.

## Step 4: Score and choose
Score each person 1 to 5 for how much reaching out could help, as `references/sources.md` describes (5: the job poster or the role's hiring manager; 4: the recruiter for this function, or the leader the role reports to; 3: a likely manager of the team; 2: another recruiter at the company; 1: a peer in the same function). Drop anyone whose page says they left the company. Keep the best 3, with at most 2 recruiters, breaking ties by how sure the source is, then seniority.

## Step 5: Write
Follow `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`. Write Contacts (AN) as up to 3 people separated by ` · `:
`Name (Title) – score – link – via <source>`
where `<source>` is `job page`, `LinkedIn search`, `web search`, `company site`, `news <YYYY-MM>` or the site's name. When nothing good is found, write `None found <YYYY-MM-DD>` so the job isn't searched again every run (the user can clear it to search again).

## Step 6: Record and report
Append a Runs row with Type `Contacts`: date, time, `Success` (or `Stopped: <reason>`), jobs with contacts written, and notes (jobs searched, people found, `None found` count, sources skipped because they asked to sign in).

Report one line per job: company, role and the names with their scores. Remind the user that nothing was sent and that they reach out themselves.
