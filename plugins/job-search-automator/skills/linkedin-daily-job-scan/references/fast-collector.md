# Fast collector

LinkedIn's search page is now an AI results page that is too heavy to read page by page: reading it fills the run's memory after a few pages. Instead, the scan runs `collector.js` (next to this file) inside a LinkedIn tab. It asks LinkedIn for the plain result list, 10 cards per request, and for job descriptions, the same way the page itself loads them. It keeps cards in the tab, scores them with the quick-score rubric as code, and gives Claude only compact lines. Claude never sees the raw pages.

It is read-only: it only loads result lists and job descriptions. It never clicks, applies, saves, messages or changes anything.

## Which searches use it
- **Keyword searches:** any `search` URL with a `keywords` parameter, on `/jobs/search/` or `/jobs/search-results/`. Its filters (`geoId`, `location`, `f_TPR`, `f_E`, `f_WT`, `f_JT`, `distance` and others) carry over. Tracking parameters are dropped.
- **Page searches:** URLs with `showHowYouFit` or an `origin` of `QUALIFICATION_LANDING` or `SEMANTIC_SEARCH_LANDING_PAGE` (LinkedIn Premium and AI searches) can't be fetched this way. Read the first 2 result pages of those in a second LinkedIn tab (so the collector's tab keeps its data), quick-score their new cards by hand, and close that tab.

## Steps
1. **Load it.** Open one new tab at `https://www.linkedin.com/jobs/`. Check for a checkpoint. Read `collector.js` (in a shortcut, from raw GitHub) and run the whole file in one `javascript_tool` call on that tab. It answers `JSA ready`.
2. **Build the profile** from the CV's target profile and the location settings, as JavaScript regex strings (case-insensitive), following `two-pass-scoring.md`:
   - `same`: title patterns for the CV's own role family and function (40 points). Each pattern must name the function or domain, not only the level: `firmware.*(manager|director|head)` is right, `software engineering manager` alone lets every generic manager title through.
   - `adjacent`: adjacent functions (25 points)
   - `domain`: core domain and technology words (10 points for a title with only these, plus 7 each, up to 20)
   - `level`: the user's level on the collector's scale: 1 junior, 2 engineer, 3 senior, 4 staff, principal, lead or manager, 5 senior manager, 6 head or director, 7 senior director, 8 VP
   - `locations`: patterns for the places in the `locations` setting, plus the relocation places (for `relocation` `yes`, every place in those countries). Cards often show only `City, ST`, so for a country use patterns for its name and its state or province names and codes (for example `, (WA|CA|TX)$|Washington|California|Texas` and so on for every state). `remote: true` if `work_mode` includes remote
   - `exclude`: profile dealbreakers visible on a card (contract type, internships, a country the user can't work in)
3. **Start the sweep** in one call:
   ```js
   JSA.start({ day: '<YYYY-MM-DD>', searches: [{name, url}, ...], max: <max_jobs_per_search>,
     parallel: <parallel_searches>, laterRun: <true if today already has a Scan row in Runs>,
     seenIds: [<every Job ID in the master All jobs tab and this year's archive>], seenKeys: [<repost keys of All jobs rows found in the last 30 days>], profile: {...} })
   ```
   It returns at once and keeps working in the background. Repost keys follow `sheet-and-notification.md`.
4. **Wait** with `await JSA.wait(40)` repeatedly (each call returns within 40 seconds; one call can't run longer than 45). It returns the totals per search. A full sweep of 6 searches at 1,000 cards each takes about 15 to 25 minutes. If `stopped` is set, LinkedIn sent a sign-in, rate-limit or verification response: stop the run as the skill's hard rules say.
   `javascript_tool` returns only about 1,000 characters, so keep the calls above to short answers. To read anything longer, show it in the page and read it with `get_page_text`: run `JSA.show(<text>)`, then call `get_page_text` on the tab (up to about 45 KB per read).
4b. **Reach the daily floor.** On the day's first run (`laterRun` false), if `cardsRead` in the final status is below `min_cards_per_day` (default 1000), start again with the same keyword searches, each with `f_TPR=r2592000` (past month) in place of `f_TPR=r604800`, named `<name> (past month)`. Cards the tab already holds are skipped. Wait as in step 4. If the total is still below the floor, go on with what there is and note `<n> cards read, below the floor` in the Runs row. When writing Source search, drop the ` (past month)` suffix.
4c. **Save every new card.** `JSA.rows(<found>, from, n)` gives the new cards as tab-separated rows in the `All jobs` column order (A to S: Status `New`, Fit score `<quick> (card)`, Score type `Quick`, other Deep columns blank), skipping cards with quick score 0. `<found>` is the run start, `YYYY-MM-DD HH:MM`. Read 200 at a time (`JSA.show(JSA.rows(found, 0, 200))`, then `get_page_text`, about 40 KB) and append them with the Sheets connector. Without a connector, paste them through the page as `running-in-chrome.md` describes under Paste rows. `JSA.status()` gives `rowsTotal`.
5. **Pick the jobs to read.** `JSA.show(JSA.top(150))`, then `get_page_text`, gives the best new cards by quick score, one per line: `quick score|job ID|title|company|location|posted date|search`. Look over them and choose `deep_score_n` to read in full. Drop any whose title clearly isn't a fit, even with a good quick score, and use the next ones instead.
6. **Fetch the JDs:** `JSA.fetchJDs([ids])`, then `JSA.wait(40)` until it's done.
7. **Read them** 8 at a time: `JSA.show(JSA.jd([ids]))`, then `get_page_text` (about 35 KB for 8). Each JD comes with LinkedIn's criteria, `apply` (`Easy Apply` or `Company site`), `flags` (every line about sponsorship, visas, citizenship, US person, ITAR or export control, clearance) and `years` (every line naming years of experience), then the JD text with benefits and equal-opportunity boilerplate removed, a long company introduction skipped, cut to 4,500 characters. Score from these. The flags are pulled from the full JD, boilerplate included, so they are the work-authorization check.
8. **Check postings (expiry check).** After the JDs are read, run `JSA.checkOpen([ids])` with the IDs `sheet-and-notification.md` lists under Expiry check, then `JSA.wait(40)` until `running` is false, and read `JSA.openStates(true)`: one `id:state` line for each posting that isn't open (`closed`, `removed` or `unknown`); every other ID checked is open. `JSA.applyTypes()` gives `id:Easy Apply` or `id:Company site` for every open posting checked, to fill a blank Apply type. It uses the same pace and the same stop rule as the sweep. Tested on a closed posting: the guest page shows `No longer accepting applications` (class `closed-job__flavor--closed`), and a removed posting returns 404.
9. **Remember the sweep.** The collector stores today's swept job IDs in this browser (`localStorage` key `jsa_swept`, IDs only). A later run of the same day treats them as seen, sorts results newest first, and moves on after 5 result pages in a row with nothing new.

## Pace
- `parallel_searches` (default 2, at most 3) searches are swept at the same time, each with 2 to 3.5 seconds between requests. Never lower the gap below 1.5 seconds or raise the streams above 3: more traffic raises the chance that LinkedIn restricts the user's account.
- Don't open more tabs for speed: Claude in Chrome runs one browser action at a time, so extra tabs don't help. The collector's background requests are where the parallel work happens.

## If it doesn't work
If the collector returns no cards for every search (for example LinkedIn changed its result list), fall back to reading result pages in the tab as the skill's older steps did (scroll, read cards, next page), and note `collector failed` in the Runs row.
