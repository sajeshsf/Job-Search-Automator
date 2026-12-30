---
name: "apply-type"
description: "Finds out how long an application will take: quick form, cover letter, long account form or company site. Use for \"is this quick to apply to?\" or \"which of my jobs are easy to apply to?\"."
---

# Apply Type

Say what applying to a job takes, so the user can pick what they have time for. The five values and the way to find them are in `references/apply-forms.md`.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`. In a sheet, also `${CLAUDE_PLUGIN_ROOT}/references/config.md` and `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md`.

- **In a chat:** for each link or job the user gives, answer with the type, the application system it is based on, and what to expect (account or not, pages, cover letter). When it can't be told, say `not known`, never a guess.
- **In a sheet:** take the jobs in `Top jobs` that have no Job Ref yet and a blank Apply type (or those the user names), look them up once and write only Apply type (and, for a referral, Was and Connection). Run this before `rank-jobs` gives the Job Refs, since a job with one isn't looked up again.

- **Referrals, in a sheet:** before the look-ups, mark the open jobs at companies in the `Connections` tab, as `${CLAUDE_PLUGIN_ROOT}/references/referrals.md` says. This covers every open job, not only `Top jobs`.

Never open or fill in an application form, and make no LinkedIn request. A lookup that finds nothing leaves the cell blank. Return one line with the count per type.
