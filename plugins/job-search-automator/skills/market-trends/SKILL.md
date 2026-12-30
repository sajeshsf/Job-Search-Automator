---
name: "market-trends"
description: "Finds hiring, skills, visa and remote-work trends for the user's role, each with a dated source. Use for \"what are the job market trends for me?\" or \"are H-1B rules changing?\"."
---

# Market Trends

Tell the user what is changing in the market for their kind of role, and what it means for their search. Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, and `references/market-trends.md` for the topics, the queries and how to write each point.

## Hard rules
- **Private by default.** Queries use only generic terms: role family, level, domain and skill words, country, and permit type such as `H-1B`. Never the user's name, employers, contact details or CV text.
- **Every claim names its source and date.** Mark one older than 6 months as dated, and never present an opinion piece as data. If the web can't be reached, say so and stop: never answer from memory as if it were current.
- Keep what the user's own data shows and what the market shows apart.
- For immigration, say whether a rule is in effect, proposed or blocked, and whether it touches this user. This isn't legal advice.

## Steps
1. **Who is this for:** role, level, domains, places and work status, from Settings (`${CLAUDE_PLUGIN_ROOT}/references/config.md`) and the CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`), or from what the user says. Ask once if the role or country is unknown.
2. **Own data,** only with a sheet: the table in part 1 of the reference.
3. **The market:** about one search per topic, reading the best one or two results.
4. **What to change:** at most three suggestions, each tied to a figure or a source, naming the setting. Never change settings yourself.

In a run, pass this on to `weekly-search-review`. In a chat, answer in half a page, the biggest change first.
