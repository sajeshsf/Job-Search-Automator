# Rebuild the queue from the newest exports of the master sheet and the Job Postings sheet, then look up missing texts on freehire.me
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,collections,subprocess,os; D=HOME+'/top-100/queue/'; X=CODE+'/top-100/queue/'; sys.path.insert(0,X)
import importlib.util as iu
_s=iu.spec_from_file_location('nx',X+'next.py');nx=iu.module_from_spec(_s);_s.loader.exec_module(nx)
SH=nx.sheet()
import json,re
R=lambda p:re.compile(p,re.I)
PR=nx.PROF; PT={k:R(v) for k,v in PR['patterns'].items()}; NEVER=R(r'(?!)')
DEF,NOS,CLR=(PT.get(k,NEVER) for k in('DEF','NOS','CLR')) # companies and titles that are read later
def cls(t):
  """quick score and group of a title: the first of `title_rules` in profile.json that fits. 0 = not a match."""
  for a,b,only in PR.get('title_fixes',[]):
    if not only or re.search(only,t,re.I): t=re.sub(a,b,t,flags=re.I)
  hit=lambda k:bool(PT[k].search(t))
  for x in PR['title_rules']:
    if any(map(hit,x['any'])) and all(map(hit,x.get('all',[]))) and not any(map(hit,x.get('none',[]))):
      for k,p in (('manager','MGR'),('program','TPM'),('lead','LEAD')):
        if k in x and hit(p): return x[k],x['group']
      return x['score'],x['group']
  return 0,''
A=[r for n,r in SH.values()]
U=[r for r in A if r[1]=='Unscored' and not str(r[12] or '').startswith('Duplicate of')]
Q=[];skip=[];seen={}
norm=lambda s:re.sub(r'\W+',' ',str(s or '').lower()).strip()
for r in A:
  if r[1]!='Unscored': seen[(norm(r[3]),norm(r[7]),norm(r[8]))]=str(r[17])
for r in U:
  j=re.sub(r'\.0$','',str(r[17])); s,g=cls(r[3] or ''); why=''
  c=re.sub(r'\.0$','',str(r[7] or '')); loc=str(r[8] or '')
  if not PT.get('PLACE_OK',NEVER).search(loc) and PT.get('PLACE_NO',NEVER).search(loc+' '+(r[3] or '')): s=0;why='outside the places wanted'
  k=(norm(r[3]),norm(c),norm(loc))
  if s and k in seen: why='same posting as '+seen[k]; s=0
  if s: seen[k]=j
  lo=(8 if (DEF.search(c) or CLR.search(r[3])) else 4 if NOS.search(c) else 0)
  d=dict(id=j,title=r[3],co=c,loc=loc,posted=str(r[10] or '')[:10],link=r[4],prio=s-lo if s else 0,group=g,note='defense or clearance likely' if lo==8 else 'no sponsorship on record' if lo==4 else '',state='todo')
  if s: Q.append(d)
  else: d['state']='skip'; d['why']=why or 'title is not a match'; skip.append(d)
Q.sort(key=lambda d:(-d['prio'],d['posted']and -int(d['posted'].replace('-','')) or 0))
json.dump(Q,open(D+'queue.json','w')); json.dump(skip,open(D+'skipped.json','w'))

subprocess.run([sys.executable,X+'postings_add.py']) # the sheet gets too large to export
li=json.load(open(D+'li.json'))
print('queue',len(Q),'skipped by title',len(skip),'saved LinkedIn texts',len(li),flush=True)
subprocess.run([sys.executable,X+'fh.py','9999'])
T=nx.texts(); import csv
left=sorted([d for d in Q if d['id'] not in T and d['id'].isdigit()],key=lambda d:(d['note'].startswith('defense'),nx.group(d,''),nx.tier(d,str(SH[d['id']][1][14]),''),-d['prio']))
with open(HOME+'/top-100/linkedin-next.csv','w',newline='') as o:
  w=csv.writer(o); w.writerow(['Job ID','Title','Company','Location','Job link'])
  # scored jobs whose posting was never saved are read first
  try: [w.writerow(x) for x in csv.reader(open(HOME+'/top-100/recheck/linkedin-first.csv')) if x and x[0] not in li]
  except FileNotFoundError: pass
  [w.writerow([d['id'],d['title'],d['co'],d['loc'],d['link']]) for d in left]
print('with text',len(Q)-len(left),'still without text',len(left))
