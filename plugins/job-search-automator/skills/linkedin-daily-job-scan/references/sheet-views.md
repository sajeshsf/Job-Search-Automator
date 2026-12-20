# Sheet views (since v0.18.0)

`Top jobs`, `Applied` and `Expired` are formula views of `All jobs`, so each job is stored once. Install them once (setup, or `migration-v0.18.md`) and never write rows into them. Each tab keeps its header row (row 1, columns as `sheet-and-notification.md` lists them) and one formula in A2. Protect each view tab with a warning-only protected range, description `View of All jobs: edit Status in All jobs`, so the user gets a warning before typing there.

Write each formula with the formula-update call (not as a value). Copy them exactly: `INDEX(j,,n)` is column n of `All jobs` (1 = A, 27 = AA, 35 = AI).

## All jobs AI1: Rank score
```
={"Rank score";ARRAYFORMULA(IF(S2:S<>"Deep",,IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(C2:C),"^\d+")),0)+IFERROR(LOOKUP(TODAY()-DATEVALUE(TO_TEXT(K2:K)),{-999,2,4,8},{5,3,1,0}),0)+IFERROR(IF(REGEXMATCH(TO_TEXT(Y2:Y),"(?i)visa"),5,0),0)))}
```
Fit score + 5 (posted today or yesterday), 3 (within 3 days) or 1 (within 7 days), + 5 when Rank bonus (Y) mentions `visa`. Deep rows only. Format column AI as a plain number (`0`).

## Top jobs A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,(INDEX(j,,19)="Deep")*REGEXMATCH(INDEX(j,,2)&"","^(New|Resume ready|Skipped:.*)$"),fit,IFERROR(VALUE(REGEXEXTRACT(TO_TEXT(INDEX(j,,3)),"^\d+")),0),found,LEFT(TO_TEXT(INDEX(j,,16)),10),v,FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,8),INDEX(j,,9),INDEX(j,,5),INDEX(j,,20),INDEX(j,,6),INDEX(j,,24),TO_TEXT(INDEX(j,,11)),IF(ok,"",""),INDEX(j,,35)&" ("&fit&" +"&(INDEX(j,,35)-fit)&")",found,INT(NOW())-INT(IFERROR(DATEVALUE(found),NOW())),INDEX(j,,35),fit,TO_TEXT(INDEX(j,,11))},ok),ARRAY_CONSTRAIN(SORT(v,16,FALSE,17,FALSE,18,FALSE),IFERROR(VLOOKUP("top_n",Settings!A:B,2,FALSE),25),15)))
```
Open Deep rows, best rank score first, then fit score, then the newer posting; the first `top_n` (Settings) shown, columns A to O.

## Applied A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,REGEXMATCH(INDEX(j,,2)&"","^(Applied|Received|Assessment|Interview|Offer|Rejected)$"),v,FILTER({INDEX(j,,1),INDEX(j,,2),INDEX(j,,3),INDEX(j,,4),INDEX(j,,8),INDEX(j,,9),INDEX(j,,5),INDEX(j,,20),INDEX(j,,6),INDEX(j,,24),TO_TEXT(INDEX(j,,11)),TO_TEXT(INDEX(j,,27)),TO_TEXT(INDEX(j,,28)),INDEX(j,,17),TO_TEXT(INDEX(j,,29)),INDEX(j,,30),INDEX(j,,31)},ok),SORT(v,12,FALSE,1,FALSE)))
```

## Expired A2
```
=ARRAYFORMULA(LET(j,'All jobs'!A2:AI,ok,(INDEX(j,,2)="Expired")+(INDEX(j,,2)="Not interested")+(INDEX(j,,32)<>""),v,FILTER({INDEX(j,,1),INDEX(j,,4),INDEX(j,,8),INDEX(j,,5),INDEX(j,,3),LEFT(TO_TEXT(INDEX(j,,16)),10),TO_TEXT(INDEX(j,,32)),INDEX(j,,33),INDEX(j,,34)},ok>0),SORT(v,7,FALSE,3,TRUE)))
```

## Checks after installing
- Read each view back. A `#REF!` in A2 means rows below it hold values: clear the tab's rows 2 and down, then write the formula again. `#N/A` means no rows match yet (fine for a new sheet).
- `#ERROR!` in a `Top jobs` Rank score means a Y cell holds a broken formula: rewrite that Y as plain text.
- If a view tab has a filter, leave it; the view still works.
