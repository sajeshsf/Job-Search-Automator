---
name: "build-searches"
description: "Builds or changes job search URLs from a CV and location preferences. Use for \"build searches from my CV\", \"change my job search filters\" or \"add a search for director roles\"."
---

# Build Searches

Turn a CV and the places someone wants to work into 3 to 8 LinkedIn searches they can open, or that `linkedin-search` runs for them. This skill only writes URLs: it opens nothing on LinkedIn.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`. In a sheet, also `${CLAUDE_PLUGIN_ROOT}/references/config.md` for the `Settings` tab.

## Steps
1. **Read** the CV (`${CLAUDE_PLUGIN_ROOT}/references/master-cv.md`) and the location preference: `locations`, `work_mode` and `relocation` from Settings, or from what the user says. If the location is missing and the user is there, ask once, in three parts: where; remote, hybrid or on-site; and whether they would relocate. Otherwise use the CV's location and say so.
2. **Build** the searches as `references/search-from-cv.md` describes, with URLs as `references/search-urls.md` describes. Keep every URL the user pasted exactly as written.
3. **Show** each one: name, keywords, place and filters, link, and one line on why it fits. Don't wait for a yes.
4. **Save:** with a `Settings` tab, add or change only the `search` rows this is about (name in Value, link in URL). Never remove a row the user didn't name. Without one, the list in the chat is the result.

To change a search, edit that one row. When the user asks for something the CV doesn't support, build it as asked and say in one line what is missing.
