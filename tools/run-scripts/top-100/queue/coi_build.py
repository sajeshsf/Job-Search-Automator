# coi_build.py : coi.json from the newest export of Companies of Interest
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys;sys.path.insert(0,CODE+'/top-100/queue')
from next import *
o={}
for r in openpyxl.load_workbook(newest('Companies'),read_only=True,data_only=True)['Companies'].iter_rows(values_only=True,min_row=2):
  r=tuple(r)+(None,)*12
  if not r[0] or r[1]=='no': continue
  k=nz(r[0]); i=lambda x:int(float(x or 0)); n=i(r[2])
  if n and k not in SPN: continue # staffing agency
  v=[n,i(r[5]),i(r[6]),int(r[11]=='yes')]; p=o.get(k)
  if not p or v>p: o[k]=v
json.dump(o,open(P+'coi.json','w')); print(len(o),sum(v[3] for v in o.values()))
