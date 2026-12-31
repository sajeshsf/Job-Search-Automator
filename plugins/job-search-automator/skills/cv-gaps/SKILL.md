---
name: "cv-gaps"
description: "Compares a CV with many job postings to find missing skills, faint wording and questions to ask. Use for \"what skills am I missing?\" or \"how can I improve my CV for these jobs?\"."
---

# CV Gaps

Show what a set of postings asks for that the CV doesn't show, so the user can improve the CV once instead of job by job. For one job, `resume-jd-alignment-review` goes deeper.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`. In a sheet, also `${CLAUDE_PLUGIN_ROOT}/references/config.md`.

## Hard rules
- **Never edit the CV** and never write a claim for the user. Something that might be true is a question, not a line.
- Never suggest adding a skill, title or project the CV doesn't support and the user hasn't confirmed.
- Give counts from postings that were really read, such as "in 14 of 38 postings".

## Which postings
- **In a sheet:** the jobs applied to, or the best 25 to 50 scored ones if there are fewer than 10 applications, unless the user names others. Use the saved text (`${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`), and leave out jobs without one.
- **In a chat:** the postings the user gives. Five or more make a pattern; with fewer, say so.

## Steps
1. From each posting, take the must-haves, the tools and methods, and the words it repeats. Count each item once per posting, and group near-duplicates.
2. Look for each one in the CV, and sort it:
   - **In the CV, too faint:** the work is there, but not in the postings' words. Show the CV's line and the wording to use.
   - **Ask:** the CV hints at it. Write one direct question the user can answer in a line.
   - **Not in the CV:** a real gap. For the top three, name a way to close it (a course, a certificate, a project) and how long that usually takes, if you know.
3. Look at the CV itself: missing numbers, old or doubled lines, dates or contact details that don't agree.

## Result
In this order, two pages at most: the five changes that matter most; a table `Skill or word | Postings | In the CV? | What to do`; the questions, numbered, with room for answers; the real gaps. Save it as a document next to the CV when Drive is there (`${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md`), otherwise give it in the chat.

When the user answers, those facts can be used in resumes in their own words. Suggest that they add them to the CV, so every later resume can use them.
