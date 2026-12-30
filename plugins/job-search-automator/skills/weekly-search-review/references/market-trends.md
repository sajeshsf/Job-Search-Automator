# Market trends

The review covers two kinds of trend. Keep them apart in the report: trends in the user's own data are counts, and trends in the market are cited claims.

## 1. Trends in the user's own data
Compare this week (the last 7 days) with the 4 weeks before it. Use the master `All jobs` tab and the archive sheet (or the old day sheets for weeks before v0.15), `Runs` and earlier `Weekly` rows. With fewer than 2 earlier weeks of data, say so and show only this week's figures.

| Measure | How to count |
|---|---|
| Postings per search | New cards per search per week, from the Runs notes |
| Average fit by domain | Group jobs by the CV domain words that appear in the title or Strengths, then take the average CV fit per group |
| Keywords rising or falling | Missing-keyword and Gaps counts as a % of the week's JDs, this week against the 4-week average. List the 3 biggest rises and falls (needing at least 3 jobs) |
| Remote and location mix | % of jobs that are remote, hybrid and on-site, and the top 3 locations |
| Work authorization | Only when `work_authorization` is set: % of jobs with a `Dealbreaker: work authorization` gap, % whose JD says it sponsors (Rank bonus has `visa … (posting)`), % at a company with H-1B approvals (Rank bonus has `visa … (<n> approvals …)`), and the same three for the current `Top jobs` |
| Seniority | % of jobs at, above and below the user's level, and their average fit |
| Closed postings | Jobs whose Expired on (All jobs AH) is this week, and their median days listed |

## 2. Trends in the market
Build the queries from the CV's target profile and the settings, using generic terms only (see the skill's hard rules). Run about one search per topic, and read the best 1 or 2 results for each. Prefer recent, primary or data-based sources: government and official immigration sites, job-market and labour-market reports, salary and hiring surveys, and major news. Prefer the last 3 months, and mark anything older than 6 months as dated.

| Topic | Example query (fill in from the CV and settings) |
|---|---|
| Demand for the role | `<role family> <level> hiring trends <country> <year>` |
| Skills in demand | `most in-demand <domain> skills <year>` and `<top missing keyword> demand <role family>` |
| Immigration and sponsorship | Only when `work_authorization` names a visa or status: `<visa type> sponsorship news <year>`, `<visa type> rule changes <year>`, plus the official immigration site for the country. Cover rule or fee changes, court rulings, lottery or cap news, processing times, and which kinds of employer sponsor most. For each rule, say whether it is in effect, proposed or blocked, from which date, and whether it touches someone who already holds the visa and changes employer or only new visas (the lottery and most new-petition fees don't apply to a transfer). For H-1B, also give the official numbers: load the latest full fiscal year and the one before with the scan skill's `references/sponsor-lookup.md` and compare `totals` (all approvals, transfers, new hires); the data changes once a quarter, so reuse the last review's figures if it hasn't. For a user who needs no sponsorship, skip this topic |
| Remote and location | `<role family> remote vs onsite trend <year>` and `<role family> jobs <each place in locations> <year>` |
| Industry signals | `<CV's main domain> industry hiring <year>`: growth, layoffs, funding |

For each topic, write one bullet: what the source says (the main claim with any figure, in your own words), what it means for this user's search, and the source name and date. If sources disagree, say so. Never quote more than a short phrase.

## 3. From trends to search changes
Each strategy change in the report draws on the numbers, the trends or both, and names what to edit:
- **`search` rows:** add a title or keyword that demand or the user's data favours, drop or split one with low yield or falling postings, and widen or narrow the seniority or time filter.
- **`locations` and `work_mode`:** add a place where demand is growing and the user's fit is high, or point out that a remote-only setting is shrinking the pool.
- **Scoring profile:** domain words and title patterns the collector uses (the linkedin-daily-job-scan skill's `references/fast-collector.md`, step 2), for example adding a domain that keeps showing up in high-fit JDs.
- **Ranking:** new values for the point settings (`sponsorship_points`, `remote_points`, `leadership_points`, `near_points`, `easy_apply_points`, `cv_points`, with a sum of 100), or whether the freshness bonus (that skill's `references/two-pass-scoring.md`) should count for more or less, for example more sponsorship points when few of the `Top jobs` are at companies that sponsor.
- **CV wording:** only for skills the CV already shows, using the wording the market uses (never invent).

Tie every suggestion to a figure or a cited source. Leave the decision to the user, and never change the settings yourself.
