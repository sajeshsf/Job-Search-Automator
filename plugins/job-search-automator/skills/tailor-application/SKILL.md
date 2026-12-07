---
name: "tailor-application"
description: "This skill should be used when the user wants a resume tailored to a specific job description and a matching cover letter drafted, for example \"tailor my resume for this job\", \"rewrite my CV for this JD\", \"write a cover letter for this role\" or \"prepare my application for this posting\". It reframes only facts already in the master resume, re-scores the result, and saves both documents to Google Drive. It never submits an application."
---

# Tailor Application

Produce a tailored resume and a cover letter for one job description, grounded in the alignment review's gaps, and save both to Google Drive as Google Docs.

## Hard rules
- **Never submit an application.** Do not click Apply, fill application forms, or send anything to an employer. Prepare the documents; the user applies themselves.
- **Never invent experience.** Use only facts in the master resume or facts the user states in this conversation. Do not add tools, employers, titles, dates, team sizes, budgets, metrics, degrees or certifications that neither source contains. If a stronger claim might be true, ask.
- Never change employers, titles, dates or education to make a better match.
- If a JD requirement is genuinely missing, leave it off the resume. Address it in the cover letter only if there is an honest adjacent strength.

## Step 1: Gather inputs
Collect, one at a time, and do not start until all three are in hand:
1. **Target JD**: the full posting, plus company and role title.
2. **Master resume**: the full, untailored version. Ask the user to attach or paste it. Read attached files in full.
3. **Alignment review** of this resume against this JD. If one from the resume-jd-alignment-review skill is already in the conversation, use it. Otherwise run that skill's full review first and show it to the user.

Also read the shared profile at `${CLAUDE_PLUGIN_ROOT}/references/profile.md`. Use it for target level, preferences and dealbreakers. If it is still the blank template, carry on without it. If the JD conflicts with a dealbreaker listed there, flag that before writing.

## Step 2: Close the gaps honestly
From the review's "Top 5 missing keywords or requirements" and "Questions for the user":
- Ask the user every "Likely has, not written" question, plus any missing metric or scope detail, as one short numbered list. Wait for answers.
- Record each answer as **Confirmed** (may be used, in the user's own terms) or **Not true / unsure** (must not be used).
- Treat "Genuinely lacks" items as off-limits for the resume.

## Step 3: Rewrite the resume
Follow `references/resume-rewrite-rules.md`. In short:
- Lead with a 3–4 line summary that answers "why this person for this role" in the JD's language.
- Reorder and rewrite bullets as Action Verb + Scope/Context + Measurable Outcome, putting the most JD-relevant proof first in each role.
- Work in the missing high-weight JD keywords only where the experience is real.
- Trim or cut content that does not serve this JD.
- Keep it ATS-safe: single column, standard headings, no tables or text boxes holding key info, consistent dates, exactly 1 or 2 full pages.

After drafting, run the **fact check** from the rules file: every claim in the new resume must trace to a master resume line or a Confirmed answer. Remove anything that does not.

## Step 4: Draft the cover letter
Follow `references/cover-letter-guide.md`: 250–350 words, addressed to a named person if the JD gives one, built around the JD's top 2–3 mandates, with evidence drawn only from the tailored resume. No claims beyond it.

## Step 5: Re-score
Score the tailored resume against the same JD with the resume-jd-alignment-review rubric (four sub-scores: hard requirements /30, experience depth /30, evidence and metrics /20, language match /20). Show a before/after table of the overall score and sub-scores, and list what moved each one. If the score barely moved, say why honestly (usually a genuine gap).

## Step 6: Save to Google Drive
Use the Google Drive connector. If it is not available, say so, and give the user both documents in the chat instead.
1. Find or create the folder `Job Search` in My Drive, then the subfolder `<Company> - <Role>` inside it.
2. Create two Google Docs in that subfolder:
   - `<Your Name> - Resume - <Company> - <Role>`
   - `<Your Name> - Cover Letter - <Company> - <Role>`
   Take the name from the resume header.
3. If files with those names already exist, do not overwrite them. Append ` (v2)`, ` (v3)` and so on.
4. Use plain headings, paragraphs and bullet lists so the Docs stay ATS-safe when exported.

## Output to the user
End with a short message containing:
- Links to the two Google Docs.
- The before/after score table.
- A bullet list of what changed and why, tied to JD requirements.
- Any remaining gaps the user should be ready to discuss in an interview.
- A reminder that nothing was submitted and the user applies themselves.
