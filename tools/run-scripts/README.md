# Scripts behind the scheduled runs

Python scripts that the maintainer's own scheduled runs use beside the plugin, for bulk work that is slow in a browser. Back to [tools](../README.md). They are not part of the plugin, and no skill needs them.

They are copies. The runs use the originals in the project's shared folder `/mnt/project-files/`, under the same folder names, and a sync script there updates this folder. Change the original first, then sync. The paths in the scripts are the ones of that machine, and the data files they read (exports, queues, settings) are not here.

This repo is public, so the copies hold no names, contacts, CV text or sheet ids. Two things differ from the originals: the name under a message comes from `sign_name` in `state.json`, and the list `NOS` in `refresh.py` (companies to read later) is empty.

| Folder | What it does |
|---|---|
| `top-100/queue/` | Night scoring. `refresh.py` lists the jobs to score, `fh.py`, `fh2.py` and `boards.py` find their full postings on freehire.me and company job boards, `next.py` prints the next batch, `check.py` checks the scores that were written. `lib.py` holds the shared parts, such as finding lines about sponsorship and clearance. |
| `top-100/recheck/` | Scores older jobs again: `rnext.py` picks a batch and `rcheck.py` checks it. `marks.py` and `unb.py` look for visa and remote marks that may be wrong. |
| `top-100/companies/` | Builds the Companies of Interest list from public US (LCA, PERM) and Canadian (LMIA) files, and finds new openings at those companies. |
| `top-100/metadata/` | `mkmeta.py` makes the Metadata pages as Word files. It uses the styling in `metadata-pages/compose.py`. |
| `metadata-pages/` | `compose.py` joins a job's older documents into one Metadata page. |
| `daily-tracker/` | `build.py` makes the daily task file, `ticks.py` lists what was ticked, `combine.py` joins several days for one upload. |

They need Python 3 with `openpyxl`, and some also `python-docx`, `beautifulsoup4`, `python-calamine` and pandoc.
