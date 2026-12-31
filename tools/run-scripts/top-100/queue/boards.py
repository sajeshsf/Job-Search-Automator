# boards.py : postings of queued jobs without text from the companies' own Greenhouse, Lever and Ashby boards -> boards.json
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,json,re,time,subprocess,difflib,collections
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,CODE+'/top-100/queue')
src=open(CODE+'/top-100/queue/fh.py').read(); a=sys.argv; exec(src.split("def get(q)")[0]); import lib
T=lib.texts(); M=[d for d in Q if d['id'] not in T]; G=collections.defaultdict(list); [G[d['co']].append(d) for d in M]
def cj(u):
  r=subprocess.run(['curl','-s','-m','40','-w','\n%{http_code}',u],capture_output=True,text=True).stdout; b,_,c=r.rpartition('\n')
  try: return json.loads(b) if c=='200' else None
  except Exception: return None
def slugs(co):
  s=re.sub(r"\(.*?\)|,? (Inc|LLC|Ltd|Corporation|Corp)\.?\b",'',co).lower().replace('&','and'); w=re.findall(r'[a-z0-9]+',s)
  if not w: return []
  o=[''.join(w),'-'.join(w)]
  if len(w)>1 and w[-1] in('technologies','technology','robotics','systems','labs','group','ai','health','energy','inc','company','software','solutions','motors','aerospace','industries'): o+=[''.join(w[:-1])]
  return [x for x in dict.fromkeys(o) if len(x)>2]
def boards(co):
  R=[]
  for s in slugs(co):
    j=cj(f'https://boards-api.greenhouse.io/v1/boards/{s}/jobs?content=true')
    if j: R+=[(x['title'],(x.get('location') or {}).get('name') or '',x['absolute_url'],txt(x.get('content') or '')) for x in j.get('jobs',[])]
    j=cj(f'https://api.lever.co/v0/postings/{s}?mode=json')
    if isinstance(j,list): R+=[(x['text'],(x.get('categories') or {}).get('location') or '',x['hostedUrl'],txt((x.get('description') or '')+''.join('<p>'+l['text']+'</p>'+l['content'] for l in x.get('lists') or [])+(x.get('additional') or ''))) for x in j]
    j=cj(f'https://api.ashbyhq.com/posting-api/job-board/{s}')
    if j: R+=[(x['title'],x.get('location') or '',x['jobUrl'],txt(x.get('descriptionHtml') or '')) for x in j.get('jobs',[])]
    if R: break
  return co,R
P2=HOME+'/top-100/queue/boards.json'
try: B=json.load(open(P2))
except Exception: B={}
nb=n=0
with ThreadPoolExecutor(8) as ex:
  for co,R in ex.map(boards,G):
    nb+=bool(R)
    for d in G[co]:
      best=None
      for t,l,u,x in R:
        tr=difflib.SequenceMatcher(None,N(t),N(d['title'])).ratio()
        if tr<.93 or not lib.same(t,d['title']) or len(x)<500: continue
        city=re.sub(r'\(.*?\)','',d['loc']).split(',')[0].lower().replace('greater ','').replace(' metropolitan','').replace(' area','').strip()
        lk=2 if city and city in l.lower() and city not in('united states','canada') else 1 if city in('united states','canada','') or not l else 0
        if lib.wrongplace(dict(loc=l,lk=lk),d['title'],d['loc']) or (lk==0 and tr<1): continue
        if best is None or (lk,tr)>best[0]: best=((lk,tr),dict(t=t,loc=l,url=u,d=x,lk=lk,tr=round(tr,2)))
      if best: B[d['id']]=best[1]; n+=1
json.dump(B,open(P2,'w')); print('companies',len(G),'with a board',nb,'jobs found',n,'of',len(M))
