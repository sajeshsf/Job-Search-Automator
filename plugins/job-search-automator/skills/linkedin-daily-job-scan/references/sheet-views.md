# Sheet views (since v0.18.0)

`Top jobs`, `Applied` and `Expired` are formula views of `All jobs`, so each job is stored once. Install them once (setup, or `migration-v0.18.md`) and never write rows into them. Each tab keeps its header row (row 1, columns as `sheet-and-notification.md` lists them) and one formula in A2. Since v0.19.0 (Sam, 2026-12-23: same columns in the same order everywhere, for muscle memory) every view starts with `All jobs` A to Q in the same order, and its own extra columns come after Q. Protect each view tab with a warning-only protected range, description `View of All jobs: edit Status in All jobs`, so the user gets a warning before typing there.

Write each formula with the formula-update call (not as a value). Copy them exactly: `INDEX(j,,n)` is column n of `All jobs` (1 = A, 27 = AA, 35 = AI).

## All jobs C1: Total score
```
={"Total score";ARRAYFORMULA(LET(asof,IFERROR(DATEVALUE(TO_TEXT(AA2:AA)),IFERROR(DATEVALUE(TO_TEXT(AF2:AF)),TODAY())),set,LAMBDA(n,d,TO_TEXT(IFERROR(VLOOKUP(n,Settings!A:B,2,FALSE),d))),nth,LAMBDA(t,i,IFERROR(VALUE(INDEX(SPLIT(t,";"),1,i)),0)),list,LAMBDA(n,IF(TRIM(set(n,""))="","a^","\b("&SUBSTITUTE(REGEXREPLACE(TRIM(set(n,"")),"\s*;\s*","|"),".","\.")&")\b")),cv,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(AI2:AI),"^\d+")),0)*nth(set("cv_points",80),1)/100),fresh,IFERROR(LOOKUP(asof-DATEVALUE(TO_TEXT(K2:K)),{-9999,-1,2,4,8},{0,5,3,1,0}),0),visa,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(Y2:Y),"(?i)visa (\d+)")),0)*nth(set("sponsorship_points",10),1)/10),loc,TO_TEXT(I2:I),note,TO_TEXT(Y2:Y),title,TO_TEXT(D2:D),isremote,IF(REGEXMATCH(note,"(?i)not remote"),0,IF(REGEXMATCH(note,"(?i)\bremote\b"),1,REGEXMATCH(loc,"(?i)\bremote\b")*NOT(REGEXMATCH(loc,"(?i);\s*remote$"))*NOT(REGEXMATCH(loc,list("remote_not_in"))))),remote,isremote*nth(set("remote_points",0),1),near,IF(remote>0,0,IF(REGEXMATCH(loc,list("near_places")),nth(set("near_points",0),1),IF(REGEXMATCH(loc,list("near_places_2")),nth(set("near_points",0),2),0))),lead,IF(REGEXMATCH(title,"(?i)\b(product|program|project|account|case|delivery|success|marketing|sales|product line|community|office) (manager|mgr|director|lead|leader|owner)\b|\bsales\b"),0,IF(REGEXMATCH(title,"(?i)\b(head|director|vice president|s?vp|chief|cto|manager|mgr|group lead)\b"),nth(set("leadership_points",0),1),IF(REGEXMATCH(title,"(?i)\b(lead|leader|founding|supervisor)\b"),nth(set("leadership_points",0),2),0))),easy,IF(LEFT(G2:G,10)="Easy Apply",nth(set("easy_apply_points",5),1),0),none,(S2:S="")+(S2:S="Quick")+(AI2:AI="")>0,total,cv+fresh+visa+remote+near+lead+easy,IF(none,,IF(total>100,100,total))))}
```
The one score the user reads, from 0 to 100 (Sam, 2026-12-23). The parts and their settings are in `two-pass-scoring.md` under Total score (since v0.32.0 the user's priorities decide them). How the formula reads them:
- **CV match:** the CV fit in AI, scaled to `cv_points`.
- **Sponsorship:** the number after `visa` in Y is a level from 0 to 10, scaled to `sponsorship_points`. Runs write the level, never the scaled points.
- **Remote:** `remote_points` when Y says `remote`, or when Y has no such mark and the location says so. `not remote` in Y always wins. A location that only ends in `; Remote` after a city doesn't count by itself: job boards set that flag on hybrid jobs too. Nor does a remote job in a place named in `remote_not_in`.
- **Leadership:** from the title: the first number of `leadership_points` for head, director, VP, chief and manager titles, the second for lead, founding and supervisor titles. Product, program, project, account and sales roles don't count.
- **Near home:** when the job isn't remote: the first number of `near_points` for a place in `near_places`, the second for one in `near_places_2`. Places match whole words and capital letters, so `CO` and `Aurora, CO` both work.
- **Easy Apply** and **new posting** (5 if posted today or yesterday, 3 within 3 days, 1 within 7).

The posting's age is counted on the Applied Date (AA), or the date it expired (AF), so it doesn't drift for a job applied to; for every other job it is counted today. Unscored jobs (Score type `Quick`, or a blank AI) stay blank. (Read AA and AF with their own `TO_TEXT`: an `IF` between them drops the date format, and the age then counts from today.) The formula fills the whole column: **never write a value into column C**, not even in one cell, because the whole column then shows `#REF!`. Leaving C empty in a pasted row is fine.

**An older sheet:** if the formula in C1 doesn't contain `sponsorship_points`, write the C1 and AK1 formulas above again. Without the new settings every total stays as it was, so this needs no migration.

## All jobs AK1: Score breakdown
```
={"Score breakdown";ARRAYFORMULA(LET(asof,IFERROR(DATEVALUE(TO_TEXT(AA2:AA)),IFERROR(DATEVALUE(TO_TEXT(AF2:AF)),TODAY())),set,LAMBDA(n,d,TO_TEXT(IFERROR(VLOOKUP(n,Settings!A:B,2,FALSE),d))),nth,LAMBDA(t,i,IFERROR(VALUE(INDEX(SPLIT(t,";"),1,i)),0)),list,LAMBDA(n,IF(TRIM(set(n,""))="","a^","\b("&SUBSTITUTE(REGEXREPLACE(TRIM(set(n,"")),"\s*;\s*","|"),".","\.")&")\b")),cv,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(AI2:AI),"^\d+")),0)*nth(set("cv_points",80),1)/100),fresh,IFERROR(LOOKUP(asof-DATEVALUE(TO_TEXT(K2:K)),{-9999,-1,2,4,8},{0,5,3,1,0}),0),visa,ROUND(IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(Y2:Y),"(?i)visa (\d+)")),0)*nth(set("sponsorship_points",10),1)/10),loc,TO_TEXT(I2:I),note,TO_TEXT(Y2:Y),title,TO_TEXT(D2:D),isremote,IF(REGEXMATCH(note,"(?i)not remote"),0,IF(REGEXMATCH(note,"(?i)\bremote\b"),1,REGEXMATCH(loc,"(?i)\bremote\b")*NOT(REGEXMATCH(loc,"(?i);\s*remote$"))*NOT(REGEXMATCH(loc,list("remote_not_in"))))),remote,isremote*nth(set("remote_points",0),1),near,IF(remote>0,0,IF(REGEXMATCH(loc,list("near_places")),nth(set("near_points",0),1),IF(REGEXMATCH(loc,list("near_places_2")),nth(set("near_points",0),2),0))),lead,IF(REGEXMATCH(title,"(?i)\b(product|program|project|account|case|delivery|success|marketing|sales|product line|community|office) (manager|mgr|director|lead|leader|owner)\b|\bsales\b"),0,IF(REGEXMATCH(title,"(?i)\b(head|director|vice president|s?vp|chief|cto|manager|mgr|group lead)\b"),nth(set("leadership_points",0),1),IF(REGEXMATCH(title,"(?i)\b(lead|leader|founding|supervisor)\b"),nth(set("leadership_points",0),2),0))),easy,IF(LEFT(G2:G,10)="Easy Apply",nth(set("easy_apply_points",5),1),0),none,(S2:S="")+(S2:S="Quick")+(AI2:AI="")>0,IF(none,,cv&" CV match ("&AI2:AI&"%)"&IF(visa>0," + "&visa&" sponsorship","")&IF(remote>0," + "&remote&" remote","")&IF(lead>0," + "&lead&" leadership","")&IF(near>0," + "&near&" near home","")&IF(easy>0," + "&easy&" Easy Apply","")&IF(fresh>0," + "&fresh&" new posting",""))))}
```
The same parts as text, such as `44 CV match (74%) + 18 sponsorship + 10 remote + 7 leadership`. If you change how a part is counted, change it in both formulas. Never write into column AK either.

Format C, AI and AJ as plain numbers (`0`).

## Top jobs A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,(INDEX(j,,3)<>"")*REGEXMATCH(INDEX(j,,2)&"","^(New|Resume ready|Skipped:.*)$"),found,LEFT(TO_TEXT(INDEX(j,,16)),10),v,SORT(FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,5),INDEX(j,,6),INDEX(j,,7),INDEX(j,,8),INDEX(j,,9),INDEX(j,,10),TO_TEXT(INDEX(j,,11)),INDEX(j,,12),INDEX(j,,13),INDEX(j,,14),INDEX(j,,15),TO_TEXT(INDEX(j,,16)),INDEX(j,,17),INDEX(j,,20),INDEX(j,,24),INT(NOW())-INT(IFERROR(DATEVALUE(found),NOW())),INDEX(j,,35),TO_TEXT(INDEX(j,,11))},ok),3,FALSE,21,FALSE,22,FALSE),ARRAY_CONSTRAIN(FILTER(v,((SEQUENCE(ROWS(v))<=IFERROR(VLOOKUP("top_n",Settings!A:B,2,FALSE),25))+(INDEX(v,,2)="Resume ready"))>0),ROWS(v),20)))
```
Every scored open job, highest Total score first, then CV fit, then the newer posting. It shows the first `top_n` (Settings, default 25), plus every `Resume ready` job further down, so a finished resume never drops out of sight before the user applies (Sam, 2026-12-23). Columns A to Q are `All jobs` A to Q in the same order, then R Analysis Link (T), S CV fit after (X), T Days listed. Format C, S and T as `0`.

## Applied A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,REGEXMATCH(INDEX(j,,2)&"","^(Applied|Received|Assessment|Interview|Offer|Rejected)$"),v,FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,5),INDEX(j,,6),INDEX(j,,7),INDEX(j,,8),INDEX(j,,9),INDEX(j,,10),TO_TEXT(INDEX(j,,11)),INDEX(j,,12),INDEX(j,,13),INDEX(j,,14),INDEX(j,,15),TO_TEXT(INDEX(j,,16)),INDEX(j,,17),INDEX(j,,20),INDEX(j,,24),TO_TEXT(INDEX(j,,27)),TO_TEXT(INDEX(j,,28)),TO_TEXT(INDEX(j,,29)),INDEX(j,,30),INDEX(j,,31)},ok),SORT(v,20,FALSE,1,FALSE)))
```
Columns A to Q are `All jobs` A to Q, then R Analysis Link (T), S CV fit after (X), T Applied Date (AA), U Next follow-up (AB), V Last update (AC), W Email (AD), X Posting (AE). Newest Applied Date first.

## Expired A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,(INDEX(j,,2)="Expired")+(INDEX(j,,2)="Not interested")+(INDEX(j,,32)<>""),v,FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,5),INDEX(j,,6),INDEX(j,,7),INDEX(j,,8),INDEX(j,,9),INDEX(j,,10),TO_TEXT(INDEX(j,,11)),INDEX(j,,12),INDEX(j,,13),INDEX(j,,14),INDEX(j,,15),TO_TEXT(INDEX(j,,16)),INDEX(j,,17),TO_TEXT(INDEX(j,,32)),INDEX(j,,33),INDEX(j,,34)},ok>0),SORT(v,18,FALSE,8,TRUE)))
```
Columns A to Q are `All jobs` A to Q, then R Expired on (AF), S Reason (AG), T Was (AH). Newest Expired on first, then by company.

## The unscored list
There is no tab for it (Sam, 2026-12-23): unscored jobs are the `All jobs` rows with Status `Unscored`. The `score-jobs` skill reads **every** one with a blank Gaps (M), from any day, in the reading order of `${CLAUDE_PLUGIN_ROOT}/references/job-postings.md`.
- **With the Sheets connector:** read `All jobs` A to AJ, the `search` rows of Settings, `Companies of Interest` and column A of `Postings` once, and filter and sort the result with a short script. Don't read it into the conversation.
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
  const group = r => (get(r, 'Found') >= recent ? 0 : 3) + (sponsors.has(get(r, 'Company')) ? 0 : canada.has(get(r, 'Company')) && inCanada.test(get(r, 'Location')) ? 1 : 2);
  window.unscored = rows.slice(1)
    .filter(r => get(r, 'Status') === 'Unscored' && !get(r, 'Gaps'))
    .sort((a, b) => group(a) - group(b) || rank(a) - rank(b) || get(b, 'Estimate') - get(a, 'Estimate') || get(b, 'Posted').localeCompare(get(a, 'Posted')))
    .map(r => [saved.has(get(r, 'Job ID')) ? 'saved' : 'to find', ...['Job ID', 'Title', 'Company', 'Location'].map(n => get(r, n))].join('|'));
  window.unscored.length + ' unscored';
  ```
  Then read it about 10 lines at a time: `window.unscored.slice(0, 10).join('\n')`.

## Checks after installing
- Read each view back. A `#REF!` in A2 means rows below it hold values: clear the tab's rows 2 and down, then write the formula again. `#N/A` means no rows match yet (fine for a new sheet).
- `#REF!` in `All jobs` C1 or AK1 means a cell below it holds a value: clear that cell, and the column fills again.
- `#ERROR!` in a Total score means a Y cell holds a broken formula: rewrite that Y as plain text.
- If a view tab has a filter, leave it; the view still works.
