# Sheet views (since v0.18.0)

`Top jobs`, `Applied`, `Expired` and `To score` are formula views of `All jobs`, so each job is stored once. Install them once (setup, or `migration-v0.18.md`) and never write rows into them. Each tab keeps its header row (row 1, columns as `sheet-and-notification.md` lists them) and one formula in A2. Since v0.19.0 (Sam, 2026-12-23: same columns in the same order everywhere, for muscle memory) every view except `To score` starts with `All jobs` A to Q in the same order, and its own extra columns come after Q. Protect each view tab with a warning-only protected range, description `View of All jobs: edit Status in All jobs`, so the user gets a warning before typing there.

Write each formula with the formula-update call (not as a value). Copy them exactly: `INDEX(j,,n)` is column n of `All jobs` (1 = A, 27 = AA, 35 = AI).

## All jobs AI1: Rank score
```
={"Rank score";ARRAYFORMULA(IF(S2:S<>"Deep",,IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(C2:C),"^\d+")),0)+IFERROR(LOOKUP(TODAY()-DATEVALUE(TO_TEXT(K2:K)),{-999,2,4,8},{5,3,1,0}),0)+IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(Y2:Y),"(?i)visa (\d+)")),0)+IF(LEFT(G2:G,10)="Easy Apply",IFERROR(VALUE(VLOOKUP("easy_apply_points",Settings!A:B,2,FALSE)),5),0)))}
```
Fit score + 5 (posted today or yesterday), 3 (within 3 days) or 1 (within 7 days), + the number after `visa` in Rank bonus (Y), such as 10 in `visa 10 (posting)`, + the `easy_apply_points` setting (5 if the row is missing) when Apply type (G) starts with `Easy Apply`. Deep rows only. Format column AI as a plain number (`0`).

## Top jobs A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,(INDEX(j,,19)="Deep")*REGEXMATCH(INDEX(j,,2)&"","^(New|Resume ready|Skipped:.*)$"),fit,IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(INDEX(j,,3)),"^\d+")),0),found,LEFT(TO_TEXT(INDEX(j,,16)),10),v,FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,5),INDEX(j,,6),INDEX(j,,7),INDEX(j,,8),INDEX(j,,9),INDEX(j,,10),TO_TEXT(INDEX(j,,11)),INDEX(j,,12),INDEX(j,,13),INDEX(j,,14),INDEX(j,,15),TO_TEXT(INDEX(j,,16)),INDEX(j,,17),INDEX(j,,20),INDEX(j,,24),INDEX(j,,35)&" ("&fit&" +"&(INDEX(j,,35)-fit)&")",INT(NOW())-INT(IFERROR(DATEVALUE(found),NOW())),INDEX(j,,35),fit,TO_TEXT(INDEX(j,,11))},ok),ARRAY_CONSTRAIN(SORT(v,22,FALSE,23,FALSE,24,FALSE),IFERROR(VLOOKUP("top_n",Settings!A:B,2,FALSE),25),21)))
```
Open Deep rows, best rank score first, then fit score, then the newer posting; the first `top_n` (Settings) shown. Columns A to Q are `All jobs` A to Q in the same order, then R Analysis Link (T), S Score after (X), T Rank score, U Days listed.

## Applied A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,REGEXMATCH(INDEX(j,,2)&"","^(Applied|Received|Assessment|Interview|Offer|Rejected)$"),v,FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,5),INDEX(j,,6),INDEX(j,,7),INDEX(j,,8),INDEX(j,,9),INDEX(j,,10),TO_TEXT(INDEX(j,,11)),INDEX(j,,12),INDEX(j,,13),INDEX(j,,14),INDEX(j,,15),TO_TEXT(INDEX(j,,16)),INDEX(j,,17),INDEX(j,,20),INDEX(j,,24),TO_TEXT(INDEX(j,,27)),TO_TEXT(INDEX(j,,28)),TO_TEXT(INDEX(j,,29)),INDEX(j,,30),INDEX(j,,31)},ok),SORT(v,20,FALSE,1,FALSE)))
```
Columns A to Q are `All jobs` A to Q, then R Analysis Link (T), S Score after (X), T Applied Date (AA), U Next follow-up (AB), V Last update (AC), W Email (AD), X Posting (AE). Newest Applied Date first.

## Expired A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,(INDEX(j,,2)="Expired")+(INDEX(j,,2)="Not interested")+(INDEX(j,,32)<>""),v,FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,5),INDEX(j,,6),INDEX(j,,7),INDEX(j,,8),INDEX(j,,9),INDEX(j,,10),TO_TEXT(INDEX(j,,11)),INDEX(j,,12),INDEX(j,,13),INDEX(j,,14),INDEX(j,,15),TO_TEXT(INDEX(j,,16)),INDEX(j,,17),TO_TEXT(INDEX(j,,32)),INDEX(j,,33),INDEX(j,,34)},ok>0),SORT(v,18,FALSE,8,TRUE)))
```
Columns A to Q are `All jobs` A to Q, then R Expired on (AF), S Reason (AG), T Was (AH). Newest Expired on first, then by company.

## To score A2 (since v0.21.0)
Header row: `Quick score | Job ID | Title | Company | Location | Posted | Source search | Found`. Put the tab last: it is the `score-jobs` skill's work list, not one the user needs.
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:S,found,TO_TEXT(INDEX(j,,16)),ok,(INDEX(j,,19)="Quick")*(INDEX(j,,2)="New")*(INDEX(j,,13)="")*(IFERROR(DATEVALUE(LEFT(found,10)),0)>=TODAY()-7),v,FILTER({IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(INDEX(j,,3)),"^\d+")),0),TO_TEXT(INDEX(j,,18)),INDEX(j,,4),INDEX(j,,8),INDEX(j,,9),TO_TEXT(INDEX(j,,11)),INDEX(j,,15),found},ok),ARRAY_CONSTRAIN(SORT(v,1,FALSE,6,FALSE),200,8)))
```
Quick rows with Status `New` found in the last 7 days and not yet read (blank Gaps), best quick score first, then the newer posting; 200 at most. A job leaves the list when it is scored. `#N/A` means nothing is waiting.

## Checks after installing
- Read each view back. A `#REF!` in A2 means rows below it hold values: clear the tab's rows 2 and down, then write the formula again. `#N/A` means no rows match yet (fine for a new sheet).
- `#ERROR!` in a `Top jobs` Rank score means a Y cell holds a broken formula: rewrite that Y as plain text.
- If a view tab has a filter, leave it; the view still works.
