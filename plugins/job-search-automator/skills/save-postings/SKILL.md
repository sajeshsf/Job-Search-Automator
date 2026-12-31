---
name: "save-postings"
description: "Saves the full text of job postings so each is read only once. Use for \"save this posting\", \"get the full descriptions for my jobs\" or \"the postings are missing\". Never applies."
---

# Save Postings

Find the full posting of every listed job that has none saved, and keep a copy. Scoring, resumes and interview prep then work from the copy, also after the posting is taken down.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, and `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md` for the `Postings` tab, the reading order and how a copy is saved. `${CLAUDE_PLUGIN_ROOT}/references/companies-of-interest.md` says which companies are in which group.

## Hard rules
- LinkedIn only when `linkedin_search` is `on` in Settings, `${CLAUDE_PLUGIN_ROOT}/references/config.md` (a sheet that has `search` rows but no `linkedin_search` row counts as `on`), and then under its rules (`${CLAUDE_PLUGIN_ROOT}/references/running-in-chrome.md`, Pace on LinkedIn): one request at a time with 2 seconds after each, inside the collector's budget, stopping at any sign-in, captcha, verification or rate limit.
- Never open a posting that has a saved copy.
- Save the text as posted. Never save a summary as if it were the posting.

## In a sheet
1. **Queue:** list the jobs that are waiting and have no copy, in the reading order.
2. **Find them** as `references/where-to-look.md` describes: job boards for all of them; then the web for companies of interest; then LinkedIn for the rest. Load the collector as `${CLAUDE_PLUGIN_ROOT}/references/collector.md` step 1 describes, or use the tab the search left open. Leave the last-resort web searches to the night run.
3. **Save** every 25 to 50 as you go, never only at the end.
4. A posting that says it is closed is marked as `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md` says under Closing a job. One that no source has gets `JD unavailable <YYYY-MM-DD>` in Gaps, only after every source had its turn.
5. Append a `Runs` row with Type `Postings`: postings saved, and `boards <n>, LinkedIn <n>, web <n>, still to find <n>`. Keep the `Postings` row of `Progress` right.

**The late read** is the same, started at least 6 hours after the last search, when the request budget is free again. **Without a browser,** use only the web search, and only for jobs whose LinkedIn turn has passed.

There are no routine checks of whether postings are still open. Check certain jobs only when the user asks.

## In a chat
For a link or a pasted posting, give back the full text under a line with title, company, place, posted date and link, and keep it for the next skill. If the page can't be read, ask the user to paste it.
