# usage: next.py N  -> next N unread jobs that have text, best first, condensed
import sys,glob; sys.path.insert(0,'/mnt/project-files/top-100/queue')
from lib import *
try: import openpyxl
except ImportError:
  import subprocess; subprocess.run([sys.executable,'-m','pip','install','-q','--break-system-packages','openpyxl']); import openpyxl
def newest(tab):
  for f in sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Google_Drive_a1224ba9-blob-*.xlsx'),key=os.path.getmtime,reverse=True):
    if tab in openpyxl.load_workbook(f,read_only=True).sheetnames: return f
# Since plugin v0.34 the sheet has new columns and status words (E1 is Status). The scripts keep their old positions and words:
# old() turns a new row into the old order. Works with both layouts. Writing uses the NEW letters, see GUIDE.md.
OLD='Job Ref|Status|Total score|Title|Job link|Final Resume link|Apply type|Company|Location|Contacts|Posted|Strengths|Gaps|Missing keywords|Source search|Found|Notes|Job ID|Score type|Analysis Link|JD|Resume Doc|Resume Review|Final Resume Fit Score|Rank bonus|Checked|Applied Date|Next follow-up|Last update|Email|Posting|Expired on|Reason|Was|CV fit|Estimate|Score breakdown'.split('|')
WAS={'Pre-score':'Unscored','Pending':'New','Resume-Ready':'Resume ready','Deal-breaker':'Dealbreaker'}
REN={'Metadata Link':'Analysis Link','Posted Date':'Posted','Found Date':'Found','Last Update Date':'Last update'}
def old(h,r):
  if h[1]=='Status': return r
  h=[REN.get(c,c) for c in h]; o=[r[h.index(c)] for c in OLD]; o[1]=WAS.get(o[1],o[1]); return o
def sheet():
  f=newest('All jobs'); it=openpyxl.load_workbook(f,data_only=True,read_only=True)['All jobs'].iter_rows(values_only=True); h=list(next(it)); o={}
  for n,r in enumerate(it,2):
    if not any(r): continue
    r=old(h,r)
    if r[17]: o[re.sub(r'\.0$','',str(r[17]))]=(n,r)
  return o
# the user's ranking (12-23): 1 H-1B sponsorship, 2 hear back, 3 top applicant, 4 senior/lead/principal/founding/forward deployed,
# 5 manager/director/head, 6 solutions architect, 7 program manager. Postings that rule out sponsorship go last.
INT=J('interest.json')
CAN=re.compile(r'canada|ontario|quebec|québec|british columbia|alberta|manitoba|nova scotia|new brunswick|saskatchewan|toronto|montr|vancouver|ottawa|calgary|markham|mississauga|kitchener|waterloo, on|brampton|oakville|burnaby|edmonton|winnipeg|kanata|laval\b|, (?-i:ON|QC|BC|AB|MB|NS|SK)\b(?!,? (?:US|United))',re.I)
_c=CAN
class CAN: # Vancouver in Washington state is not Canada
  search=staticmethod(lambda l:None if re.search(r'vancouver, (wa\b|washington)',l,re.I) else _c.search(l))
# companies that sponsor first (Companies of Interest): US group 0, Canada group for Canadian jobs 1, others 2; blocked postings last
def group(d,t):
  if blocks(t)[0]: return 3
  g=INT.get(d['co']); return 0 if g=='US' else 1 if g=='CA' and CAN.search(d['loc']) else 2
SPN=J('sponsors.json') # H-1B filings by company (Companies of Interest, no staffing agencies)
def nz(s):
  s=re.sub(r'\([^)]*\)','',re.sub(r'[®™,.]','',str(s).lower()))
  return re.sub(r'\s+',' ',re.sub(r'\b(inc|llc|corp|corporation|ltd|co|company|plc|lp)\b','',s)).strip()
COI=J('coi.json') # company -> [filings, LMIAs, Global Talent Stream, both countries] (built by coi_build.py from Companies of Interest)
def points(d,y):
  c=nz(d['co']); x=COI.get(c) or [SPN.get(c,0),0,0,0]; n,l,g,b=x; f=re.search(r'fresh \d',str(y or ''))
  if d['co']=='Brain Co.': return ''
  bt=', both countries' if b else ''
  if CAN.search(d['loc']):
    if g: v=(6,f'{g} Global Talent Stream approvals')
    elif l: v=(3,f'{l} LMIA approvals')
    elif n>=10: v=(3,f'large sponsor in the US, {n} filings')
    else: return ''
  elif n: v=(6 if n>=10 else 3,f'{n} filings FY2026')
  else: return ''
  return (f[0]+', ' if f else '')+f"visa {v[0]+(2 if b else 0)} ({v[1]}{bt})"
RMT=re.compile(r'remote|work from home|hybrid|telecommut|on.?site|in.office',re.I)
def remote(t,loc):
  """lines that decide the remote mark; '' when nothing mentions remote"""
  if not re.search(r'\bremote\b(?! (?:sens|contr|monitor|diagnos|access|device|update|manag|desktop|firmware|debug|operat|site))|work from home|telecommut',t+' '+loc,re.I): return ''
  L=[re.sub(r'\s+',' ',x).strip() for x in re.split(r'(?<=[.;])\s|\n',t) if RMT.search(x)]
  return ' || '.join(dict.fromkeys(x[:170] for x in L))[:520] or 'location field only: '+loc
def tier(d,src,t):
  T=d['title'].lower(); b,y=blocks(t)
  if b: return 9
  if y or 'H-1B' in src: return 1
  if 'hear back' in src: return 2
  if 'top applicant' in src: return 3
  if re.search(r'program manager|project manager|\btpm\b|delivery manager',T): return 7
  if re.search(r'solutions? architect|solutions? engineer',T): return 6
  if re.search(r'manager|director|head|\bvp\b|vice president|chief|\bcto\b|leader',T): return 5
  return 4
if __name__=='__main__':
  S=sheet();T=texts();Q=[d for d in J('queue.json',[]) if S.get(d['id'],(0,[0,0]))[1][1]=='Unscored']
  R=[d for d in Q if d['id'] in T]; import datetime
  cut=str(datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)-datetime.timedelta(days=3,hours=8))[:16]; cut=max(cut,'2026-12-23 12:00') # new = found in the last 3 days, after the backlog was built
  new=lambda d:str(S[d['id']][1][15])[:16]>cut
  R.sort(key=lambda d:(not new(d),group(d,T[d['id']][0]),tier(d,str(S[d['id']][1][14]),T[d['id']][0]),-float(S[d['id']][1][35] or 0) if new(d) else 0,-d['prio']))
  print('left',len(Q),'with text',len(R),'new',sum(new(d) for d in R))
  import json as _j
  pre=[x for x in J('scored_unwritten.json',[]) if S.get(x['id'],(0,[0,0]))[1][1]=='Unscored'][:8]
  if pre: print('ALREADY SCORED, only write these rows (row, E, L, M, N, AA, AK):')
  for x in pre: s=x['s']; print(' ',S[x['id']][0],_j.dumps([{'New':'Pending','Dealbreaker':'Deal-breaker'}.get(s['B'],s['B']),s['L'],s['M'],s['N'],'visa 10 (posting)' if 'visa 10' in s['Y'] else None,s['fit']],ensure_ascii=False))
  json.dump([x['id'] for x in pre]+[d['id'] for d in R[:int(sys.argv[1])]],open(P+'last.json','w'))
  sig=lambda co,ti,t:(nz(co),re.sub(r'\W+','',str(ti).lower()),re.sub(r'\W+','',t.lower())[300:1500])
  done={}
  for i,(n,r) in S.items(): # the same posting scored under another city keeps its CV fit
    if i in T and r[1] in('New','Resume ready','Dealbreaker','Applied','Received') and r[18]=='Deep' and isinstance(r[34],(int,float)): done.setdefault(sig(r[7],r[3],T[i][0]),(n,r))
  for d in R[:int(sys.argv[1])]:
    t,u,l,tt,lk=T[d['id']]; b,y=blocks(t); ct=cond(t)
    print(f"\n## r{S[d['id']][0]} {d['title'][:80]} | {d['co'][:28]} | {d['loc'][:24]}"+(f" (posting says {l[:40]})" if lk<1 else ''))
    v=points(d,S[d['id']][1][24])
    if v: print('  AA:',v)
    w=done.get(sig(d['co'],d['title'],t))
    if w: print(f"  SAME POSTING as row {w[0]} ({w[1][8]}): AK {w[1][34]:.0f}, E {'Deal-breaker' if w[1][1]=='Dealbreaker' else 'Pending'}, L: {w[1][11]} | M: {w[1][12]} | N: {w[1][13]}"); continue
    m=remote(t,d['loc'])
    if m: print('  REMOTE?',m)
    if y: print('  SPONSORS?',y[0])
    if b: print('  BLOCK:',' || '.join(b)); i=ct.find('NEEDS:'); print('  ',ct[i:i+420] if i>=0 else ct[:420])
    else: print(ct)
