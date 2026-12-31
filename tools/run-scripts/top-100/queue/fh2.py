# fh2.py : second look on freehire.me for queued jobs still without text, by company (one search each), then title alone
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,json,re,time,difflib,collections
sys.argv=['x','0']; exec(open(CODE+'/top-100/queue/fh.py').read().split("SKIP=")[0])
sys.path.insert(0,CODE+'/top-100/queue')
import lib
T=lib.texts(); M=[d for d in Q if d['id'] not in T]; print('missing',len(M),flush=True)
def geth(q,n):
  u='https://freehire.me/api/v1/agent/jobs/search?'+up.urlencode(dict(q=q,limit=n,countries='us,ca'))
  for a in range(3):
    r=subprocess.run(['curl','-s','-m','60','-w','\n%{http_code}',u],capture_output=True,text=True).stdout
    b,_,c=r.rpartition('\n')
    if c=='200': return json.loads(b).get('data') or []
    time.sleep(65 if c=='429' else 3)
  return []
def pick(d,R):
  best=None
  for a in R:
    ca,cb=C(a.get('company') or ''),C(d['co'])
    if not ca or not cb: continue
    if not(ca==cb or (min(len(ca),len(cb))>3 and (ca.startswith(cb) or cb.startswith(ca))) or difflib.SequenceMatcher(None,ca,cb).ratio()>=.85): continue
    tr=difflib.SequenceMatcher(None,N(a['title']),N(d['title'])).ratio()
    if tr<.93: continue
    l=a.get('location') or ''; city=re.sub(r'\(.*?\)','',d['loc']).split(',')[0].lower().replace('greater ','').replace(' area','').replace(' metropolitan','').strip()
    lk=2 if city and city in l.lower() and city not in('united states','canada') else 1 if city in('united states','canada','') or not l or ('remote' in d['loc'].lower() and 'remote' in l.lower()) else 0
    v=dict(n=len(R),t=a['title'],c=a['company'],loc=a.get('location'),lk=lk,tr=round(tr,2),url='https://freehire.me/jobs/'+a['public_slug'],posted=a.get('posted_at'),visa=a.get('visa_sponsorship'),wm=a.get('work_mode'),d=txt(a['description'] or ''))
    if lk<1 and (tr<1 or lib.wrongplace(v,d['title'],d['loc'])): continue
    if lib.wrongplace(v,d['title'],d['loc']) or len(v['d'])<500: continue
    s=(lk,tr)
    if best is None or s>best[0]: best=(s,v)
  return best and best[1]
from concurrent.futures import ThreadPoolExecutor
G=collections.defaultdict(list); [G[d['co']].append(d) for d in M]; n=0;t1=time.time(); DONE='/tmp/fh2_done.json'
try: done=set(json.load(open(DONE)))
except Exception: done=set()
def work(co):
  o={};q=re.sub(r"\(.*?\)|,? (Inc|LLC|Ltd|Corporation|Corp)\.?$",'',co).strip(); R=geth(q,100)
  for d in G[co]:
    v=pick(d,R) or pick(d,geth(re.sub(r'\(.*?\)','',d['title'])[:90],50))
    if v: o[d['id']]=v
  return co,o
with ThreadPoolExecutor(6) as ex:
  for i,(co,o) in enumerate(ex.map(work,[c for c in G if c not in done])):
    D.update(o); n+=len(o); done.add(co)
    if i%60==59: json.dump(D,open(P,'w')); json.dump(list(done),open(DONE,'w')); print(i,len(G),'found',n,int(time.time()-t1),'s',flush=True)
json.dump(D,open(P,'w')); json.dump(list(done),open(DONE,'w')); print('found',n,'of',len(M))
