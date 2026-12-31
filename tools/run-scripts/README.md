# Run scripts

Python scripts for bulk work that is slow in a browser: finding postings, listing what to score, checking scores, making files. Back to [tools](../README.md). They are optional. No skill needs them.

**The code is here, your data is not.** Every script reads your own choices and files from the folder in the environment variable `JSA_HOME`. Keep that folder outside this repo, because the repo is public. Never commit a file from it.

## Start

1. Make a folder, for example `~/job-search-data`, and set `JSA_HOME` to it.
2. Copy `profile.example.json` to `$JSA_HOME/profile.json` and change it: which titles fit you, which places, how many years count as met, which companies to read later.
3. Copy the example of each part you want to use: `resume/resume.example.json` to `$JSA_HOME/resume/resume.json`, `recruiters/recruiters.example.json` to `$JSA_HOME/recruiters/recruiters.json`.
4. Export your `Jobs` sheet as .xlsx into a subfolder of the folder in `JSA_EXPORTS`. The scripts take the newest file that matches `*Google_Drive*blob*.xlsx` and has the tab they need.

## The scripts

| Folder | What it does |
|---|---|
| `top-100/queue/` | Scoring list. `refresh.py` lists the jobs to score, `fh.py`, `fh2.py` and `boards.py` find their postings on freehire.me and company job boards, `next.py` prints the next batch, `check.py` checks the scores that were written. `lib.py` holds the shared parts, such as finding lines about sponsorship and clearance. |
| `top-100/recheck/` | Scores older jobs again: `rnext.py` picks a batch and `rcheck.py` checks it. `marks.py` and `unb.py` look for visa and remote marks that may be wrong. |
| `top-100/companies/` | Builds a list of companies to watch from public US (LCA, PERM) and Canadian (LMIA) files, and finds new openings there. |
| `top-100/metadata/` | `mkmeta.py` makes Metadata pages as Word files, styled by `docstyle.py`. |
| `daily-tracker/` | `build.py` makes the daily task file, `ticks.py` lists what was ticked, `combine.py` joins several days for one upload. Its data is in `$JSA_HOME/daily-tracker/`. |
| `resume/` | `build.py` makes resumes that fill exactly two pages, from the lines in `resume.json` only, word for word. |
| `recruiters/` | `rate.py` rates recruiters out of 100 and writes their connection notes. |

They need Python 3 with `openpyxl`, and some also `python-docx`, `beautifulsoup4`, `python-calamine`, pandoc, LibreOffice (`soffice`) and `pdftotext`.
