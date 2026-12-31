---
name: "job-application"
description: "Takes jobs from found to ready to apply: score, resume, letter, contacts, then replies. Use for \"run Job-Application\", \"full protocol for this job\" or \"get my top jobs ready\". Never applies."
---

# Job Application

Take each job from its posting to an application the user only has to check and send. This skill holds the order of work only; the small skills it starts hold the rules.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, and read the recipe rules in `${CLAUDE_PLUGIN_ROOT}/references/recipes.md`. Unfinished work comes first: ask `run-log` what was left.

## Part 1: every new job
`check-dealbreakers` and `score-jobs` together, from the saved posting (`save-postings` when there is none), then `rank-jobs`.

## Part 2: the first `pipeline_n` jobs, or any job the user names
"Full protocol" on a job means Part 2 whatever its score. Make every missing resume before any other document.
1. `apply-type`.
2. `find-contacts`: who recruits for it, and whether the user knows someone there.
3. `tailor-resume` and `resume-file`.
4. `write-cover-letter` and `score-cover-letter`, when the application takes a letter.
5. The referral note, when the user knows someone there (`${CLAUDE_PLUGIN_ROOT}/references/referrals.md`).
6. `application-review` for the job's Metadata page.

## After the user applied
Only when the user says so: `log-application`, then `application-calendar` and `network-tracker`. Then get the next job ready.

## Replies
`inbox-status`, then `reply-drafts`. Interviews and offers come first in the report.

## Which parts run
- The user named a job or a part: do that.
- Otherwise: Replies, then Part 2 for jobs that lack something, then Part 1 for what waits, then Part 2 for jobs that are new at the top.
- A skill the user took out of `recipe_night`, `recipe_housekeeping` or `recipe_applied` is left out here too.

## Rules
- **Never submit an application,** never send an email or a message, and never invent experience.
- One result line per job: what is ready, its links, and what the user must do.

## In a chat, without a sheet
Run Part 1 and Part 2 for the posting and CV in the chat, and give the texts there.
