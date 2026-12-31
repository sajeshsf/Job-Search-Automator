# Plan: prefilled application drafts

State: a pilot is running by hand, outside the plugin. The skill is written only after the pilot, and after the maintainer says yes.

## What the user gets
Long application forms filled in and saved as a draft. The user checks them, adds what is theirs, and submits.

## Proposal: one skill, `prefill-application` (pack Write), off by default
A new setting `prefill_applications`, `off` for everyone until they turn it on.

**It fills in** contact details, work history, education, skills and plain questions, only from the master CV and from answers the user gave and stored.

**It never** enters or stores a password, makes an account, ticks an agreement, signs, answers a voluntary (demographic) question, or presses Submit.

**It skips a job** when the user already applied, when it waits for a referral, or when the site's terms forbid automation. MyGreenhouse's do. Workday's position on career sites is unclear and must be settled before release.

## Learned in the pilot
- Workday, Oracle, iCIMS and SuccessFactors document saved drafts.
- Workday signs out when idle and drops unsaved edits: save after every page. A page with an empty required field can't be saved.
- Its skill picker can tick a wrong first match: read it back.
- A file can't be uploaded from a cloud session, so the user attaches the resume.
- The answers to common questions belong in one place that the user can edit.

## Build
`SKILL.md`, one reference file per form system (Workday first), the setting, a place for the stored answers, `tools/packs.json`, READMEs and recipes. Mark the draft in the job's Activity log.

## Done when
The three pilot forms are saved and correct, and the user needed less time for each than by hand.

## Questions for the maintainer
1. After the pilot: was it worth it?
2. Which form system comes after Workday?
3. Where should your standard answers live: a tab in `Config`, or the appendix of your CV?
