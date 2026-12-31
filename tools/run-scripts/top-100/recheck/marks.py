import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys;sys.path[:0]=[CODE+'/top-100/queue',CODE+'/top-100/recheck']
import next as nx,rnext as rr,lib,json,re
S=nx.sheet();T=rr.texts();L=json.load(open(HOME+'/top-100/recheck/last.json'))
for i in L:
  n,r=S[i];m=str(r[24] or '');t=T[i][0]
  if r[1]=='Dealbreaker':continue
  if '10 (posting)' in m:
    h=[t[max(0,x.start()-60):x.end()+90].replace('\n',' ') for x in re.finditer(r'sponsor(?!ed by)|visa|H-?1B|immigration',t,re.I)][:2]
    print('VISA',n,i,r[34],r[7],'|',r[3][:40],'|',m,'|',h)
  if 'remote' in m:
    h=[t[max(0,x.start()-60):x.end()+70].replace('\n',' ') for x in re.finditer(r'remote|work from (home|any)|distributed team',t,re.I)][:3]
    print('REM',n,i,r[34],r[7],'|',r[3][:40],'|',r[8] if len(r)>8 else '','|',m,'|',h)
