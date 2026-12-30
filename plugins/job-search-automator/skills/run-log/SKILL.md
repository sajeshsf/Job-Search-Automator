---
name: "run-log"
description: "Shows and keeps the log of job search runs: what ran, what is unfinished, where to go on. Use for \"what is left to do?\", \"did last night's run work?\" or \"pick up where you left off\"."
---

# Run Log

Answer where the job search stands, and make sure work that stopped half way can be picked up by anyone, days later.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`. The log is two tabs of the master sheet (`${CLAUDE_PLUGIN_ROOT}/references/config.md` says where it is): `Progress` holds what is unfinished (`${CLAUDE_PLUGIN_ROOT}/references/progress-log.md`), `Runs` holds the history (`references/runs-tab.md`).

## "Where are we?" or "did it run?"
Read both tabs, then check the claims against the sheet itself: saved rows count, not the log. Answer in this order: what needs the user, what is unfinished and its next step, what ran since they last asked, with numbers. A run that was due and left no row didn't run: say so.

## "Pick up where you left off"
Take the oldest row that isn't `Done`, following the rules for older work in `progress-log.md`. Set the row right if the sheet says otherwise. Then do the step in "Pick up here", with the skill it names. When that skill isn't available, tell the user which one it needs.

## Before stopping any longer piece of work
Write or update its `Progress` row, so the next step is clear to someone who knows nothing about this run. If work stopped and left no row, make one from what the sheet and Drive really hold.

## Without a sheet
Give the same thing in the chat, short enough to paste into a new one: done so far, left to do, next step, and the record as a table.

Never put personal details, message texts or anything secret in the log.
