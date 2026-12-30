---
name: "write-cover-letter"
description: "Writes a one-page cover letter for a job from the user's CV and the posting. Use for \"write a cover letter for this role\". Claims only what the CV shows, and never sends it."
---

# Write Cover Letter

Write one letter for one job, exactly to the template in `references/cover-letter-guide.md`.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`. Use the `best` model.

## Which jobs
- **In a chat:** the job the user names.
- **In a run:** unless `cover_letters` is `off` (`${CLAUDE_PLUGIN_ROOT}/references/config.md`), the first `pipeline_n` rows of `Top jobs` whose Apply type is `Resume+CL` (or `Referral` with `Resume+CL` in Was), that have a Final Resume link and no Final CL link. Letters are never shared between jobs.

## Steps
1. **Read** the posting in full (the chat, or its saved copy, `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`), the tailored resume if there is one, and the master CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`).
2. **Write** the letter to the template: header, date, recipient, the four paragraphs, `Sincerely,`. Leave out any field with no real source, and never leave a placeholder.
3. **Fact check:** find the source of every claim. About the user: the CV, the tailored resume, or something they confirmed. About the company: the posting, or the user. Cut or fix a claim that has none or is stronger than its source. In a run, leave out what only the user can confirm, such as willingness to relocate. In a chat, list it under `Confirm before sending`.
4. **Score:** when `score-cover-letter` is available, hand it the draft and apply its changes before saving, at most two rounds.
5. **Save** the Doc and the PDF as the guide says (`${CLAUDE_PLUGIN_ROOT}/references/doc-and-pdf.md`, `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`), or give the text in the chat.
6. **In a sheet,** write Final CL link = the PDF (`${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`), and the score in Final CL Fit Score when there is one. If the job has a Metadata page, add `Cover letter saved.` (or `Cover letter changed (v2): <what>.`) and the letter's link to its Activity log (`${CLAUDE_PLUGIN_ROOT}/references/job-metadata.md`).

End with the link or the text, the score if there is one, any line to confirm, and a reminder that nothing was sent.
