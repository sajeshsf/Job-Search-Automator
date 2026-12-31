import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
WORK=os.environ.get('JSA_WORK','/tmp/work') # downloads and results in between
import json,subprocess,collections,python_calamine as pc
d=json.load(open(WORK+'/lmia/p.json'))['result'];C=collections.defaultdict(lambda:[0,0,0,set()]);st=collections.Counter()
for r in d['resources']:
  n=str(r['name']);u=r['url']
  if n[:6]<'2024Q3' or not n[:4].isdigit() or 'en' not in r['language']: continue
  f=n[:6]+'.xlsx'; pass
  rows=pc.CalamineWorkbook.from_path(f).get_sheet_by_index(0).to_python()
  h=next(i for i,x in enumerate(rows) if sum(bool(str(c).strip()) for c in x)>=6); H=[str(c).strip() for c in rows[h]]
  e=next(i for i,c in enumerate(H) if 'Employer' in c); s=next(i for i,c in enumerate(H) if 'Stream' in c); o=next(i for i,c in enumerate(H) if 'Occupation' in c); a=next((i for i,c in enumerate(H) if 'LMIA' in c and 'pprov' in c),None)
  print(f,h,H)
  for x in rows[h+1:]:
    k=str(x[e]).strip().upper()
    if not k or not x[s]: continue
    m=int(float(x[a] or 1)) if a is not None and str(x[a]).replace('.','').isdigit() else 1
    st[str(x[s]).strip()[:40]]+=1; q=C[k]; q[0]+=m; q[1]+=m*('Talent' in str(x[s])); q[2]+=m*(str(x[o])[:2] in('21','20','22')); q[3].add(n[:6])
json.dump({k:[v[0],v[1],v[2],max(v[3])] for k,v in C.items()},open(WORK+'/dol/LMIA.json','w')); print(st,len(C),sum(v[1]>0 for v in C.values()))
