# The four sheets: which file each tab is in

The user keeps four Google Sheets and no others for their job search (Sam, 2026-12-30), all in the `Job Search Automator` folder of their My Drive. Skills name a tab; this table says which file it is in, so look here whenever a text only says "the master sheet" or "the sheet".

| File | Tabs | What it is for |
|---|---|---|
| `Jobs` | `Top jobs`, `Applied`, `Expired`, `All jobs`, `Sponsors`, `Scoring` | Every job, and the weights its score is made with. "The master sheet" means this file |
| `Networking` | `People at companies`, `Recruiters`, `Connections`, `How it is rated`, `Summary` | Everyone worth knowing: people at companies applied to, recruiters, and who the user already knows |
| `Companies of Interest` | `Companies` | Employers whose openings are looked up first |
| `Config` | `Settings`, `Runs`, `Progress`, `Weekly`, `Postings` | How the runs work, what they did, what is unfinished, and the saved posting texts |

`tracker-sheet` makes `Jobs` and `Config`, the skill that first needs one makes the others. Never make a fifth sheet: a new list becomes a tab in one of the four. The yearly archive (`Job Search Archive <YYYY>`) and any daily task sheets aren't trackers.

## Finding them
Take a link the prompt gives. Otherwise search the folder for the exact name. A prompt from an older setup gives only one link, to the job sheet: find the others in the same folder. A user may add tabs of their own to any file: leave them alone.

`Scoring` has the layout of `Settings` (`Setting | Value | URL`) and holds only the ten settings the formulas in `Jobs` read: `top_n`, `cv_points`, `sponsorship_points`, `easy_apply_points`, `remote_points`, `remote_not_in`, `leadership_points`, `near_points`, `near_places`, `near_places_2`. They sit next to the formulas because a link to another file that fails for a moment would give every job another score. All other settings are in `Config`. A setting is never in both.

## A user from before v0.38
Older setups have other files. When one of the four isn't there, use the old place, for reading and for writing, and don't create the new file next to it:

| New place | Old place |
|---|---|
| `Jobs` | the file `Job Search Master` |
| `Jobs`, tab `Scoring` | `Job Search Master`, tab `Settings` |
| `Networking`, tab `Connections` | `Job Search Master`, tab `Connections` |
| `Networking`, tab `People at companies` | the file `Network Tracker`, tab `Network` |
| `Networking`, tab `Recruiters` | the file `Recruiter Tracker`, tab `Recruiters` |
| `Config`, tabs `Settings`, `Runs`, `Progress`, `Weekly` | the same tabs in `Job Search Master` |
| `Config`, tab `Postings` | the file `Job Postings`, tab `Postings` |

Everything works in the old places. A scheduled run never moves anything: the move is made once, by `tracker-sheet`, when the user asks for it. A file whose name says it is a backup, a copy or in preparation is none of the four.
