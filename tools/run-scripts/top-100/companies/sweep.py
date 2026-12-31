# New openings on freehire.me (US and Canada) for the user's roles; saves everything raw
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
WORK=os.environ.get('JSA_WORK','/tmp/work') # downloads and results in between
import json,subprocess,time,urllib.parse as up,sys
QS=json.load(open(HOME+'/profile.json'))['sweep_queries']
COUNTRIES='us,ca'
R={};n=0
def get(p):
  for a in range(4):
    r=subprocess.run(['curl','-s','-m','60','-w','\n%{http_code}','https://freehire.me/api/v1/agent/jobs/search?'+up.urlencode(p)],capture_output=True,text=True).stdout
    b,_,c=r.rpartition('\n')
    if c=='200': return json.loads(b)
    time.sleep(65 if c=='429' else 4)
for q in QS:
  for o in range(0,300,100):
    j=get(dict(q=q,countries=COUNTRIES,posted_within_days=45,limit=100,offset=o)); 
    if not j: print('fail',q,o); break
    d=j.get('data') or []; new=sum(x['public_slug'] not in R for x in d)
    for x in d: x['_q']=q; R.setdefault(x['public_slug'],x)
    time.sleep(.7)
    if len(d)<100 or new<15: break
  print(q,o,len(R),(j or {}).get('meta',{}).get('total'),flush=True)
json.dump(R,open(WORK+'/data/sweep.json','w'))
