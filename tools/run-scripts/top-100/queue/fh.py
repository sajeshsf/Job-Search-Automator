import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import json,re,time,subprocess,difflib,os,sys,html,urllib.parse as up
P=HOME+'/top-100/queue/fh.json'
Q=json.load(open(HOME+'/top-100/queue/queue.json')); D=json.load(open(P)) if os.path.exists(P) else {}
AB={'sr':'senior','mgr':'manager','eng':'engineer','engr':'engineer','swe':'software engineer','ii':'2','iii':'3','iv':'4'}
def N(s): return ' '.join(AB.get(w,w) for w in re.sub(r'[^a-z0-9+#]+',' ',re.sub(r'\(.*?\)',' ',s.lower())).split())
def C(s): return re.sub(r'[^a-z0-9]','',re.sub(r"\b(inc|llc|ltd|corp|corporation|company|co|technologies|technology|group|the)\b",'',re.sub(r'\(.*?\)','',s.lower())))
def txt(h):
  h=re.sub(r'<li[^>]*>','\n- ',html.unescape(h)); h=re.sub(r'<(br|/p|/div|/h\d|p|h\d)[^>]*>','\n',h); return re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t\xa0]+',' ',html.unescape(re.sub('<[^>]+>','',h)))).strip()
def get(q):
  u='https://freehire.me/api/v1/agent/jobs/search?'+up.urlencode(dict(q=q,limit=10))
  for a in range(3):
    r=subprocess.run(['curl','-s','-m','40','-w','\n%{http_code}',u],capture_output=True,text=True).stdout
    b,_,c=r.rpartition('\n')
    if c=='200': return json.loads(b).get('data') or []
    if c=='429': time.sleep(65); continue
    time.sleep(3)
  return None
SKIP={k for f in ('li.json','added.json') if os.path.exists(HOME+'/top-100/queue/'+f) for k in json.load(open(HOME+'/top-100/queue/'+f))}
fail=0
for d in Q[:int(sys.argv[1])]:
  if d['id'] in D or d['id'] in SKIP: continue
  t0=time.time(); co=re.sub(r"\(.*?\)|,? (Inc|LLC|Ltd|Corporation|Corp)\.?$",'',d['co']).strip()
  R=get(re.sub(r'\(.*?\)','',d['title'])[:90]+' '+co)
  if R is None:
    fail+=1
    if fail>8: print('stopping, repeated errors'); break
    continue
  best=None
  for a in R:
    ca,cb=C(a.get('company') or ''),C(d['co'])
    if not ca or not cb: continue
    cr=1 if (len(min(ca,cb,key=len))>3 and (ca.startswith(cb) or cb.startswith(ca))) or ca==cb else difflib.SequenceMatcher(None,ca,cb).ratio()
    tr=difflib.SequenceMatcher(None,N(a['title']),N(d['title'])).ratio()
    if cr<.85 or tr<.8: continue
    l=(a.get('location') or '').lower(); parts=[x.strip().lower() for x in re.sub(r'\(.*?\)','',d['loc']).split(',')]; city=parts[0].replace('greater ','').replace(' area','').replace(' metropolitan','')
    lk=2 if city and city in l and city not in('united states','canada') else 1 if city in('united states','canada','') or ('remote' in d['loc'].lower() and ('remote' in l or a.get('work_mode')=='remote')) or not l else 0
    s=(round(tr,2)>=.93,lk,tr)
    if best is None or s>best[0]: best=(s,a,lk,tr)
  D[d['id']]=dict(n=len(R)) if not best else dict(n=len(R),t=best[1]['title'],c=best[1]['company'],loc=best[1].get('location'),lk=best[2],tr=round(best[3],2),url='https://freehire.me/jobs/'+best[1]['public_slug'],posted=best[1].get('posted_at'),visa=best[1].get('visa_sponsorship'),wm=best[1].get('work_mode'),d=txt(best[1]['description'] or ''))
  if len(D)%200==0: json.dump(D,open(P,'w'))
  time.sleep(max(0,.45-(time.time()-t0)))
json.dump(D,open(P,'w')); print('done',len(D),sum('d' in v for v in D.values()))
