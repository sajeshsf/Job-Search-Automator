---
name: "tailor-resume"
description: "Tailors a resume to one job, or very similar jobs at one company, using only lines from the user's master CV. Use for \"tailor my resume for this job\" or \"rewrite my CV for this JD\". Never invents."
---

# Tailor Resume

Build a one or two page resume for a job from the user's master CV. A career coach picks what matters for this job, and a copywriter rephrases it. The result is the finished text; `resume-file` turns it into a Doc and PDF.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`. In a sheet, also `${CLAUDE_PLUGIN_ROOT}/references/config.md`.

## Hard rules
- **Never submit an application.**
- **Select and rephrase only.** Every line comes from exactly one sentence or bullet in the master CV, or one fact the user confirmed. Rephrasing and repositioning are allowed; inventing is not.
- **Never combine roles or projects.** Don't merge two roles into one, blend bullets of different roles or projects, or move an achievement to another role.
- **Never create** roles, projects, employers, titles, dates, tools, metrics, team sizes, budgets or outcomes the source doesn't have. Don't round numbers up or strengthen verbs ("supported" never becomes "led").
- Keep employers, titles, dates and education exactly as in the master CV.
- Use the `best` model.

## Which jobs
- **In a chat:** the job the user gives, with its full posting. The user is there, so ask about gaps (Step 2).
- **In a sheet, in a run:** the first `pipeline_n` (default 10) rows of `Top jobs` with Status `Pending` and no Final Resume link, in rank order. Never a job further down, except a very similar one at the same company. Never ask questions: use only the CV and facts already confirmed. Do every job on the list, and leave one undone only for a stop condition or a reason you write as `Skipped: <reason>` in its Reason.
- **A repost** of a job that already has a resume (same company, title and place, another `All jobs` row): copy those links and set `Resume-Ready` in this row instead of making a new one.
- **Very similar jobs at one company** share one resume. `${CLAUDE_PLUGIN_ROOT}/references/company-groups.md` decides which, and whether one already sent there is used again. When the user asks for a resume for one job and a very similar role at that company already got one, say so once and suggest using it again.

## Step 1: Gather
1. **The posting** in full: from the chat, or its saved copy (`${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`).
2. **The master CV** in full (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`).
3. **What fits and what doesn't:** the job's Strengths, Gaps and Missing keywords, or a review in the conversation. Without either, score the CV against the posting with `${CLAUDE_PLUGIN_ROOT}/references/fit-rubric.md` first. This is the "before" score.

Number the CV's lines for tracing: `R<role>.<n>` for each sentence or bullet of a role, `S.<n>` summary, `K.<n>` skills, `E.<n>` education and certifications. Never print these labels in the resume.

## Step 2: Close gaps (only with the user there)
Ask one short numbered list, once: what the posting wants that the CV may have but doesn't say. Record each answer as **Confirmed** (usable, in the user's own terms, for the role they name) or **Not usable**. Then finish without further questions.

## Step 3: The coach's brief
Act as an experienced career coach for people at this user's level. Write the brief exactly as `references/coach-brief.md` says: positioning, summary angle, page target, and for each role the chosen labels in order with a direction for each, plus what to cut and why.

## Step 4: The copywriter
Follow the brief and `references/copywriter-rules.md`. Put the most relevant line first in every section and role. Repeat no achievement or keyword across sections. No Summary heading. About 500 words a page: one full page or two full pages, never a page that stops part way.

## Step 5: Check
1. **Trace:** every line maps to one source label or one Confirmed answer, from the same role. Delete or fix any that doesn't.
2. **Bottom up:** read from the last line to the first, and ask "does this help get the interview for this job?" Revise or remove any line that doesn't.
3. **Spare lines:** list the next 8 to 12 most relevant CV lines that were left out, already rephrased, and the 5 lines to drop first, both in order. The file step uses them to fill or trim the page without inventing.

## Step 6: Score again
Score the tailored resume against the posting with `${CLAUDE_PLUGIN_ROOT}/references/fit-rubric.md`, sub-scores included. Score a shared resume against each job. If the score barely moved, say why, which is usually a real gap.

## Give the result
- **In a chat:** the full resume text, the before and after scores, the three main changes and why, and the gaps left to prepare for. Offer the file (`resume-file`) or make it now when the user asked for one.
- **In a run:** hand the text and the spare lines to `resume-file`, and write Final Resume Fit Score in the row (`${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`). Finish one job, file included, before the next, and keep only a one-line summary of it. With helper agents, at most 2 jobs at a time, each with its own helper on the `best` model, given the texts it needs.

Nothing was submitted: the user reviews and applies.
