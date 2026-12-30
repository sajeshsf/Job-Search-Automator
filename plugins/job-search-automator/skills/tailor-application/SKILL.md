---
name: "tailor-application"
description: "This skill should be used when the user wants a resume tailored to a specific job description from their master resume, for example \"tailor my resume for this job\", \"rewrite my CV for this JD\", \"build a 1-page resume for this role\" \"write a cover letter for this role\" or \"score my cover letter\". An experienced career coach directs a copywriter who selects and rephrases sentences from the master resume only, then the skill re-scores the result, writes a Resume Review (revised fit and gaps, why each line is kept, keyword audit, interview questions with answers), and saves the resume as a Google Doc in Drive. Cover letters get a fact check and a score out of 100. It never submits an application."
---

# Tailor Application

Turn the master resume into a 1 or 2 page resume aimed at one job description, by working as two roles in sequence: an experienced **career coach** who decides what to select and how to reframe it, and a **copywriter** who assembles the resume from master-resume sentences exactly as the coach directs.

## Hard rules
- **Never submit an application.** Do not click Apply, fill application forms, or send anything to an employer. The user applies themselves.
- **Select and rephrase only.** Every line of the tailored resume comes from exactly one sentence or bullet in the master resume (or one fact the user confirmed in this conversation). Rephrasing and repositioning are allowed; inventing is not.
- **Never combine roles or projects.** Do not merge two roles into one, merge bullets from different roles or projects into one line, or move an achievement to a different role.
- **Never create roles, projects, employers, titles, dates, tools, metrics, team sizes, budgets or outcomes** that the source does not contain. Do not round numbers or upgrade verbs beyond what happened ("supported" never becomes "led").
- Keep employers, titles, dates and education exactly as in the master resume.

## Modes
- **Interactive** (default): one JD, the user is present. Ask the gap questions in Step 2. Draft a cover letter only if the user asks for one.
- **Batch**: invoked by the daily-application-pipeline skill for many jobs. Never ask questions or wait for answers; the pipeline has already made sure the master CV is in the conversation. Use only the master resume, skip the cover letter and the Resume Review (which the pipeline handles itself), and save only the resume Doc, with the name and folder the pipeline gives.

## Step 1: Gather inputs
1. **Target JD**: full posting, plus company and role title. Ask if missing. For **several very similar jobs at one company**, take all their JDs and make one shared resume as `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md` describes. If the user gives one JD and their master sheet shows a resume already sent to that company for a very similar role, say so once and suggest reusing it; make a new one only if they still want it.
2. **Master resume**: get it exactly as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` describes (attached in the chat, stored for scheduled runs). Read it in full.
3. **Recruiter review** of this resume against this JD from the resume-jd-alignment-review skill. Use one already in the conversation; otherwise run that skill's full review first (in interactive mode, show it).
4. Read `${CLAUDE_PLUGIN_ROOT}/references/profile.md` if it has real values (not `TBD`), for target level and dealbreakers. Flag any dealbreaker the JD hits.

Number the master resume before using it: label each sentence or bullet `R<role>.<n>` (for example `R2.4` is the fourth line of the second role listed), plus `S.<n>` for summary lines, `K.<n>` for skills, `E.<n>` for education and certifications. These labels are for tracing only; never print them in the resume.

## Step 2: Close gaps (interactive mode only)
From the review's missing items marked "Likely has, not written" and its questions, ask the user one short numbered list, once, and wait. After the answers, run every remaining step to the end without further questions (see `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`). Record each answer as **Confirmed** (usable, in the user's own terms, attached to the role they name) or **Not usable**. Treat "Genuinely lacks" items as off-limits. In batch mode, skip this step and the pipeline's Resume Review carries the questions (its Revised gap and Watch out lines).

## Step 3: Coach writes the brief
Act as an experienced career coach who places mid-to-senior leaders (Senior Manager, Head of, Director, VP track). Using the JD and the review, write the brief exactly as `references/coach-brief.md` specifies: positioning, summary angle, page target, and for each role the selected source labels in order, with a rephrase direction for each, plus what to cut and why. Show the brief to the user in interactive mode only if they ask.

## Step 4: Copywriter assembles the resume
Act as a resume copywriter who follows the coach's brief and `references/copywriter-rules.md`:
- Build each line from its one source label. Rephrase into the JD's terminology and reposition emphasis as the brief directs, without changing what is factually true.
- Put the most JD-relevant line first in every section and every role.
- No achievement, skill or keyword repeated across sections.
- MIT CAPD format and ATS-safe layout, as `references/resume-layout.md` describes: standard headings, no text boxes, graphics or icons, one date format. Tables only for the organization, location, title and dates rows of that layout.
- No Summary heading: the title line and summary sit under the contact line. Consecutive titles at one employer form one block with a summed timeline; never an empty role.
- About 500 words per page, at most 2 pages. One full page or two full pages, never a page that stops part way (see `references/resume-layout.md`). Trim or add master-CV lines by relevance to fit, never invent (see `references/resume-layout.md`).

## Step 5: Check the draft
1. **Trace check**: every resume line maps to one source label or one Confirmed answer, from the same role. Delete or fix any line that does not, or that blends two sources.
2. **Bottom-up review**: read the resume from the last line to the first. For each line ask "does this help get the interview for this JD?" Revise or remove any line that does not.
3. **Page check**: about 500 words per page; one full page or two full pages. The final check is on the exported PDF (`references/resume-layout.md`).

## Step 6: Re-score
Score the tailored resume against the same JD with the resume-jd-alignment-review rubric (hard requirements /30, experience depth /30, evidence and metrics /20, language match /20). Score a shared resume against each JD separately and apply the fit check in `company-groups.md`. Record before and after scores with sub-scores and what moved each one. If the score barely moved, say why (usually a genuine gap).

## Step 7: Resume Review (interactive mode only)
Write the Resume Review exactly as `${CLAUDE_PLUGIN_ROOT}/skills/daily-application-pipeline/references/resume-review-template.md` lays it out: revised fit (before → after), revised gap, CV content left out with reasons, why each line is on the resume, keyword and terminology audit, and interview readiness. Leave out the Analysis link if there is no Analysis Doc. In batch mode the pipeline writes it instead.

## Step 8: Cover letter (only on request)
If the user asks for one, or the pipeline needs one for a `Resume+CL` job, write it exactly to the template in `references/cover-letter-guide.md`: header from the CV, today's date, the hiring manager only if the posting or user names them (otherwise "Hiring Manager"), the four set paragraphs, and "Sincerely,". If the user asks for a cover letter alone for a job that already has a tailored resume (for example a top-list job), skip Steps 2 to 7 and write it from that resume, the master CV and the JD.

Before saving, check and score the letter with `references/cover-letter-scoring.md`: the fact check first, then the score out of 100, then up to two revisions if it is below 85 or fails. Show the score with the links.

If the user asks to **score an existing letter**, skip every other step: get the letter, its JD (the saved posting if the job is in the master sheet) and the master CV, score it with the same file, and suggest changes without editing the letter.

## Step 9: Save to Google Drive
Use the Google Drive connector. If it is unavailable, create the Docs through the Google Docs page as `${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md` describes. If neither works, give the user everything in the chat and say so. Every resume is saved as a Google Doc (the editable source) and a presentable PDF, as `references/resume-layout.md` describes.
1. Folder: in batch mode, the folder the pipeline gives. Otherwise find or create `Job Search Automator/Applications/` in My Drive (see `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`).
2. Create the resume Doc and PDF with the layout and steps in `references/resume-layout.md`: in batch mode with the name the pipeline gives, otherwise `<Company> - <Role> - Resume`.
3. Interactive mode only: create the Resume Review as a Google Doc named `<Company> - <Role> - Resume Review`, and the cover letter, if drafted, as a Doc and PDF with the name and folder in `references/cover-letter-guide.md`.
4. Never overwrite: if a name exists, append ` (v2)`, ` (v3)`, and so on.

## Output to the user
In interactive mode, end with: links to the resume PDF, its Doc and the Resume Review; the before/after score line; the top three changes and why; remaining gaps to prepare for; the cover letter's link and score, if one was written; and a reminder that nothing was submitted. In batch mode, return the PDF link, the Doc link and the before/after scores to the pipeline. If the user later asks to change a saved resume, follow section 4 of `references/resume-layout.md`.
