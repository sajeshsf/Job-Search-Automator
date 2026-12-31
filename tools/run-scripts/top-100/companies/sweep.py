# New openings on freehire.me (US and Canada) for the user's roles; saves everything raw
import json,subprocess,time,urllib.parse as up,sys
QS="firmware engineer;embedded software engineer;embedded systems engineer;embedded linux engineer;firmware engineering manager;embedded software manager;director embedded software;head of firmware;principal firmware engineer;lead embedded engineer;IoT engineer;IoT architect;IoT solutions architect;device software engineer;connected devices engineering manager;robotics software engineer;robotics engineering manager;director of robotics;robotics technical program manager;firmware technical program manager;hardware technical program manager;embedded project manager;forward deployed engineer robotics;forward deployed engineer hardware;founding embedded engineer;founding firmware engineer;founding robotics engineer;robotics solutions engineer;automation engineering manager;motion control engineer;medical device software manager;medical device embedded engineer;hardware engineering manager;director of hardware engineering;R&D engineering manager embedded;systems software manager devices;autonomous vehicle software manager;embedded controls engineer;RTOS engineer;BSP engineer".split(';')
R={};n=0
def get(p):
  for a in range(4):
    r=subprocess.run(['curl','-s','-m','60','-w','\n%{http_code}','https://freehire.me/api/v1/agent/jobs/search?'+up.urlencode(p)],capture_output=True,text=True).stdout
    b,_,c=r.rpartition('\n')
    if c=='200': return json.loads(b)
    time.sleep(65 if c=='429' else 4)
for q in QS:
  for o in range(0,300,100):
    j=get(dict(q=q,countries='us,ca',posted_within_days=45,limit=100,offset=o)); 
    if not j: print('fail',q,o); break
    d=j.get('data') or []; new=sum(x['public_slug'] not in R for x in d)
    for x in d: x['_q']=q; R.setdefault(x['public_slug'],x)
    time.sleep(.7)
    if len(d)<100 or new<15: break
  print(q,o,len(R),(j or {}).get('meta',{}).get('total'),flush=True)
json.dump(R,open('/tmp/work/data/sweep.json','w'))
