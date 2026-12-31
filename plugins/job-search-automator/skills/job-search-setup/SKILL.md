---
name: "job-search-setup"
description: "Sets up a job search for a new user: CV, places, what to automate, tracker sheet, schedule. Use for \"set up my job search\", \"get started\" or \"change my job search setup\". Never applies."
---

# Job Search Setup

Take a user from install to a job search that runs the way they want, after **one** message with questions. Work for any user: never assume a name, time zone, role, place or level. Their data goes only into their own Google Drive.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, `${CLAUDE_PLUGIN_ROOT}/references/autopilot.md`, `${CLAUDE_PLUGIN_ROOT}/references/config.md` and `${CLAUDE_PLUGIN_ROOT}/references/recipes.md`. Each step below is done by the skill it names. If that skill isn't available, do what this file says and go on.

If the user already has job sheets with settings (`${CLAUDE_PLUGIN_ROOT}/references/files.md`), show them in a short list, change only what they ask for, and do only the steps that still need doing. Never replace their rows, and never add recipe rows or `linkedin_search` to a sheet that worked without them, unless they ask.

## Hard rules
- **Never submit an application,** and never message, connect, follow or save anything on LinkedIn.
- **Never invent the user's details.** What the CV doesn't show goes in the question list.
- Stop at any sign-in, captcha or verification page and ask the user to deal with it.

## Step 1: One message, everything needed
Check quietly what is connected: Google Drive, Sheets, Docs and Gmail, a browser in the user's own Chrome, and a scheduler. Then ask, as a short numbered list, only what isn't known, pre-filled from the CV where it shows it:
1. **The CV:** upload it or attach it from Google Drive.
2. **What should I do for you?** Offer the ready-made recipes in plain words: only resumes and letters; a daily list of the best jobs; the same with visa sponsorship; follow-up on jobs already applied to; or finding people first. They can also name single things.

Only if they want jobs found:

3. **Where:** cities, regions or countries; remote, hybrid or on-site; and whether they would relocate, and where to. Say that searches and scoring both use it.
4. **Work permit:** do they need sponsorship where the jobs are, which kind, and do they already hold it?
5. **What matters most** besides the CV match, in order: sponsorship, remote work, a leadership role, being near home (and where that is), quick applications. Optional.
6. **LinkedIn:** should I search LinkedIn in your own Chrome? Say plainly: "LinkedIn's user agreement doesn't allow automated access. The search reads slowly and never clicks or applies, but LinkedIn could restrict your account. Without it I search companies' own job boards, and give you LinkedIn links to open yourself." **It is off unless they say yes.**
7. **Companies** they would like to work for. Optional.
8. **Times:** when their computer and Chrome are on in the evening, the hours they sleep, and their time zone if it isn't clear. Optional; the defaults are 20:00 and 23:00 to 08:00.

Say what happens next, then wait. This is the only question of the setup.

**For "only resumes and letters",** ask nothing beyond the CV: store it if Drive is there, say which skills to use and how to ask for them, and stop here. No sheet, no schedule.

## Step 2: Set it up
1. **CV:** store it as `${CLAUDE_PLUGIN_ROOT}/references/master-cv.md` says.
2. **Sheet:** `tracker-sheet` creates the folder, the sheets `Jobs` and `Config` and their tabs.
3. **Settings:** write their answers and every default of `config.md` they don't have yet, each in the tab `config.md` gives (`${CLAUDE_PLUGIN_ROOT}/config/settings.example.csv` shows the layout): `cv_drive_link`, `locations`, `work_mode`, `relocation`, `work_authorization`, the six recipe rows of the recipe they chose, and `linkedin_search` (`off`, or `on` when they said yes). Set the point settings by their priorities, as the example in `${CLAUDE_PLUGIN_ROOT}/references/total-score.md` shows, so they add up to 100. `start_date` is today for a new user, or the day they name if they were already searching; never add it to a sheet that worked without it, unless they ask; a user who needs no sponsorship and gave no priorities gets `cv_points` 90.
4. **Searches:** `build-searches` makes 3 to 8 from the CV and the places. With LinkedIn off, still make them: the user can open the links.
5. **Companies:** `employer-list` adds the ones they named. For a user who needs a permit, it fills itself during the runs.

## Step 3: Show that it works
Say that a short test is running. For a daily list: search once (`linkedin-search` on the first search only with at most 20 cards and no daily floor when LinkedIn is on, otherwise `job-board-search` for up to 3 companies), save and score at most 5 jobs, rank them, and make one resume for the best one. In the test, never run `JSA.commit()` and write no `Runs` rows, so the first real run still reads everything. For the other recipes, run their first skill once on something real.

## Step 4: Schedule
`schedule-runs` schedules the runs whose recipe isn't empty.

## Step 5: Wrap up
In a few lines:
- links to the sheet, the folder and the sample
- what runs when, and that Chrome must be open for a LinkedIn search
- what they do: open `Top jobs`, review each resume and job, apply themselves, then say "I applied to <company>". Nothing is ever submitted, sent or messaged for them
- how to change things: edit `Settings`, or say it here ("stop finding contacts", "add a search", "turn LinkedIn on")
