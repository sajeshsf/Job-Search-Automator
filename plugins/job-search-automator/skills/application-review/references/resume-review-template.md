# Resume Review Doc template

Every `<Job Ref><Company> - <Role> - Resume Review` Doc follows this layout, in this order. It judges the **tailored** resume (not the master CV) against the JD, so the user knows why each line is there and how to defend it in an interview. Write it right after the resume is saved, for the user to read, in plain sentences. About 4 pages, never more than 6: keep every section and shorten the wording.

Use only facts from the master CV, the tailored resume and the JD. Never suggest an answer, number or story the CV does not support. Where the CV is silent, say so and ask the user to confirm the fact rather than assume it.

Top line: `Resume: <link to the PDF>   Analysis: <link to the Analysis Doc>   JD: <link to the JD Doc>   Job link: <LinkedIn URL>`.

**Shared resume** (several very similar jobs at one company, see `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`): one review covers all of them, still at most 6 pages. List every job's Job Ref, title, Analysis, JD and job link in the top line. In section 1, start with a table `Job | Before → after | What it covers less well`, one row per job, then the 7-row table for the lead job. In sections 2 and 5, name the job when a gap or keyword applies to only one. In section 4, column 2 names the requirement and which jobs ask for it (`all`, or the Job Ref's last two digits).

## 1. Revised fit
The same layout as sections 1 to 3 of `analysis-template.md`, scored on the tailored resume:
- `Revised fit: <before> → <after> / 100.` Then 2 to 3 sentences on what moved the score and the biggest risk left.
- `Seniority: <label>` (same four labels), and one sentence on whether the resume now reads at the JD's level.
- The 7-row `Section | Score | Rationale` table with the same rows, the score written as `<before> → <after>`, and the rationale naming what the resume changed for that row. Set the column widths after import as the analysis template says.

This after score belongs in `Final Resume Fit Score` when that field is blank (each job's own score for a shared resume).

## 2. Revised gap
The same layout as section 4 of `analysis-template.md`: `Requirements the tailored resume still doesn't cover:` then one bullet per remaining requirement (requirement in bold, why, closest real experience, how to handle it, and a request to confirm any fact that might be true but isn't written). Then one line, `Closed by tailoring:`, listing the Analysis gaps the resume now answers, or `none`.

## 3. CV content left out
One bullet per notable master-CV item not on the resume: the item, then a short reason (entry-level, not related to this role, domain-specific, overlaps with a kept line, internal tooling, too junior, or space). Add `good interview story about <topic>` where it applies. If roles or titles at one employer were merged into one block, say so in its own bullet.

## 4. Why each line is on the resume
A 3-column table: `Resume point | <Company> requirement it matches | Why it's kept`. One row per resume line, top to bottom: the title line and summary, each Skills row, each experience bullet (prefixed with the employer, for example `Acme: 15k-device fleet, OTA`), education and certifications. Keep each cell to a short phrase. Set the column widths after import (about 170 pt, 150 pt and the rest).

## 5. Keyword and terminology audit
One line per JD keyword or term (tools, parts, protocols, methods, domains, standards, soft-skill phrases the JD repeats), in the order the JD uses them:

`<keyword>: Included` (add where, for example `Skills, Acme bullet 2`)
`<keyword>: Not included` (add why: `not in the CV`, `in the CV but cut for space` or `CV uses <its term>`)

Group short keywords on one line where they share a status, to save space. End with a one-line count, `Included N of M`.

## 6. Interview readiness
Grouped by employer, in the resume's order. For each experience bullet (not the skills rows or education), one or two questions an interviewer for this JD is likely to ask, then how to answer:
- **Q:** the question.
- **Evidence:** the CV facts to cite (numbers, tools, scope, dates), quoted from the master CV.
- **How to answer:** 2 to 3 sentences in situation, action, result order, using only those facts.
- **Watch out:** only if the bullet invites a follow-up the CV can't support (for example a metric, a team size or hands-on depth); say what not to claim and what to ask the user to confirm.

Close with 2 or 3 questions the user can ask the interviewer, tied to this JD.

Footer, in italics: `Prepared <YYYY-MM-DD> by the daily run. Every resume line comes from your master CV. Nothing was submitted; you apply yourself.`
