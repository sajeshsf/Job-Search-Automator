# postings_add.py : adds rows of Job Postings read with the Sheets connector (get_values on Postings!A<from>:M<to>) to li.json.
# The sheet is too large to export since 2026-12-30. Prints the range to read next. State: postings-next.json {"next": first row not read yet}.
import json,re,glob,os,sys
D='/mnt/project-files/top-100/queue/'; li=json.load(open(D+'li.json')); n0=len(li); st=D+'postings-next.json'
nxt=json.load(open(st))['next'] if os.path.exists(st) else 5690; seen=set()
F=[f for f in glob.glob('/tmp/claude-tool-results/*/*.txt') if 'toolu_' in f or 'get_values' in f]
R=[]
for f in F:
  s=open(f,errors='replace').read()
  m=re.search(r'"range":\s*"\'?Postings\'?!A(\d+):[M-N](\d+)"',s[:200])
  if m and int(m[1])>=5000:
    try: R.append((int(m[1]),json.loads(s[s.index('{'):s.rindex('}')+1]).get('values',[])))
    except ValueError as e: print('unreadable',f,e)
for a,v in sorted(R,key=lambda x:x[0]):
  for x in v:
    x=x+['']*(13-len(x)); i=re.sub(r'\.0$','',str(x[0]))
    if i and len(x[12])>400: li[i]=x[12].replace(' ¶ ','\n').replace('¶','\n')+'\n'+str(x[9] or '')
  if a<=nxt: nxt=max(nxt,a+len(v)) # stays put when a gap was left
json.dump(li,open(D+'li.json','w')); json.dump({'next':nxt},open(st,'w'))
print('texts',n0,'->',len(li),'| read next: Postings!A%d:M%d'%(nxt,nxt+400))
