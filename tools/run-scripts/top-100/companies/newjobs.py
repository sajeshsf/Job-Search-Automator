import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
WORK=os.environ.get('JSA_WORK','/tmp/work') # downloads and results in between
import sys;sys.path.insert(0,CODE+'/top-100/companies');sys.path.insert(0,CODE+'/top-100/queue')
import re,json,collections,html
src=open(CODE+'/top-100/companies/comp.py').read(); exec(src[:src.index("for c,n in cj.items()")])
from lib import blocks
import importlib.util as iu
sp=iu.spec_from_file_location('nx',CODE+'/top-100/queue/next.py');nx=iu.module_from_spec(sp);sp.loader.exec_module(nx)
S=nx.sheet()
src=open(CODE+'/top-100/queue/refresh.py').read(); exec(src[src.index('R=lambda p'):src.index('Q=[];skip=[]')].replace('A=[r for n,r in SH.values()]','A=[]')) # cls() and the lists
NJ=PROF['new_jobs']; NEED,NEEDT=re.compile(NJ['text'],re.I),re.compile(NJ['title'],re.I)
nn=lambda s:re.sub(r'\W+',' ',re.sub(r'\bsr\b\.?','senior',(s or '').lower())).strip()
ck=lambda c:core(c or '') or leg(c or '')
have=collections.defaultdict(set)
for n,r in S.values(): have[(nn(r[3]),ck(r[7]))].add(nn((r[8] or '').split(',')[0]))
W=json.load(open(WORK+'/data/sweep.json'));st=collections.Counter();N=[];seen={}
CAC=re.compile(r"canada|ontario|quebec|québec|british columbia|alberta|toronto|montr|vancouver|ottawa|calgary|waterloo|, (on|qc|bc|ab)\b",re.I)
def txt(h):
  h=re.sub(r'<li[^>]*>','\n- ',html.unescape(h)); h=re.sub(r'<(br|/p|/div|/h\d|p|h\d)[^>]*>','\n',h); return re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t\xa0]+',' ',html.unescape(re.sub('<[^>]+>','',h)))).strip()
G={}
def grp(c):
  if c not in G:
    p,l,x=cnt(P,c),cnt(L,c),cnt(X,c); G[c]=(l[0],p[0],x[0],x[1],l[2],p[2],max((_Q[k] for k in x[2]),default=''))
  return G[c]
for s,x in W.items():
  t=x['title'];c=x.get('company') or '';loc=x.get('location') or ''
  sc,g=cls(t)
  if g not in NJ['groups'] and not(g in NJ['groups_if'] and NEED.search((x.get('description') or '')[:6000]) and NEEDT.search(t)): st['title']+=1;continue
  if AG.search(c) or x.get('via_recruiter'): st['agency']+=1;continue
  if DEF.search(c) or CLR.search(t): st['defense']+=1;continue
  cc=[k.upper() for k in (x.get('countries') or [])]; ca=bool(CAC.search(loc)) or cc==['CA']
  if cc and not set(cc)&{'US','CA'}: st['abroad']+=1;continue
  l,p,m,gt,*_=grp(c)
  us=l>0 and p>0
  if not(us and not ca or us and ca or ca and (m or gt)): st['not a sponsor on record']+=1;continue
  d=txt(x.get('description') or '')
  if len(d)<500: st['no text']+=1;continue
  b,y=blocks(d)
  if b: st['posting rules out sponsorship']+=1;continue
  k=(nn(t),ck(c)); city=nn(loc.split(',')[0])
  if k in have: st['already in sheet']+=1;continue
  if k in seen: st['same title and company']+=1;continue
  seen[k]=1; N.append(dict(slug=s,t=t,c=c,loc=loc,posted=(x.get('posted_at') or '')[:10],src=x.get('source'),ext=x.get('external_id'),grp='US' if us else 'CA',score=sc,g=g,visa=bool(y or x.get('visa_sponsorship')),d=d,url='https://freehire.me/jobs/'+s,ca=ca))
json.dump(N,open(WORK+'/data/new.json','w'))
print(st,len(N),collections.Counter(n['g'] for n in N),collections.Counter(n['grp'] for n in N),len({n['c'] for n in N}),sum(n['visa'] for n in N),collections.Counter(n['src'] for n in N).most_common(12))
import random;random.seed(2)
for n in random.sample(N,min(40,len(N))): print(n['t'][:60],'|',n['c'],'|',n['loc'][:28],'|',n['posted'],n['src'],str(n['ext'])[:50],G[n['c']][:4],G[n['c']][4][:1])
