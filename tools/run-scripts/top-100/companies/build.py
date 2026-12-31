import sys;sys.argv=['x']
exec(open('/tmp/work/run/newjobs.py').read().split("W=json.load")[0])
import csv,datetime
C2='/mnt/project-files/top-100/companies/'
G={}
def grp(c):
  if c not in G:
    p,l,x=cnt(P,c),cnt(L,c),cnt(X,c); G[c]=(l[0],p[0],x[0],x[1],l[2],p[2],max((_Q[k] for k in x[2]),default=''))
  return G[c]
N=json.load(open('/tmp/work/data/new.json'))
BADT=re.compile(r"vehicle operations|shift|visual design|\btest\b|validation|verification|\bqa\b|quality|industrial design|supply|sourcing|electrical design|mechanic|packaging|field service|maintenance|teacher|instructor|curriculum|2027|university|graduate",re.I)
def firm(c):
  l,p,m,g,ln,*_=grp(c)
  exact=any(leg(k)==leg(c) or leg(re.split(r'\bD/?B/?A\b',k)[-1])==leg(c) for k in ln)
  return exact or l>=10 or c in AL
ids={k for k in S}
out=[];drop=collections.Counter()
for n in N:
  if BADT.search(n['t']): drop['title']+=1;continue
  if n['grp']=='US' and not firm(n['c']): drop['weak company match']+=1;continue
  e=str(n['ext'] or '')
  if n['src']=='linkedin' and re.search(r'(\d{9,})',e): n['id']=re.search(r'(\d{9,})',e)[1]; n['link']='https://www.linkedin.com/jobs/view/'+n['id']+'/'
  elif n['src'] in('greenhouse','lever','ashby') and ':' in e: n['id']=n['src']+'/'+e.replace(':','/',1); n['link']=n['url']
  else: n['id']='freehire/'+n['slug']; n['link']=n['url']
  if n['id'] in ids: drop['id in sheet']+=1;continue
  ids.add(n['id']); out.append(n)
print(drop,len(out),len({n['c'] for n in out}),collections.Counter(n['grp'] for n in out))
json.dump(out,open('/tmp/work/data/add.json','w'))
base=datetime.date(1899,12,30); now=(datetime.datetime(2026,12,23,16,15)-datetime.datetime(1899,12,30)).total_seconds()/86400
ser=lambda s:(datetime.date.fromisoformat(s)-base).days if s else None
rows=[[ 'Unscored',None,n['t'],n['link'],None,None,n['c'],n['loc'][:60],None,ser(n['posted']),None,None,None,'Companies of Interest'+(' (Canada)' if n['grp']=='CA' else ''),round(now,4),'visa 10 (posting) likely' if 0 else None,n['id']] for n in sorted(out,key=lambda n:(n['grp']!='US',-n['score']))]
last=max(n for n,r in S.values()); print('last row',last)
json.dump(dict(first=last+1,rows=rows),open('/tmp/work/data/rows_add.json','w'))
# companies
cos=collections.Counter(d['co'] for d in q); 
for n in out: cos[n['c']]+=0
bd=json.load(open('/tmp/work/data/boards.json')) if 1 else {}
B={c:r[0][2] for c,r in bd.items() if r}
for h in json.load(open('/tmp/work/data/hits3.json')):
  c=next((d['co'] for d in q if d['id']==h['id']),None)
  if c: B[c]=h['p']['src']
for n in out:
  if n['src'] in('greenhouse','lever','ashby'): B[n['c']]='/'.join(n['id'].split('/')[:2])
CAC=re.compile(r"canada|ontario|quebec|québec|british columbia|alberta|manitoba|nova scotia|new brunswick|saskatchewan|toronto|montr|vancouver|ottawa|calgary",re.I)
caj={d['co'] for d in q if CAC.search(d['loc'])}|{n['c'] for n in out if n['ca']}
R=[]
for c in cos:
  if AG.search(c): continue
  l,p,m,g,ln,pn,lq=grp(c); us=l>0 and p>0 and firm(c)
  if us or (c in caj and (m or g)): R.append([c,'no' if DEF.search(c) and not l>=50 else 'yes',l if us else (l if firm(c) else 0),p if us else (p if firm(c) else 0),'FY2026',m if c in caj else '',g if c in caj else '',lq if c in caj else '',B.get(c,''),'2026-12-23',''])
R.sort(key=lambda r:(not(r[2] and r[3]),-(r[2] or 0)))
H=['Company','Search','H-1B filings','PERM filings','US year','Canada LMIAs','Global Talent Stream','Canada latest quarter','Job board','Last searched','Notes']
os.makedirs('/home/user/r',exist_ok=True) if 'os' in globals() else None
_f=open('/home/user/r/companies.csv','w',newline=''); w=csv.writer(_f); w.writerow(H); w.writerows(R); _f.close()
json.dump({r[0]:('US' if r[2] and r[3] else 'CA') for r in R},open('/mnt/project-files/top-100/queue/interest.json','w'))
import shutil; shutil.copy('/home/user/r/companies.csv',C2+'companies-of-interest.csv')
for f in('match.py','comp.py','lmia.py','dol.py','sweep.py','newjobs.py','build.py'): shutil.copy('/tmp/work/run/'+f,C2+f)
for f in glob.glob(D+'*.json'): shutil.copy(f,C2)
print(len(R),collections.Counter('US' if r[2] and r[3] else 'CA' for r in R),sum(r[1]=='no' for r in R),sum(bool(r[8]) for r in R))
it={r[0] for r in R}; print('backlog jobs at these',sum(d['co'] in it for d in q))
for r in R[:4]+R[-6:]: print(r)
