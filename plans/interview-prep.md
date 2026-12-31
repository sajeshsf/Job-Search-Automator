# Plan: interview prep

State: approved by the maintainer. Not started. Built after January 5, 2027, after the clean-up (backlog item 12) and the daily tasks.

## What the user gets
Once an employer moves their application forward, one page to prepare from. When an interview has a time, that interview in their calendar with reminders.

## One skill, `interview-prep` (pack Follow-up)
- **Starts** once a job is shortlisted: when its Status becomes `Shortlisted`, or when the user says "prepare me for the Acme interview". Never for a job that isn't shortlisted, unless the user asks. One page per job: a later stage updates it.
- **Reads** the saved posting, the master CV, the tailored resume, and the questions already on the job's Metadata page.
- **Writes** a section `Interview prep` on the job's Metadata page (in a chat, the text itself), at most 3 pages:
  1. The company in ten lines: what it makes, recent news with dates and sources, the team if it is public.
  2. The 10 most likely questions for this role, each with an answer built only from the CV, and the gap questions with an honest answer.
  3. What to ask them.
  4. What to check again the evening before.
- **Calendar,** only when `calendar_log` is `on` or the user asks: a private event at the time in the invitation, with two reminders. Never invites anyone and never accepts an invitation.
- **Log:** one line in the page's Activity log.

It uses no sign-in beyond what other skills use, and opens no LinkedIn profiles.

## Build
`SKILL.md`, one reference file for the page's layout, `tools/packs.json`, both READMEs, `skills/README.md`, `job-metadata.md` (the new section) and `job-record.md` if it writes a field. It joins `recipe_housekeeping` after `inbox-status`, which is what sets `Shortlisted`, so `recipes.md` changes too.

## Done when
It makes a page for one real interview that the maintainer finds useful, and for one made-up job in an empty chat, with no fact that isn't in the CV or a source.

## Questions for the maintainer
1. Is one section on the Metadata page right, or a separate document?
2. Practice questions in the chat (Claude asks, you answer): now, later or not at all?
3. Which reminders: a day and an hour before?
