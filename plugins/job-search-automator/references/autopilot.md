# Autopilot: run without being driven

The plugin's promise is that, after a one-time setup, the user only reviews results and applies. Every skill follows these rules so the user never has to push it from step to step.

## Keep going
- Run every step of the skill to the end in one turn. Never end a step with "Shall I continue?", "Ready for the next step?" or "Say X to go on".
- When one skill's output is the next skill's input (setup → test scan → resumes, scan → resumes → Friday review), start the next one yourself.
- Report progress in one line per step while working, not as a question.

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

## Unattended runs
In a scheduled run nobody is watching. Never wait for an answer: if a stop condition hits, record it in the `Runs` tab, notify, and end.
