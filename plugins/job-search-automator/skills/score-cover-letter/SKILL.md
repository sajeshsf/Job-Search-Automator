---
name: "score-cover-letter"
description: "Fact-checks a cover letter against the CV and scores it out of 100 for one job. Use for \"score my cover letter\" or \"is this letter good enough?\". Suggests changes, never sends it."
---

# Score Cover Letter

Say whether a letter is ready to send for one job, and what would make it better. Follow `references/cover-letter-scoring.md` exactly: the fact check first, then the points, then the verdict. Use `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` for the job's fields.

**Needs:** the letter, the full posting, and the master CV (plus the tailored resume if there is one). In a chat, ask once for what is missing. Without a CV, say that the fact check can't be done and score the rest.

- **A letter being written now** (from `write-cover-letter`, in this run): if it is below 85 or fails the fact check, give the changes, using only facts from the sources, and score the new version. At most two rounds. Then pass it on with its real score and what holds it back.
- **A letter that already exists:** score it and suggest changes. Don't change it unless the user asks.
- **In a sheet, in a run:** also take each open job with a Final CL link and a blank Final CL Fit Score, and write only that score, a plain number, in the row.
- **The Metadata page:** in a sheet, give the whole result (verdict, fact check, table of parts, what would raise it, what to confirm) to the job's Metadata page: if the job has one, put it in `Cover letter check` and `Scores` and add `Cover letter checked: NN / 100.` to the Activity log, as `${CLAUDE_PLUGIN_ROOT}/references/job-metadata.md` says. If not, pass it on to `application-review` in this run. Never put the score in the letter or its file name.
