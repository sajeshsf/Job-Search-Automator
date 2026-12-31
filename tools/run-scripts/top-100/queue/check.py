import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,re,time; sys.path.insert(0,CODE+'/top-100/queue')
from lib import *
import importlib.util as iu
sp=iu.spec_from_file_location('nx',CODE+'/top-100/queue/next.py');nx=iu.module_from_spec(sp);sp.loader.exec_module(nx)
S=nx.sheet();ids=J('last.json',[]);TX=texts();bad=[];ok=hi=0;YM=PROF.get('years_met') # asked years that still count as met
for i in ids:
  n,r=S.get(i,(0,None))
  if not r: bad.append((i,'not in sheet'));continue
  if r[1]=='Unscored' or r[18]!='Deep' or not isinstance(r[34],(int,float)) or not isinstance(r[2],(int,float)): bad.append((n,r[3],r[7],r[1],r[34],r[2]));continue
  if (r[1]=='Dealbreaker')!=str(r[12] or '').startswith('Dealbreaker'): bad.append((n,r[3],'status and gaps differ'))
  if r[1]=='Dealbreaker' and r[34]>40: bad.append((n,r[3],'dealbreaker above 40'))
  e=nx.points({'co':r[7],'loc':str(r[8])},'')
  if r[1]=='New' and e and 'visa' not in str(r[24] or ''): bad.append((n,r[3],'sponsorship points missing',e))
  m=re.search(r'visa \d+ \([^)]*\)',str(r[24] or ''))
  if r[1]=='New' and m and e and 'posting' not in m[0] and m[0]!=e: bad.append((n,r[3],'sponsorship points differ',m[0],e))
  if r[1]=='New' and i in TX and nx.remote(TX[i][0],str(r[8])) and 'remote' not in str(r[24]): print('NO REMOTE MARK (fine only if the text is not about this role)',n,r[3][:50],'|',nx.remote(TX[i][0],str(r[8]))[:150])
  if r[1]=='New' and i in TX:
    k=re.search(r'[^.\n]{0,80}(?:security|secret|reliability|public trust|government|applicable|active) clearance[^.\n]{0,80}|TS/SCI',TX[i][0],re.I)
    if k: print('CLEARANCE? must be Dealbreaker unless only preferred',n,r[3][:45],'|',k[0].strip())
  if r[1]=='New' and YM and re.search(r'(?i)(?:under|less than|short of) %s\+? years(?! of)|%s\+? years required, has \d'%(YM,YM),str(r[12] or '')): print('YEARS up to',YM,'are met',n,r[12][:120])
  if r[34]>=65: print('HIGH',n,r[34],r[1],r[3][:60],'|',r[7],'|',r[8],'|',r[11],'|',r[12],'|',r[24])
  ok+=1; hi+=(r[34]>=68 and r[1]=='New')
left=[d for d in J('queue.json',[]) if S.get(d['id'],(0,[0,0]))[1][1]=='Unscored'];T=texts()
line=f"{time.strftime('%m-%d %H:%M',time.gmtime())}Z saved {ok}/{len(ids)}, {hi} at 68+, left {len(left)}, of these with text {sum(d['id'] in T for d in left)}, problems {len(bad)}"
print(line);[print(b) for b in bad]
open(P+'log.txt','a').write(line+'\n')
