# Analysis Doc template

Every `<Job Ref><Company> - <Role> - Analysis` Doc follows this layout, in this order. It is written for the user to read before applying, in plain sentences, as an honest recruiter would. About 2 pages, never more than 4: keep every section and shorten the wording. Use only facts from the master CV and the JD; where the CV is silent, say so instead of guessing.

Top line: `JD: <link to the JD Doc>   Resume Review: <link to the Resume Review Doc>   Job link: <LinkedIn URL>`. Write the Analysis before the resume, then add the Resume Review link once that Doc exists.

## 1. Overall fit
`Overall fit: NN / 100.` Then 2 to 3 sentences: how well the CV matches the JD's areas (name them), and the single biggest risk.

## 2. Seniority calibration
One label, `A clear reach`, `A stretch`, `A peer match` or `A step down`, then 2 to 3 sentences: the years and level the JD asks for against the user's (count years from the CV's dates, and years at the JD's level separately), how an executive screener will read the profile, and which scope numbers from the CV help close the gap.

## 3. Section scores
A 3-column table: `Section | Score | Rationale`, scores out of 100, rationale one or two sentences naming what matches and what is missing. Always these 7 rows:

| Section | What it judges |
|---|---|
| Summary / Positioning | Does the opening line and summary speak to this JD's areas and level, honestly? |
| Core Skills & Keywords | JD tools, parts, protocols and methods present in the CV; list the missing ones. |
| Experience Relevance | How close the CV's products and domains are to this employer's. |
| Leadership & Scope | Titles, team size, budget, vendor and contract ownership against the JD's level. |
| Impact & Metrics | Quantified results; name the kinds of numbers the JD would want that are missing. |
| Education & Certifications | Degree and certifications against the JD's requirements. |
| ATS / Format | Headings, one column, selectable text, JD keywords written into bullets. |

The overall fit in section 1 is a judgement, not an average: a hard blocker (years, level, authorization) pulls it down even when the rows score well.

After importing the Doc, set the table's column widths (about 130 pt, 45 pt and the rest) with a Docs `updateTableColumnProperties` request, because the import splits columns evenly.

## 4. Gap report
`Requirements the resume doesn't cover (handle these in a cover letter or interview, not on the resume):` then one bullet per JD requirement the CV can't honestly claim. Each bullet: the requirement in bold, why it's not covered, the closest real experience, and how to handle it. Where a fact might be true but isn't written (for example contract negotiation, unit volumes, low-power work), ask the user to confirm it so the next resume can include it. Never add it yourself.

## 5. Recruiter verdict
3 to 4 sentences: who this role fits, how the user should pitch it, and any location or commute point.

## 6. Strengths to lead with
3 to 5 bullets: a CV fact, then the JD line it answers.

## 7. Gaps and how to handle them
3 to 5 bullets for the day-to-day gaps (domain, tools) not already in the Gap report, each with a way to answer it in an interview.

## 8. Missing keywords
One comma-separated line of JD terms absent from the CV.

## 9. Tailored resume and interview prep
One line: `What the tailored resume changed, why each line is on it, the keyword audit and interview questions with answers are in the Resume Review: <link>.` Don't repeat them here.

## 10. Risks before applying
Bullets: location or on-site rules, relocation, and **work authorization**. Compare the JD's text with the `work_authorization` setting (see `${CLAUDE_PLUGIN_ROOT}/references/config.md`). Quote any line about sponsorship, citizenship, US-person status, ITAR or clearance. If the JD says nothing, write "the JD does not mention sponsorship; confirm early with the recruiter" when the user needs sponsorship. For H-1B, add the company's record from the master sheet's `Sponsors` tab, such as "57 H-1B approvals in FY2026 (USCIS), 6 of them transfers", or that none was found.

## 11. Contacts
The job's `All jobs` Contacts. If none, suggest one LinkedIn search the user can run for a referral.

Footer, in italics: `Prepared <YYYY-MM-DD> by the daily run. Nothing was submitted; you apply yourself.`
