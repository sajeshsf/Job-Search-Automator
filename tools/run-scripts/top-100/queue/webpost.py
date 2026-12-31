# webpost.py OUT.xlsx : web postings of queued jobs that are not in the Job Postings sheet yet, in its columns
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,datetime; sys.path.insert(0,CODE+'/top-100/queue')
from lib import *
import openpyxl
T=texts();Q={d['id']:d for d in J('queue.json',[])};li=J('li.json')
def wa(t): b,y=blocks(t); return ' || '.join(b+y)
wb=openpyxl.Workbook();ws=wb.active;n=0;bad=re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f]')
for k,t in T.items():
  if k in li or k not in Q: continue
  d=Q[k];n+=1
  ws.append([bad.sub('',str(x)) or None for x in [k,str(datetime.date.today()),d['title'],d['co'],d['loc'],d['posted'],'','open','',wa(t[0]),'','',t[0].replace('\n',' ¶ ')[:45000],t[1]]])
  for c in ws[n]: c.data_type='s' if c.value else c.data_type
wb.save(sys.argv[1]);print('rows',n)
