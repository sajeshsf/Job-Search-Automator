# The Metadata page: one Google Doc per job

Everything the user wants to read about one job is on one page: the scores, what happened and when, the recruiter analysis, and the checks of the resume and the cover letter. It replaces the separate Analysis and Resume Review Docs from before v0.37.

- **Name and place:** `<Job Ref><Company> - <Role> - Metadata`, in the job's day folder (`${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`). One page per job, never a second one.
- **Link:** Metadata Link in the job's row, written the moment the page is saved. In a sheet where that column is still called `Analysis Link`, use it as it is.
- **Made by** `application-review`. Other skills only add to a page that exists, and never make one.

## Layout, in this order
The user or another skill may read a section on its own, so keep the headings exactly.

1. **Title** (heading 1): `<Company>: <Title>`. Then `Job Ref <ref> | <place>`, then links, leaving out what doesn't exist: `Job posting | Job description | Resume (PDF) | Resume (editable) | Cover letter (PDF)`.
2. **`Scores`** (heading 2): a table `What | Score | Details` with the rows `Master CV against this job`, `Tailored resume` and `Cover letter`, each `NN / 100`, or `None` with the reason in Details. Status and Total score stay in the sheet, because they change.
3. **`Activity log`** (heading 2): see below.
4. **`Analysis`** (heading 2): the recruiter analysis, its own headings one level lower.
5. **`Resume check`** (heading 2): how the tailored resume was checked: its new score, what is still missing, why each line is there and where it comes from, the keyword audit, interview questions.
6. **`Cover letter check`** (heading 2): the score with its verdict, the fact check, the table of parts, what would raise it, and what to confirm. Without a letter: one line that says so.
7. **`Earlier documents`** (heading 2): only on a page put together from older Docs: links to them.

A section that isn't made yet keeps its heading and says `Not made yet.`

## Activity log
A bullet list, oldest first, one line per event: `YYYY-MM-DD: <what happened>.` Its last line is always the marker `(new entries go above this line)`.

**When to add a line.** The skill that changes the job's row adds it in the same step, right after the row was read back:

| Event | Line | Added by |
|---|---|---|
| resume saved or changed | `Resume saved.`, `Resume changed (v2): <what>.` | `resume-file` |
| cover letter saved or changed | `Cover letter saved.`, `Cover letter changed (v2): <what>.` | `write-cover-letter` |
| cover letter scored | `Cover letter checked: NN / 100.` | `score-cover-letter` |
| referral | `Referral asked: <who>.`, `Referred by <who>.` | `log-application` |
| applied | `Applied.` | `log-application`, `inbox-status` |
| employer replied | `Employer: <Type>, <the one-line summary>.` | `inbox-status` |
| Status changed in any other way | `Status: <old> to <new>, <reason>.` | the skill that changed it |

Use the date the thing happened, not the date it was found. Log only what the row, a file or the user shows: a referral counts as asked only when the user says so. Never copy an email's text. Never change or remove an earlier line; correct one with a new line.

**No page yet?** Skip the log. When the page is made, its log starts with what the row and the files already show: Found Date and Source search, the resume and the letter, Stage, Applied Date, Last Update Date, Expired on.

**How to add a line:**
- *Google Docs connector:* one `replaceAllText` request, no reading needed. Find `(new entries go above this line)`, match case, and replace it with the new line, a line break, and the same marker. One replacement must be reported. With 0, read the page: put the marker back at the end of the log, then try once more. An answer that never came may still have worked, so read before sending it again.
- *Only the browser:* open the page, find the marker, put the cursor at the start of its line, type the entry and press Enter.
- *The page can't be edited:* go on with the work, and name the job and the missing line in the final message. The sheet stays the truth; the log never decides anything.

## Changing a section
When a resume or a letter changes, replace its check section, its row in `Scores` and its link at the top, and add the log line. Don't touch the other sections, or anything the user wrote on the page. Once a job is applied to, the page records what was sent: don't change its checks, only add to the log.

## Shared resumes
Very similar jobs at one company share one resume (`${CLAUDE_PLUGIN_ROOT}/references/company-groups.md`). Each job has its own page, analysis and log. The full Resume check is on the lead job's page; on the others that section has the job's own score and what the resume covers less well for it, and a link to the lead job's page.

## Jobs from before v0.37
A job with an `- Analysis` Doc and no Metadata page keeps working: its link stays in the same column. When `application-review` next works on that job, it makes the page, copies the text of the Analysis and the Resume Review into their sections word for word, links the old Docs under `Earlier documents`, and changes the link. Never delete, change or trash the old Docs, and don't score them again. If a Doc can't be read, link it instead.
