# Reasons for rejections

The Friday review says why applications were rejected (Sam, 2026-12-23). Most rejection emails give no reason, so keep two things apart and never mix them: what an employer **stated**, and what the data **suggests**.

## Collect
For every `Rejected` row of the `Applied` view:
- **Stated reason:** Last Update Date (AE) holds it after `Reason:`, as the inbox sweep wrote it. If it has no `Reason:` (rows from before v0.28.0), read the email linked in Email (AF), and don't change the row.
- **What the job was:** title, level, company type, location and work mode, CV fit, Gaps, work authorization notes, Apply type and Source search.
- **Timing:** days from the Posted date to the Applied Date, and from the Applied Date to the rejection. A rejection within 2 days often comes from a screening question or an automatic filter.
- **How far it got:** the row's Stage (AO), or what its Last Update Date or the email shows (application only, details asked, assessment, interview).

## Report
1. **Counts:** rejections this week and in total, out of all applications, and how many came after an interview.
2. **Stated by the employer:** each stated reason in the email's words, with the company, and a count per kind: another candidate chosen, position filled or closed, missing experience or skill, work authorization, location, other. Standard phrases such as "we decided to move forward with other candidates" state no reason: count them as `No reason given`.
3. **Likely, not stated:** compare the rejected applications with those that moved forward (Status `Shortlisted`) and those still waiting: CV fit, level, sponsorship signs in the posting, location, posting age when applied, Apply type. Name at most 3 differences, each with its counts, for example `Likely, not stated: 7 of 9 rejections were for postings older than 2 weeks when you applied, against 6 of 24 of the others`. With fewer than 5 rejections, say there are too few to see a pattern and name none.
4. **What to do:** one change per finding, which feeds the search strategy section: a search to change, a kind of job to skip, a CV line to make clearer, or applying sooner.

Never present a pattern as the employer's reason, never guess at a motive such as age, origin or immigration status when no posting or email says it, and never suggest a CV change that the CV's facts don't support.
