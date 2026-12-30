---
name: "rank-jobs"
description: "Ranks scored jobs by CV fit and the user's priorities, such as visa, remote, leadership or location. Use for \"rank my jobs\", \"refresh my Top jobs\" or \"which should I apply to first?\"."
---

# Rank Jobs

Turn scored jobs into one list, best first. The CV match counts most; the rest of the 100 points follow the user's own priorities.

Follow `${CLAUDE_PLUGIN_ROOT}/references/job-record.md`, and `${CLAUDE_PLUGIN_ROOT}/references/total-score.md` for the points.

## In a chat
Take the scored jobs from the conversation. If some have no score, rank only those that do and name the others. Ask once for the user's priorities, in order, unless they are known: visa sponsorship, remote work, a leadership role, being near home, quick applications. Without an answer, rank by CV fit and a new posting. Give the table `total-score.md` describes, best first, and one line on why the first is first.

## In a sheet
Also follow `${CLAUDE_PLUGIN_ROOT}/references/config.md`, `${CLAUDE_PLUGIN_ROOT}/references/job-rows.md` and `${CLAUDE_PLUGIN_ROOT}/references/drive-layout.md` (Job Ref).
1. **Rank bonus:** for each open scored job whose company's record isn't counted yet, add the sponsorship level, as `total-score.md` describes, from the `Sponsors` tab, then from the counts in `Companies of Interest`. Keep what the posting itself said, and keep the higher of the two levels. A blank record is unknown: no points. If the user needs sponsorship and `Sponsors` has no rows at all, say so in the `Runs` row. The formula turns the bonus into points: never write the Total score.
2. **Read the `Top jobs` view.** It shows the best `top_n` open jobs, plus every `Resume-Ready` job and every job a referral was asked for further down. If the formulas are missing or show `#REF!`, `tracker-sheet` repairs them.
3. **Company site first,** only when `apply_first` is `company site`: for each of the first `pipeline_n` jobs whose Job link is on LinkedIn or another job site and whose Notes are blank, look for the same opening (company, title and place) on the employer's own site: a link already in `Job Postings`, then the company's board, then one web search. If it is there, write `Apply here: <link>` in Notes. Leave the Job link as it is, because runs find the row by it. Never for a staffing agency.
4. **Job Refs:** give each job in `Top jobs` without one its Job Ref, `DDMMYYYYHHMMxx_`, from this run's start time and its rank. Write it in `All jobs` (find the row by its link). Never change an existing one.
5. **Sort `All jobs`,** as below, as the very last write.
6. Return the first `pipeline_n` rows: Job Ref, score, title, company, place, link.

With no newly scored job, no blank Job Ref and nothing out of order, end without writing.

## Sorting `All jobs`
Every tab that lists jobs is sorted by Total score, highest first (Sam, 2026-12-30). The views sort themselves. `All jobs` holds the stored rows, so one skill sorts it: this one, as its last write. New unscored rows belong below the scored ones, where the search adds them.

Sorting moves rows, so a run that still holds old row numbers would write to the wrong job. Sort only when no other run is writing (no `In progress` row in `Progress`, and no `Running` row in `Runs`, updated less than 45 minutes ago, other than this run's own) and all of this run's own writes and helpers are finished. Otherwise leave it for the next run.

- **With the Sheets connector:** read the tab's `basicFilter`, then send one `update_spreadsheet` call with three requests, so nothing can come in between:
  1. `clearBasicFilter` (sorting under a filter leaves the hidden rows behind);
  2. `sortRange` over row 2 to the last filled row, columns A to AO, with `sortSpecs` D descending, then AL (Estimate) descending;
  3. `setBasicFilter` with the same columns and criteria as before, and no `sortSpecs`. Leave it out when there was no filter.
  Rows without a score end up last, best Estimate first.
- **Through the page:** skip it, and say so in the `Runs` row. The next run with the connector does it.

Then read back the first five rows and the row count: scores going down, no row lost, and D1 still fills the column.
