# Plan: interview prep

State: on the roadmap. This is a proposal: nothing is built before the maintainer says yes.

## What the user gets
When an employer invites them, one page to prepare from, and the interview in their calendar with reminders.

## Proposal: one skill, `interview-prep` (pack Follow-up)
- **Starts** when the user says "prepare me for the Acme interview", or for a job whose Stage became `Interview`.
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
`SKILL.md`, one reference file for the page's layout, `tools/packs.json`, both READMEs, `skills/README.md`, `job-metadata.md` (the new section) and `job-record.md` if it writes a field. It is not part of a scheduled recipe at first.

## Done when
It makes a page for one real interview that the maintainer finds useful, and for one made-up job in an empty chat, with no fact that isn't in the CV or a source.

## Questions for the maintainer
1. Is one section on the Metadata page right, or a separate document?
2. Practice questions in the chat (Claude asks, you answer): now, later or not at all?
3. Which reminders: a day and an hour before?
