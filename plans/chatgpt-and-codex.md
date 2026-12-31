# Plan: ChatGPT and Codex

State: approved by the maintainer as part of the small-skills plan. Not started. Waits for the check of the first full night on the current layout, and for PR 45 (smaller modules).

## What the user gets
The same 32 skills in ChatGPT and in Codex, installed from this repository or as single zips, with one guide for what differs.

## Build, in this order
1. **Plain actions.** Replace tool names that only Claude has (`javascript_tool`, `get_page_text`, Claude in Chrome) in the skills and shared files by what is done: run the script in the tab, read the page text. The exact tool goes in a guide per AI tool, the first one for Claude, so nothing changes for present users.
2. **The guide for ChatGPT and Codex:** how to install; which tool reads and writes the sheet, opens a page, runs a script and saves a file; how a run is scheduled; which models `fast` and `best` mean.
3. **40 made-up test jobs** and a made-up CV in `tools/`, with the scores of Claude's top model as the reference. No real posting, sheet or CV.
4. **Recipes, one at a time:** "resume and letter" first (needs only a CV), then the daily list.

## Known so far
- v0.33.0 installed unchanged in Codex CLI 0.180.0 through `.claude-plugin/marketplace.json`. Nothing was run.
- Codex cuts its skill list at about 8,000 characters, so descriptions stay under 200.

## To find out
- Writing to Google Sheets from there.
- Whether the LinkedIn collector runs in its browser extension. LinkedIn search stays off by default.

## Done when
- Its scores on the 40 jobs agree with the reference at 0.80 or better (rank agreement), and it misses no dealbreaker.
- One "resume and letter" run and one daily list finish without help.

## Needed from the maintainer
1. An account on ChatGPT, signed in.
2. Running the test prompts there, because Claude can't sign in to it.
