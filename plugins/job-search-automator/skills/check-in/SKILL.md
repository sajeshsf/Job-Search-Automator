---
name: "check-in"
description: "Tells the user what to do today and how the search is going, and reviews the week. Use for \"check in\", \"what should I do today?\" or \"run my weekly check-in\". Never sends or applies."
---

# Check-in

Give the user one list to work through, and an honest view of the search. This skill holds the order of work only; the small skills it starts hold the rules.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md` and `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`. For the week, read the recipe rules in `${CLAUDE_PLUGIN_ROOT}/references/recipes.md`.

## Daily
1. **What ran:** `run-log`. A run that was missed or cut off is named with its next step.
2. **What the user did:** record what they report with `log-application`. A task they didn't mention isn't proof that it is undone.
3. **Today's list,** from `Jobs` and `Networking`, one row per task: type, Job Ref, what to do, link, minutes. The types:
   - a step for a shortlisted job, or an answer an employer waits for
   - apply, for jobs that are `Resume-Ready` (a job waiting for a referral only from its Next follow-up on)
   - message a connection: recruiters, leaders, friends and referral requests, each with its text ready
   - improve the CV, one or two at most
4. **Order it by value,** not by type: deadlines and shortlisted jobs, then jobs with a referral, then people, then cold applications by Total score. Leave out closed jobs and anyone already contacted.
5. **Links go to the place where the task is done:** the person's LinkedIn profile or an email for a message, the form for an application.

Give the list in the reply. When the user keeps a task sheet for each day, update that day's sheet in place and never make a second one for a day.

## Weekly
On Fridays, or when asked, run the skills in the setting `recipe_weekly`. In the full recipe these are `rejection-reasons`, `market-trends` and `weekly-search-review`. Add which messages and referrals got an answer. Skip it when `Weekly` already has this week.

## Rules
- Plain numbers, no cheering: say it when the effort is behind or when the numbers are too small to judge.
- Never send, apply, message or connect. The user does every task on the list.

## In a chat, without a sheet
Ask what they applied to and who they wrote to, once, and make the list from that.
