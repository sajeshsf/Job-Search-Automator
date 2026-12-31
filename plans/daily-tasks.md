# Plan: daily tasks and one chain of runs

State: approved by the maintainer as a plugin skill for everyone. Not started. Built after January 5, 2027, after the clean-up (backlog item 12). Until then it runs outside the plugin.

## What the user gets
One sheet a day that says what to do, in order of value, so they finish the list instead of deciding what is next. And runs that catch up by themselves when one was missed.

## What to build
**A skill `daily-tasks`** (pack Follow-up):
- Makes the day's task sheet in its day folder, some days ahead, and updates it in place each morning. Never two for one day.
- One row per task: type, Job Ref, what to do, link, done. Types: message a connection (every message to a person: recruiters, leaders, friends, answers), apply, ask for a referral, step for a shortlisted job, improve the CV.
- The link opens the place where the task is done: the person's LinkedIn profile or an email for a message, the application form for an application.
- No tab with optional extra tasks: a user who is done early takes tasks from the next day's sheet, and the ticks there count too.
- Ordered by the value a task adds, not by type. The numbers per type are settings, with careful defaults.
- Reads the user's ticks the next morning and hands them to `log-application`, `recruiter-tracker` and `network-tracker`.
- A tab `Activity log` lists what the runs did that day.
- Never sends, applies or connects.

**In `schedule-runs` and `daily-autopilot`:**
- A morning run that updates the task sheet, after the inbox check.
- The catch-up rule: a run that was missed or cut off is done at the next chance, once, before new work of the same kind.

The task sheets are daily files, not a fifth tracker.

## Build
Take over the rules as they stand in the setup outside the plugin when the work starts. Settings, recipe row, READMEs, packs and tests as for any skill.

## Done when
The skill makes the same sheet as today's hand-built one for three days in a row.

## Questions for the maintainer
1. Which numbers per day should a new user start with?
