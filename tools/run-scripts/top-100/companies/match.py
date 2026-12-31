import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
WORK=os.environ.get('JSA_WORK','/tmp/work') # downloads and results in between
import json,re,collections,glob,sys
D=WORK+'/dol/'
SUF=r"\b(inc|incorporated|llc|l l c|ltd|limited|corp|corporation|co|company|lp|l p|llp|plc|pbc|na|n a|usa|us|u s|america|americas|north america|of america|holdings?|group|the|technologies|technology|international|services|solutions|systems|opco|global|industries|enterprises)\b"
def norm(s): return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9 ]',' ',re.sub(r"\(.*?\)",' ',s.lower().replace('&',' and ').replace("'",'')))).strip()
LEG=r"\b(inc|incorporated|llc|l l c|ltd|limited|corp|corporation|co|company|lp|l p|llp|plc|pbc|the)\b"
def leg(s): return re.sub(r'\s+',' ',re.sub(LEG,' ',re.sub(r'\b(usa|us|u s|north america|of america|americas?|canada)$','',re.sub(r'\s+',' ',re.sub(LEG,' ',norm(s))).strip()))).strip()
def core(s): return re.sub(r'\s+',' ',re.sub(SUF,' ',norm(s))).strip()
def load(fs):
  E=collections.defaultdict(lambda:[0,0,set()])
  for f in fs:
    for k,(n,c,dba) in json.load(open(f)).items():
      e=E[k]; e[0]+=n;e[1]+=c
      if dba: e[2].add(dba)
  return E
class Ix:
  def __init__(s,E):
    s.E=E;s.L=collections.defaultdict(set);s.C=collections.defaultdict(set);s.F=collections.defaultdict(set)
    for k,(n,c,d) in E.items():
      for x in [k,*d]:
        for part in re.split(r'\bD/?B/?A\b|\bF/?K/?A\b',x):
          if leg(part): s.L[leg(part)].add(k); s.F[leg(part).split()[0]].add(k)
          if core(part): s.C[core(part)].add(k)
  def find(s,name):
    l,c=leg(name),core(name)
    if not l: return set()
    m=set(s.L.get(l,()))
    if ' ' not in l:
      cm=s.C.get(c or l,set()); big=max((s.E[k][0] for k in cm),default=0)
      names={leg(k) for k in cm}
      if m or len(names)==1 or big>=50 and big>=.8*sum(s.E[k][0] for k in cm): m|=cm
      return m
    m|=s.C.get(c,set()) if len(c)>=5 else set()
    # legal names that start with the company's full name, only when it has two words or is long
    if (' ' in l and len(l)>=9) or len(l)>=7:
      m|={k for k in s.F.get(l.split()[0],()) if leg(k).startswith(l+' ')}
    return m
  def count(s,name):
    m=s.find(name); return sum(s.E[k][0] for k in m),sum(s.E[k][1] for k in m),sorted(m,key=lambda k:-s.E[k][0])[:3]
