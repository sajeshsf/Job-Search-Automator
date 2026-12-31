#!/usr/bin/env python3
"""ticks.py <tracker.xlsx>: list what the user ticked, and done/total for state.json history."""
import sys,openpyxl
w=openpyxl.load_workbook(sys.argv[1],data_only=True)
for s in w:
    if s.title in('How am I doing','Activity log'): continue
    a=list(s.iter_rows(values_only=True)); k,t=(next(i for x in a if 'Key' in x for i in [x.index(n)]) for n in('Key','Task'))
    r=[x for x in a if x[k] and x[k]!='Key']
    print(s.title,f"{sum(x[0] is True for x in r)}/{len(r)}")
    for x in r:
        if x[0] is True: print('  TICKED',x[k],'|',x[t])
