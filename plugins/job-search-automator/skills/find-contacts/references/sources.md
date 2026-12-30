# Contact sources and scoring

Read each source as far as it shows without signing in to anything new. Use the LinkedIn tab the run already has (the user's own session). Load pages one at a time, at most 6 per company, and wait 2 seconds after every page load, click and scroll on LinkedIn.

## 0. First-degree connections
One people search per company, with the first-degree filter:
`https://www.linkedin.com/search/results/people/?network=%5B%22F%22%5D&keywords=<company>`, plus `&currentCompany=%5B%22<company id>%22%5D` when the company id is known. Read the first page only: name, headline, current job as listed, profile link. Without the company id, count a person only when the headline or the listed current job names the company; a past job there doesn't count. A result page that shows people who aren't marked `1st` ignored the filter: use none of them.

## 1. LinkedIn job page
Use the Hiring contact saved in the `Job Postings` sheet. Open the job link only when that cell is blank, and save what you find there. Read "Meet the hiring team" (or "People you can reach out to") and the job poster: name, title, profile link. A poster whose title is a manager or leader in the role's function is usually the hiring manager (score 5). A poster who is a recruiter scores 4 when the role is in their function, else 2.

## 2. LinkedIn people search
Use the people search results page, not profiles:
`https://www.linkedin.com/search/results/people/?keywords=<words>&currentCompany=<company id>` when the company id is known (from the company page link), otherwise `keywords=<company> <words>`.
Run at most two searches per company:
- the team's leader: the role's function plus a manager word, for example `firmware manager`, `embedded director`, `head of platform`;
- the hiring side: `recruiter` or `talent` plus the function, for example `technical recruiter engineering`.
Read the first page of results only: name, headline (title), location, profile link. Prefer people in the job's location or region.

## 3. Web search
Use the search engine's results page in the browser (or the WebSearch tool outside a shortcut). Read only the result titles and snippets; open a result only when it is the company's own page or a news item. Queries, at most two per company:
- `"<company>" ("<function> manager" OR "head of <function>" OR "director of <function>")`
- `"<company>" ("technical recruiter" OR "talent acquisition") engineering`
Adding `site:linkedin.com/in` finds profile titles in the results without opening them. Never put the user's own name or details in a query.

## 4. Company site
The company's team, leadership or about page, press releases and engineering blog. A named VP or head of engineering, or a blog author who leads the team, scores 3 or 4.

## 5. Public org-chart and news pages
Org-chart sites (such as The Org), conference speaker pages, and news items about the team. Read only what shows without signing in. Contact-data sites that hide details behind a sign-up or payment are skipped. Note the date of a news item: someone named two years ago may have moved on.

## Scoring
| Score | Who |
|---|---|
| 5 | The job poster, or the person named as this role's hiring manager |
| 4 | The recruiter or talent partner for this function; the leader the role would report to |
| 3 | A likely manager of the team (same function and site, one level above the role) |
| 2 | Another recruiter at the company |
| 1 | A peer in the same function (a possible referral) |

Lower a score by 1 when the source is old (more than a year) or unsure of the person's current job. Keep the best 3 per job, at most 2 of them recruiters. Ties: the surer source first, then seniority.

## Format
`Name (Title) – score – link – via <source>`, up to 3 joined with ` · `. The link is the LinkedIn profile link from the search result, or the page that names the person.
