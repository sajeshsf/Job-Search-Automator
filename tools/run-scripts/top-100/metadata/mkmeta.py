# mkmeta.py N [ID ...] : makes Metadata files (docx in JSA_HOME/out/metadata) for the N best open scored jobs with total >= `metadata_min_score`, a saved posting and no Metadata Link.
# Jobs scored again soon (recheck/ not done) are left out. Page format: the plugin's references/job-metadata.md. Prints: ID, sheet row, sha256, path, title.
# After uploading, put the links in links.json ({ID: url}) and write them to column S with `mkmeta.py links` (prints row and link from the newest export).
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,json,os,re,html,subprocess,hashlib,datetime as dt
from zoneinfo import ZoneInfo
sys.path[:0]=[CODE+'/top-100/queue',CODE+'/top-100/recheck']
import next as nx, rnext as rr
B=HOME+'/top-100/metadata/'; OUT=HOME+'/out/metadata/'; os.makedirs(OUT,exist_ok=True)
J=lambda f,z:json.load(open(B+f)) if os.path.exists(B+f) else z
S=nx.sheet(); links=J('links.json',{})
if sys.argv[1]=='links':
  for k,u in links.items():
    if k in S and not S[k][1][19]: print(S[k][0],k,u,S[k][1][7],'|',S[k][1][3])
  sys.exit()
MIN=nx.PROF.get('metadata_min_score',50)
from docstyle import style
T=rr.texts(); X=rr.J('sets.json',{'order':[]})['order']; D=set(rr.J('done.json',[])); wait=set(X)-D
e=lambda s:html.escape(re.sub(r'\.0$','',str(s if s is not None else '')))
today=dt.datetime.now(ZoneInfo(nx.PROF.get('timezone','UTC'))).strftime('%Y-%m-%d'); MARK='(new entries go above this line)'
day=lambda v:(re.match(r'\d{4}-\d\d-\d\d',str(v or '')) or [None])[0]
R=[(k,n,r) for k,(n,r) in S.items() if r[1] in('New','Resume ready') and isinstance(r[2],(int,float)) and r[2]>=MIN and r[18]=='Deep' and not r[19] and k in T and k not in links and k not in wait]
if len(sys.argv)>2: R=[x for x in R if x[0] in sys.argv[2:]]
R.sort(key=lambda x:-x[2][2]); print('waiting for a Metadata file',len(R))
def jd(t):
  o=[];ul=False
  for l in t.split('\n'):
    l=l.strip()
    if not l: continue
    b=re.match(r'^[-*•·]\s*(.+)',l)
    if b and not ul: o.append('<ul>'); ul=True
    if not b and ul: o.append('</ul>'); ul=False
    o.append('<li>%s</li>'%html.escape(b[1]) if b else '<p>%s</p>'%html.escape(l))
  return '\n'.join(o+(['</ul>'] if ul else []))
li=lambda s,z:'<ul>'+''.join('<li>%s</li>'%html.escape(x.strip()) for x in str(s).split(' · ') if x.strip())+'</ul>' if s else '<p>%s</p>'%z
for k,n,r in R[:int(sys.argv[1])]:
  a=lambda t,u:'<a href="%s">%s</a>'%(html.escape(str(u)),t) if u else None
  L=[(day(r[15]),'Found'+(' by the search "%s"'%r[14] if r[14] and not str(r[14]).startswith('Manual') else '')+'.')] if day(r[15]) else []
  L+=[(today,'Page made with the saved job description, the analysis and the score. Total score %s, CV match %s / 100.'%(e(round(r[2],1)),e(r[34])))]
  bon=str(r[24] or ''); v=re.search(r'visa \d+ \(([^)]*)\)',bon)
  spons='The posting says it sponsors.' if v and v[1]=='posting' else ('The company is a known sponsor: %s. The posting itself does not promise it.'%v[1] if v else 'No sponsorship record found for this company, and the posting does not promise it.')
  rem='The posting says the job can be done remotely.' if 'remote (posting)' in bon else 'Remote is mentioned, but this job is not fully remote.' if 'not remote' in bon else 'The posting says nothing clear about remote work.'
  t,u=T[k][0],T[k][1]
  h=['<h1>%s: %s</h1>'%(e(r[7]),e(r[3])),'<p>%s%s</p>'%('Job Ref %s | '%e(r[0]) if r[0] else '',e(r[8]) or 'place not recorded'),'<p>%s</p>'%' | '.join(x for x in [a('Job posting',r[4]),a('Posting text source',u) if u and u!=r[4] else None,a('Resume (PDF)',r[5]),a('Resume (editable)',r[21])] if x),
   '<h2>Scores</h2><table><thead><tr><th>What</th><th>Score</th><th>Details</th></tr></thead><tbody><tr><td>Master CV against this job</td><td>%s / 100</td><td>See Analysis below.</td></tr><tr><td>Total score</td><td>%s / 100</td><td>%s</td></tr><tr><td>Tailored resume</td><td>%s</td><td>No resume check yet.</td></tr><tr><td>Cover letter</td><td>No letter</td><td>None was written for this job.</td></tr></tbody></table>'%(e(r[34]),e(round(r[2],1)),e(r[36]),(e(r[23])+' / 100' if r[23] else 'Not scored' if r[5] else 'No resume')),
   '<h2>Activity log</h2><ul>'+''.join('<li>%s: %s</li>'%(d,html.escape(x)) for d,x in L)+'<li>%s</li></ul>'%MARK,
   '<h2>Analysis</h2><h3>What fits</h3>',li(r[11],'Nothing recorded.'),'<h3>Gaps</h3>',li(r[12],'None found.'),'<h3>Missing keywords</h3><p>%s</p>'%(e(r[13]) or 'None'),'<h3>Visa and place</h3><p>%s %s</p>'%(html.escape(spons),rem),
   '<h2>Resume check</h2><p>Not done yet. %s</p><h2>Job description</h2><p>As posted, saved for this page on %s.</p>'%('The resume linked above has no check yet.' if r[5] else 'It is added when a resume is tailored for this job.',today),jd(t)]
  f=OUT+re.sub(r'\W+','_',k)[:80]; open(f+'.html','w').write('\n'.join(h))
  subprocess.run(['pandoc',f+'.html','-f','html','-o',f+'.docx'],check=True); style(f+'.docx')
  ti=re.sub(r'\s+',' ',(str(r[0]) if r[0] else '')+'%s - %s - Metadata'%(r[7],re.sub(r'[/\\]','-',str(r[3])[:90])))
  print(k,'| r%d |'%n,hashlib.sha256(open(f+'.docx','rb').read()).hexdigest(),'|',f+'.docx','|',ti,'|',round(r[2],1))
