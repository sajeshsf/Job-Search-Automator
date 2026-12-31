import sys,collections,json,python_calamine as pc
f,out=sys.argv[1:3]
wb=pc.CalamineWorkbook.from_path(f); s=wb.get_sheet_by_index(0); it=s.iter_rows(); h=[str(c).upper() for c in next(it)]
print(f[-30:],[c for c in h if any(k in c for k in('NAME','STATUS','VISA','NAICS','CHANGE','NEW_','DBA'))][:40],flush=True)
g=lambda *n:next((h.index(x) for x in n if x in h),None)
st,nm,db=g('CASE_STATUS'),g('EMPLOYER_NAME','EMP_BUSINESS_NAME'),g('TRADE_NAME_DBA','EMP_TRADE_NAME'); v,ch,nw=g('VISA_CLASS'),g('CHANGE_EMPLOYER'),g('NEW_EMPLOYMENT')
C=collections.defaultdict(lambda:[0,0,'']);S=collections.Counter()
for r in it:
  if not r[nm]: continue
  S[r[st]]+=1
  if v is not None and 'H-1B' not in str(r[v]) : continue
  if 'CERTIF' not in str(r[st]).upper() or str(r[st]).upper()=='CERTIFIED - WITHDRAWN' and v is not None: continue
  k=str(r[nm]).strip().upper(); C[k][0]+=1
  if ch is not None: C[k][1]+=int(float(r[ch] or 0)>0)
  if db is not None and r[db] and not C[k][2]: C[k][2]=str(r[db]).strip().upper()
json.dump(C,open(out,'w')); print(len(C),sum(x[0] for x in C.values()),S)
