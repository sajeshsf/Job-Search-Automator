# Searches built from the CV

Propose 3 to 8 LinkedIn searches that together cover the jobs this CV is most competitive for. Use only what the CV and the user's answers show. Never assume a seniority, domain or location the CV doesn't support.

## 1. Read the target profile from the CV
- **Current title** and the 2 most recent titles
- **Level:** individual contributor, lead, manager, head, director, executive. Take it from titles, team sizes and scope.
- **Function:** for example firmware, data engineering, product design
- **Core domains and technologies:** the 3 to 5 that recur across roles and achievements
- **Locations:** from the user's location answer (`locations`, `work_mode`, `relocation`), never guessed from the CV. The CV only pre-fills the question.

## 2. Pick the queries
Build a mix, so the sweep catches different wordings of the same job:
1. **Same title:** the current title, cleaned of company-specific words.
2. **Next level up:** the same function one level higher, if the CV shows scope for it (for example "Senior Manager" to "Head of" or "Director").
3. **Adjacent titles:** 1 or 2 other titles for the same work (for example "Firmware Engineering Manager" and "Embedded Software Lead").
4. **Domain query:** the function plus the strongest domain (for example "Embedded Software Automotive").

Use plain keywords without quotes or Boolean operators, because LinkedIn's keyword box matches loosely and quotes can drop good results.

## 3. Add filters
- Location and work mode from the user's answer. For each title, build exactly these searches, and no wider ones:
  - **Each place in `locations`** that isn't remote, with the work-mode filters for the modes they accept other than remote (on-site, hybrid). Skip this if they accept only remote.
  - **Remote:** if `work_mode` includes remote, one search per country in `locations` with the remote filter.
  - **Relocation anywhere:** if `relocation` is `yes`, one country-wide search per country with no work-mode filter. If it is `yes: <places>`, one search per named place instead.
  Drop any search identical to another: a country in `locations` with every work mode accepted already covers that country's remote and relocation searches.
  If this makes more than 8 searches, keep the strongest titles and merge places into their country (for example `United States` instead of three US cities) rather than drop a place.
- Seniority (`f_E`) matching the level and the level above.
- Past week (`f_TPR=r604800`).
Build the URLs as `search-urls.md` describes.

## 4. Show
Show the user each search as a name, the keywords, the location and filters, and one line on why it fits the CV. Don't wait for confirmation: use them, and tell the user they can edit the `Settings` tab any time. Keep their own pasted URLs exactly as written.

The weekly review may suggest changes to these searches. Apply them only when the user agrees.
