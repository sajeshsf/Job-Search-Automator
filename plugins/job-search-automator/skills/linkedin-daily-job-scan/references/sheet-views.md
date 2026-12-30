# Sheet views (since v0.18.0)

`Top jobs`, `Applied` and `Expired` are formula views of `All jobs`, so each job is stored once. Install them once (setup, or `migration-v0.34.md`) and never write rows into them. Each tab holds one formula, in **A1**, that makes the header row and the rows below it; every other cell of the tab is empty. (Up to v0.33 the formula was in A2: sorting the tab through its filter moved it down the sheet, and the first rows went empty, seen 2026-12-30. Row 1 is never sorted.) Since v0.34.0 (Sam, 2026-12-30) `Top jobs` has exactly ten columns, `All jobs` A to J in the same order, and nothing else. `Applied` and `Expired` start with `All jobs` A to U in the same order, for muscle memory, and their own extra columns come after U. Protect each view tab with a warning-only protected range, description `View of All jobs: edit Status in All jobs`, so the user gets a warning before typing there.

Write each formula with the formula-update call (not as a value). Copy them exactly: `INDEX(j,,n)` is column n of `All jobs` (1 = A, 27 = AA, 41 = AO).

## All jobs D1: Total score
```
={"Total score";ARRAYFORMULA(LET(asof,IFERROR(DATEVALUE(TO_TEXT(AC2:AC)),IFERROR(DATEVALUE(TO_TEXT(AH2:AH)),TODAY())),set,LAMBDA(n,d,TO_TEXT(IFERROR(VLOOKUP(n,Settings!A:B,2,FALSE),d))),nth,LAMBDA(t,i,IFERROR(VALUE(INDEX(SPLIT(t,";"),1,i)),0)),list,LAMBDA(n,IF(TRIM(set(n,""))="","a^","\b("&SUBSTITUTE(REGEXREPLACE(TRIM(set(n,"")),"\s*;\s*","|"),".","\.")&")\b")),cv,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(AK2:AK),"^\d+")),0)*nth(set("cv_points",80),1)/100),fresh,IFERROR(LOOKUP(asof-DATEVALUE(TO_TEXT(Q2:Q)),{-9999,-1,2,4,8},{0,5,3,1,0}),0),visa,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(AA2:AA),"(?i)visa (\d+)")),0)*nth(set("sponsorship_points",10),1)/10),loc,TO_TEXT(K2:K),note,TO_TEXT(AA2:AA),title,TO_TEXT(C2:C),isremote,IF(REGEXMATCH(note,"(?i)not remote"),0,IF(REGEXMATCH(note,"(?i)\bremote\b"),1,REGEXMATCH(loc,"(?i)\bremote\b")*NOT(REGEXMATCH(loc,"(?i);\s*remote$"))*NOT(REGEXMATCH(loc,list("remote_not_in"))))),remote,isremote*nth(set("remote_points",0),1),near,IF(remote>0,0,IF(REGEXMATCH(loc,list("near_places")),nth(set("near_points",0),1),IF(REGEXMATCH(loc,list("near_places_2")),nth(set("near_points",0),2),0))),lead,IF(REGEXMATCH(title,"(?i)\b(product|program|project|account|case|delivery|success|marketing|sales|product line|community|office) (manager|mgr|director|lead|leader|owner)\b|\bsales\b"),0,IF(REGEXMATCH(title,"(?i)\b(head|director|vice president|s?vp|chief|cto|manager|mgr|group lead)\b"),nth(set("leadership_points",0),1),IF(REGEXMATCH(title,"(?i)\b(lead|leader|founding|supervisor)\b"),nth(set("leadership_points",0),2),0))),easy,IF(F2:F="Resume Only",nth(set("easy_apply_points",5),1),0),none,(W2:W="")+(W2:W="Quick")+(AK2:AK="")>0,total,cv+fresh+visa+remote+near+lead+easy,IF(none,,IF(total>100,100,total))))}
```
The one score the user reads, from 0 to 100 (Sam, 2026-12-23). The parts and their settings are in `two-pass-scoring.md` under Total score (since v0.32.0 the user's priorities decide them). How the formula reads them:
- **CV match:** the CV fit in AK, scaled to `cv_points`.
- **Sponsorship:** the number after `visa` in AA is a level from 0 to 10, scaled to `sponsorship_points`. Runs write the level, never the scaled points.
- **Remote:** `remote_points` when AA says `remote`, or when AA has no such mark and the location says so. `not remote` in AA always wins. A location that only ends in `; Remote` after a city doesn't count by itself: job boards set that flag on hybrid jobs too. Nor does a remote job in a place named in `remote_not_in`.
- **Leadership:** from the title: the first number of `leadership_points` for head, director, VP, chief and manager titles, the second for lead, founding and supervisor titles. Product, program, project, account and sales roles don't count.
- **Near home:** when the job isn't remote: the first number of `near_points` for a place in `near_places`, the second for one in `near_places_2`. Places match whole words and capital letters, so `CO` and `Aurora, CO` both work.
- **Quick to apply** (`easy_apply_points`, when Apply type is `Resume Only`) and **new posting** (5 if posted today or yesterday, 3 within 3 days, 1 within 7).

The posting's age is counted on the Applied Date (AC), or the date it expired (AH), so it doesn't drift for a job applied to; for every other job it is counted today. Unscored jobs (Score type `Quick`, or a blank AK) stay blank. (Read AC and AH with their own `TO_TEXT`: an `IF` between them drops the date format, and the age then counts from today.) The formula fills the whole column: **never write a value into column D**, not even in one cell, because the whole column then shows `#REF!`. Leaving D empty in a pasted row is fine.

**An older sheet:** E1 of `All jobs` is `Status` in the current layout. If it isn't, run `${CLAUDE_PLUGIN_ROOT}/references/migration-v0.34.md` before writing anything.

## All jobs AM1: Score breakdown
```
={"Score breakdown";ARRAYFORMULA(LET(asof,IFERROR(DATEVALUE(TO_TEXT(AC2:AC)),IFERROR(DATEVALUE(TO_TEXT(AH2:AH)),TODAY())),set,LAMBDA(n,d,TO_TEXT(IFERROR(VLOOKUP(n,Settings!A:B,2,FALSE),d))),nth,LAMBDA(t,i,IFERROR(VALUE(INDEX(SPLIT(t,";"),1,i)),0)),list,LAMBDA(n,IF(TRIM(set(n,""))="","a^","\b("&SUBSTITUTE(REGEXREPLACE(TRIM(set(n,"")),"\s*;\s*","|"),".","\.")&")\b")),cv,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(AK2:AK),"^\d+")),0)*nth(set("cv_points",80),1)/100),fresh,IFERROR(LOOKUP(asof-DATEVALUE(TO_TEXT(Q2:Q)),{-9999,-1,2,4,8},{0,5,3,1,0}),0),visa,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(AA2:AA),"(?i)visa (\d+)")),0)*nth(set("sponsorship_points",10),1)/10),loc,TO_TEXT(K2:K),note,TO_TEXT(AA2:AA),title,TO_TEXT(C2:C),isremote,IF(REGEXMATCH(note,"(?i)not remote"),0,IF(REGEXMATCH(note,"(?i)\bremote\b"),1,REGEXMATCH(loc,"(?i)\bremote\b")*NOT(REGEXMATCH(loc,"(?i);\s*remote$"))*NOT(REGEXMATCH(loc,list("remote_not_in"))))),remote,isremote*nth(set("remote_points",0),1),near,IF(remote>0,0,IF(REGEXMATCH(loc,list("near_places")),nth(set("near_points",0),1),IF(REGEXMATCH(loc,list("near_places_2")),nth(set("near_points",0),2),0))),lead,IF(REGEXMATCH(title,"(?i)\b(product|program|project|account|case|delivery|success|marketing|sales|product line|community|office) (manager|mgr|director|lead|leader|owner)\b|\bsales\b"),0,IF(REGEXMATCH(title,"(?i)\b(head|director|vice president|s?vp|chief|cto|manager|mgr|group lead)\b"),nth(set("leadership_points",0),1),IF(REGEXMATCH(title,"(?i)\b(lead|leader|founding|supervisor)\b"),nth(set("leadership_points",0),2),0))),easy,IF(F2:F="Resume Only",nth(set("easy_apply_points",5),1),0),none,(W2:W="")+(W2:W="Quick")+(AK2:AK="")>0,IF(none,,cv&" CV match ("&AK2:AK&"%)"&IF(visa>0," + "&visa&" sponsorship","")&IF(remote>0," + "&remote&" remote","")&IF(lead>0," + "&lead&" leadership","")&IF(near>0," + "&near&" near home","")&IF(easy>0," + "&easy&" quick to apply","")&IF(fresh>0," + "&fresh&" new posting",""))))}
```
The same parts as text, such as `44 CV match (74%) + 18 sponsorship + 10 remote + 7 leadership`. If you change how a part is counted, change it in both formulas. Never write into column AM either.

Format D, T, U, AK and AL as plain numbers (`0`).

## Top jobs A1
```
=ARRAYFORMULA(IFERROR(VSTACK({"Job Ref","Company","Title","Total score","Status","Apply type","Job link","Final Resume link","Final CL link","Connection"},LET(j,'All jobs'!A2:AO,ok,((INDEX(j,,4)<>"")+(INDEX(j,,6)="Referral")>0)*REGEXMATCH(INDEX(j,,5)&"","^(Pending|Resume-Ready)$"),v,SORT(FILTER({CHOOSECOLS(j,1,2,3,4,5,6,7,8,9,10,37),TO_TEXT(INDEX(j,,17))},ok),4,FALSE,11,FALSE,12,FALSE),ARRAY_CONSTRAIN(FILTER(v,((SEQUENCE(ROWS(v))<=IFERROR(VLOOKUP("top_n",Settings!A:B,2,FALSE),25))+(INDEX(v,,5)="Resume-Ready")+(INDEX(v,,6)="Referral"))>0),ROWS(v),10)))))
```
Every scored open job, highest Total score first, then CV fit, then the newer posting. It shows the first `top_n` (Settings, default 25), plus every `Resume-Ready` job and every open `Referral` job further down, so a finished resume or a referral never drops out of sight before the user applies (Sam, 2026-12-23). Its columns are exactly these ten, `All jobs` A to J (Sam, 2026-12-30): `Job Ref | Company | Title | Total score | Status | Apply type | Job link | Final Resume link | Final CL link | Connection`. Give the tab ten columns and no more. Format D as `0`.

A run that needs more about a top job (location, gaps, analysis link, contacts) finds its row in `All jobs` by the job link.

## Applied A1
```
=ARRAYFORMULA(IFERROR(VSTACK({"Job Ref","Company","Title","Total score","Status","Apply type","Job link","Final Resume link","Final CL link","Connection","Location","Strengths","Gaps","Missing keywords","Notes","Source search","Posted Date","Found Date","Analysis Link","Final Resume Fit Score","Final CL Fit Score","Stage","Applied Date","Next follow-up","Last Update Date","Email","Posting"},LET(j,'All jobs'!A2:AO,ok,REGEXMATCH(INDEX(j,,5)&"","^(Applied|Shortlisted|Rejected)$"),v,FILTER({CHOOSECOLS(j,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16),TO_TEXT(INDEX(j,,17)),TO_TEXT(INDEX(j,,18)),CHOOSECOLS(j,19,20,21),INDEX(j,,41),TO_TEXT(INDEX(j,,29)),TO_TEXT(INDEX(j,,30)),TO_TEXT(INDEX(j,,31)),INDEX(j,,32),INDEX(j,,33)},ok),SORT(v,4,FALSE,23,FALSE,1,FALSE)))))
```
Columns A to U are `All jobs` A to U, then V Stage (AO), W Applied Date (AC), X Next follow-up (AD), Y Last Update Date (AE), Z Email (AF), AA Posting (AG). Highest Total score first, then the newest Applied Date.

## Expired A1
```
=ARRAYFORMULA(IFERROR(VSTACK({"Job Ref","Company","Title","Total score","Status","Apply type","Job link","Final Resume link","Final CL link","Connection","Location","Strengths","Gaps","Missing keywords","Notes","Source search","Posted Date","Found Date","Analysis Link","Final Resume Fit Score","Final CL Fit Score","Expired on","Reason","Was"},LET(j,'All jobs'!A2:AO,ok,(INDEX(j,,5)="Expired")+(INDEX(j,,34)<>""),v,FILTER({CHOOSECOLS(j,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16),TO_TEXT(INDEX(j,,17)),TO_TEXT(INDEX(j,,18)),CHOOSECOLS(j,19,20,21),TO_TEXT(INDEX(j,,34)),INDEX(j,,35),INDEX(j,,36)},ok>0),SORT(v,4,FALSE,22,FALSE,2,TRUE)))))
```
Columns A to U are `All jobs` A to U, then V Expired on (AH), W Reason (AI), X Was (AJ). Highest Total score first, then the newest Expired on.

## Sorting All jobs
Every tab that lists jobs is sorted by Total score, highest first (Sam, 2026-12-30). The views sort themselves. `All jobs` holds the stored rows, so a run sorts it: the `score-jobs` skill, as its last write, because only scoring changes the order. New unscored rows belong below the scored ones, where the search adds them.

Sorting moves rows, so a run that still holds old row numbers would write to the wrong job. Sort only when no other run is writing (no `In progress` row in `Progress`, and no `Running` row in `Runs`, updated less than 45 minutes ago, other than this run's own) and all of this run's own writes and helpers are finished. Otherwise leave it for the next run.

- **With the Sheets connector:** read the tab's `basicFilter`, then send one `update_spreadsheet` call with three requests, so nothing can come in between:
  1. `clearBasicFilter` (sorting under a filter leaves the hidden rows behind);
  2. `sortRange` over row 2 to the last filled row, columns A to AO, with `sortSpecs` D descending, then AL (Estimate) descending;
  3. `setBasicFilter` with the same columns and criteria as before, and no `sortSpecs`. Leave it out when there was no filter.
  Rows without a score end up last, best Estimate first.
- **Through the page:** skip it, and say so in the `Runs` row. The next run with the connector does it.

Then read back the first five rows and the row count: scores going down, no row lost, and D1 still fills the column.

## The unscored list
There is no tab for it (Sam, 2026-12-23): unscored jobs are the `All jobs` rows with Status `Pre-score`. The `score-jobs` skill reads **every** one with a blank Gaps (M), from any day, in the reading order of `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`.
- **With the Sheets connector:** read `All jobs` A to AO, the `search` rows of Settings, `Companies of Interest` and column A of `Postings` once, and filter and sort the result with a short script. Don't read it into the conversation.
- **Through the page:** run this in the tab that has the sheet open, with the sheet's id and the gid of `All jobs`:
  ```js
  const text = await (await fetch('/spreadsheets/d/<id>/export?format=csv&gid=<gid>')).text();
  const rows = []; let row = [], cell = '', quoted = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (quoted) { if (ch !== '"') cell += ch; else if (text[i + 1] === '"') { cell += '"'; i++; } else quoted = false; }
    else if (ch === '"') quoted = true;
    else if (ch === ',') { row.push(cell); cell = ''; }
    else if (ch === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
    else if (ch !== '\r') cell += ch;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const at = name => rows[0].indexOf(name), get = (r, name) => r[at(name)] || '';
  const searches = [/* the Value of each `search` row in Settings, in order */];
  const saved = new Set([/* Job IDs in column A of Postings */]), sponsors = new Set([/* companies of interest, group 1, as listed */]), canada = new Set([/* group 2 */]);
  const inCanada = /canada|, (on|qc|bc|ab|mb|sk|ns|nb|nl|pe)\b|ontario|quebec|british columbia|alberta/i;
  const recent = new Date(Date.now() - 3 * 864e5).toISOString().slice(0, 10);
  const rank = r => { const i = searches.indexOf(get(r, 'Source search')); return i < 0 ? 999 : i; };
  const group = r => (get(r, 'Found Date') >= recent ? 0 : 3) + (sponsors.has(get(r, 'Company')) ? 0 : canada.has(get(r, 'Company')) && inCanada.test(get(r, 'Location')) ? 1 : 2);
  window.unscored = rows.slice(1)
    .filter(r => get(r, 'Status') === 'Pre-score' && !get(r, 'Gaps'))
    .sort((a, b) => group(a) - group(b) || rank(a) - rank(b) || get(b, 'Estimate') - get(a, 'Estimate') || get(b, 'Posted Date').localeCompare(get(a, 'Posted Date')))
    .map(r => [saved.has(get(r, 'Job ID')) ? 'saved' : 'to find', ...['Job ID', 'Title', 'Company', 'Location'].map(n => get(r, n))].join('|'));
  window.unscored.length + ' unscored';
  ```
  Then read it about 10 lines at a time: `window.unscored.slice(0, 10).join('\n')`.

## Checks after installing
- Read each view back. A `#REF!` in A1 means another cell of the tab holds a value: remove the tab's filter first (clearing skips the rows a filter hides), clear every cell but A1, and put the filter back with the same criteria and no `sortSpecs`. Only the header row showing means no rows match yet, or, when rows should match, an error in the formula: take `IFERROR` off for a moment to see it.
- `#REF!` in `All jobs` D1 or AM1 means a cell below it holds a value: clear that cell, and the column fills again.
- `#ERROR!` in a Total score means an AA cell holds a broken formula: rewrite that cell as plain text.
- If a view tab has a filter, leave it; the view still works.
