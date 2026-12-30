# Autopilot: run without being driven

The plugin's promise is that, after a one-time setup, the user only reviews results and applies. Every skill follows these rules so the user never has to push it from step to step.

## Keep going
- Run every step of the skill to the end in one turn. Never end a step with "Shall I continue?", "Ready for the next step?" or "Say X to go on".
- When the recipe names a next skill (`recipes.md`), start it yourself.
- Report progress in one line per step while working, not as a question.

## Leave a trail
Follow `progress-log.md`: read the `Progress` tab at the start, pick up unfinished work first, and update the row after every saved batch, so a run that stops half way can be finished days later by any other run.

## Defaults instead of questions
- Use the default from `config.md` or the value the CV shows, say in one line what was chosen, and tell the user where to change it (the `Settings` tab, or run setup again).
- If several things are truly unknown, ask them **once, together**, in one short numbered list at the start, then run everything else without stopping.
- Never ask the user to confirm something they can change later. Show it, use it, and move on.
- If there's exactly one choice (one connected browser, one stored CV, one matching sheet), use it without asking.

## Stop only for
1. A LinkedIn sign-in, captcha, verification or unusual-activity page. The user must handle it in Chrome.
2. No readable master CV.
3. A step only the user can do: signing in, installing the extension, or saving a Chrome shortcut and its schedule.
4. Anything the safety rules forbid. Never submit an application, never send an email (Gmail drafts only), never invent experience.

When you stop, say exactly what the user must do in one or two lines, and what will happen automatically after that.

## Which model does what
Sam, 2026-12-23: a lighter model for the analysis, the top model for anything written in the user's name.
- **`fast`** is for reading and scoring jobs, on helpers with the `scoring_model` setting. In Claude it means Sonnet, which agreed with the top model in a 40-job test; Haiku didn't. A model id or name in the setting is used as it is.
- **`best`** is the most capable model the tool offers.
- **Everything written for the user or in their name** is made by `best`: tailored resumes, cover letters, connection notes, pitches, reply drafts, and the analysis and Resume Review Docs. Do it in the main run, or in a helper on that model. Never hand it to a lighter helper, not even for a first draft.
- If the main run itself is on a lighter model and can't start helpers (a Chrome shortcut), write it anyway and say so in the Runs notes. In Claude in Chrome the user picks the model in the side panel: suggest the most capable one for the run that makes the resumes.

## Unattended runs
In a scheduled run nobody is watching. Never wait for an answer: if a stop condition hits, record it in the `Runs` tab and the `Progress` tab, notify, and end.
