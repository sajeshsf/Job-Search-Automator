import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
WORK=os.environ.get('JSA_WORK','/tmp/work') # downloads and results in between
import sys;sys.path.insert(0,CODE+'/top-100/companies')
from match import *
P=Ix(load(glob.glob(D+'PERM*.json')));L=Ix(load(glob.glob(D+'LCA*.json')))
_E={k:[v[0],v[1],set()] for k,v in json.load(open(D+'LMIA.json')).items()};_Q={k:v[3] for k,v in json.load(open(D+'LMIA.json')).items()}
X=Ix(_E)
q=json.load(open(HOME+'/top-100/queue/queue.json'))
cj=collections.Counter(d['co'] for d in q)
R=[]
PROF=json.load(open(HOME+'/profile.json')); AL=PROF.get('company_legal_names',{}) # name on job sites -> names in the government files
ONLY=set(PROF.get('company_exact_only',[])) # short names that match too much: use only their legal names
def cnt(ix,c):
  ns=[c]+AL.get(c,[]) if c not in ONLY else AL.get(c,[])
  m=set()
  for n in ns: m|=ix.find(n)
  return sum(ix.E[k][0] for k in m),sum(ix.E[k][1] for k in m),sorted(m,key=lambda k:-ix.E[k][0])[:3]
AG=re.compile(r"staffing|recruit|talent|consultants?\b|search group|ladders|jobgether|robert half|kforce|actalent|randstad|insight global|aerotek|teksystems|harvey nash|lumicity|cybercoders|motion recruitment|apex systems|collabera|experis|manpower|adecco|hays|michael page|jobot|dice|lensa|beaconfire|addison|crg|nr consulting|imcs|maxonic|intellectt|applab|itechstack|open systems inc",re.I)
for c,n in cj.items():
  p=cnt(P,c);l=cnt(L,c);R.append(dict(co=c,jobs=n,perm=p[0],permn=p[2],lca=l[0],chg=l[1],lcan=l[2],agency=bool(AG.search(c))))
json.dump(R,open(WORK+'/data/comp.json','w'))
