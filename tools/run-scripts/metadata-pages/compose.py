import pickle,re,json,subprocess,sys,html,datetime as dt
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
h,R=pickle.load(open('r.pkl','rb')); FS=json.load(open('files.json'))
try: CL=json.load(open('cl_scores.json'))
except: CL={}
PT=ZoneInfo('America/Los_Angeles')
fid=lambda u:(re.search(r'/d/([\w-]+)',u or '') or [None,None])[1]
MARK='(new entries go above this line)'
esc=lambda s:html.escape(str(s))
def day(v):
  if isinstance(v,dt.datetime): return v.strftime('%Y-%m-%d')
  m=re.match(r'\d{4}-\d\d-\d\d',str(v or '')); return m[0] if m else None
def made(link):
  f=FS.get(fid(link)); 
  return dt.datetime.fromisoformat(f[1].replace('Z','+00:00')).astimezone(PT).strftime('%Y-%m-%d') if f else None
def clean(path):
  t=subprocess.run(['pandoc',path,'-t','html','--wrap=none'],capture_output=True,text=True,check=True).stdout
  s=BeautifulSoup(t,'html.parser')
  for q in s('blockquote'): q.unwrap()
  for u in s('u'): u.unwrap()
  for th in s('thead'):
    rows=th('tr'); body=th.parent.find('tbody') or s.new_tag('tbody')
    for r in reversed(rows[1:]):
      r.extract()
      for c in r('th'): c.name='td'
      body.insert(0,r)
  if not s.find(['h2','h3']):
    pass
  for p in s('p'):   # numbered section titles typed as bold text
    tx=p.get_text(' ',strip=True)
    if re.match(r'^\d{1,2}\.\s+\S',tx) and len(tx)<90 and p.find('strong') and p.find('strong').get_text(' ',strip=True)==tx and not p.find_parent(['li','td']):
      p.name='h2'; p.string=tx
  removed=[]
  for e in s.find_all(['h1','h2','p'],limit=4):   # old title and old line of links, replaced by the page's own
    tx=e.get_text(' ',strip=True)
    if len(tx)>420 or e.find_parent('td'): continue
    title=re.search(r'\b(Analysis|Resume Review)\)?$|^(Recruiter analysis|Resume Review):|: recruiter analysis$',tx,re.I) and not re.search('Job link',tx)
    if title or (re.search(r'Job link',tx) and re.search(r'JD',tx)): removed.append(tx); e.extract()
  lv=[int(x.name[1]) for x in s.find_all(re.compile('^h[1-6]$'))]
  shift=3-min(lv) if lv else 0
  for x in s.find_all(re.compile('^h[1-6]$')):
    x.name='h%d'%min(6,int(x.name[1])+shift); x.attrs={}
  return s,removed
def score(s,pat):
  m=re.search(pat,s.get_text(' ')); return m
def log(r):
  L=[]
  if day(r['Found Date']) and re.match('Manual',str(r['Source search'])): L.append((day(r['Found Date']),0,'Added to the list by hand.'))
  elif day(r['Found Date']): L.append((day(r['Found Date']),0,'Found'+(' by the search "%s"'%r['Source search'] if r['Source search'] else '')+'.'))
  return L
def build(ref,files):
  r=[x for x in R if x['Job Ref']==ref][0]
  A,ra=clean(files['A']) if files.get('A') else (None,[]); V,rv=clean(files['V']) if files.get('V') else (None,[])
  at=A.get_text(' ') if A else ''; vt=V.get_text(' ') if V else ''
  m1=re.search(r'(?:Overall fit|Fit score):\s*(\d+)\s*/\s*100',at); m2=re.search(r'Revised fit:\s*(\d+)\s*(?:→|->|to)\s*(\d+)',vt) or re.search(r'Fit score:\s*(\d+)\s*/\s*100.{0,120}?Tailored resume:\s*(\d+)',at)
  c=CL.get(ref); L=log(r)
  for t,n in ((at,'Analysis written.'),(vt,'Resume check written.')):
    m=re.search(r'Prepared (\d{4}-\d\d-\d\d)',t)
    if m: L.append((m[1],2 if n[0]=='A' else 3,n))
  if made(r['Final Resume link']):
    v=re.search(r'\((v\d+)\)',FS[fid(r['Final Resume link'])][0])
    old=FS[fid(r['Final Resume link'])][1].startswith('2026-12-17T22') and day(r['Found Date'])<'2026-12-17'
    L.append((made(r['Final Resume link']),1,'Resume file copied into this Drive folder (it was made earlier).' if old else 'Resume saved'+(' (%s, the version linked above)'%v[1] if v else '')+'.'))
  if r['Final CL link'] and made(r['Final CL link']):
    v=re.search(r'\((v\d+)\)',FS[fid(r['Final CL link'])][0])
    L.append((made(r['Final CL link']),4,'Cover letter saved'+(' (%s, the version linked above)'%v[1] if v else '')+'.'))
  if c: L.append((c['day'],9,'Cover letter checked: %d / 100.'%c['score']))
  if day(r['Applied Date']): L.append((day(r['Applied Date']),5,'Applied.'))
  u=str(r['Last Update Date'] or '')
  m=re.match(r'(\d{4}-\d\d-\d\d)\s*(.*)',u)
  if m and m[2]: L.append((m[1],6,'Employer update: '+m[2].strip().rstrip('.')+'.'))
  st=str(r['Stage'] or ''); m=re.match(r'(Referral asked|Referred) (by [^\d]*)?(\d{4}-\d\d-\d\d)',st)
  if m: L.append((m[3],5,st+'.' if m[2] else m[1]+'.'))
  if r['Status']=='Expired' and day(r['Expired on']): L.append((day(r['Expired on']),7,'Closed: '+(r['Reason'] or 'no reason recorded')+'.'))
  L.append(('2026-12-30',10,'This page created from the job\'s earlier documents.'))
  L.sort(key=lambda x:(x[0],x[1]))
  a=lambda t,u:'<a href="%s">%s</a>'%(esc(u),t) if u else None
  links=' | '.join(x for x in [a('Job posting',r['Job link']),a('Job description',r['JD']),a('Resume (PDF)',r['Final Resume link']),a('Resume (editable)',r['Resume Doc']),a('Cover letter',r['Final CL link']),a('Employer email',r['Email'])] if x)
  o=['<h1>%s: %s</h1>'%(esc(r['Company']),esc(r['Title'])),'<p>Job Ref %s | %s</p>'%(esc(ref),esc(r['Location'] or 'place not recorded')),'<p>%s</p>'%links]
  rs=r['Final Resume Fit Score']
  before=m2[1] if m2 else (m1[1] if m1 else None); after=(int(rs) if rs not in (None,'') else (m2[2] if m2 else None))
  o+=['<h2>Scores</h2><table><colgroup><col style="width:30%"/><col style="width:18%"/><col style="width:52%"/></colgroup><thead><tr><th>What</th><th>Score</th><th>Details</th></tr></thead><tbody>']
  row=lambda *c:o.append('<tr>'+''.join('<td>%s</td>'%x for x in c)+'</tr>')
  row('Master CV against this job',(before+' / 100') if before else 'Not scored','See Analysis below.' if A else 'No analysis yet.')
  row('Tailored resume',('%s / 100'%after) if after else 'Not scored','See Resume check below.' if V else ('Score from the Analysis below. No resume check yet.' if after else 'No resume check yet.'))
  row('Cover letter',('%d / 100'%c['score']) if c else ('Not scored yet' if r['Final CL link'] else 'No letter'),(c['verdict']+' See Cover letter check below.') if c else ('' if r['Final CL link'] else 'None was written for this job.'))
  o+=['</tbody></table><h2>Activity log</h2><ul>']+['<li>%s: %s</li>'%(d,esc(t)) for d,_,t in L]+['<li>%s</li></ul>'%MARK]
  if A:
    for x in A.find_all('h3'):
      if V and 'interview prep' in x.get_text().lower():
        n=x.find_next_sibling()
        if n and n.name=='p' and 'Resume Review' in n.get_text(): n.clear(); n.append('What the tailored resume changed, why each line is on it, the keyword audit and interview questions with answers are under Resume check below.')
    o.append('<h2>Analysis</h2>'+str(A))
  if V: o.append('<h2>Resume check</h2>'+str(V))
  if c: o.append('<h2>Cover letter check</h2>'+c['html'])
  oldl=' | '.join(x for x in [a('Analysis',r['Analysis Link']),a('Resume Review',r['Resume Review'])] if x)
  o.append('<h2>Earlier documents</h2><p>The text above was copied from these files, which are unchanged: %s</p>'%oldl)
  H='\n'.join(o); open('out/%s.html'%ref,'w').write(H)
  subprocess.run(['pandoc','out/%s.html'%ref,'-f','html','-o','out/%s.docx'%ref],check=True)
  style('out/%s.docx'%ref)
  words=lambda s:len(s.get_text(' ').split()) if s else 0
  return dict(ref=ref,A=words(A),V=words(V),before=before,after=after,removed=ra+rv,log=L)
def style(p):
  import docx
  from docx.shared import Pt,Inches,RGBColor
  from docx.oxml.ns import qn
  from docx.oxml import OxmlElement
  d=docx.Document(p)
  for s in d.sections: s.left_margin=s.right_margin=Inches(.8); s.top_margin=s.bottom_margin=Inches(.7); s.page_width=Inches(8.5); s.page_height=Inches(11)
  sz={'Heading 1':18,'Heading 2':15,'Heading 3':12,'Heading 4':11}
  for st in d.styles:
    if st.type!=1: continue
    f=st.element.get_or_add_rPr().find(qn('w:rFonts'))
    if f is None: f=OxmlElement('w:rFonts'); st.element.get_or_add_rPr().append(f)
    for k in list(f.attrib): del f.attrib[k]
    for k in ('ascii','hAnsi','cs','eastAsia'): f.set(qn('w:'+k),'Arial')
    st.font.size=Pt(sz.get(st.name,10)); 
    if st.name in sz: st.font.color.rgb=RGBColor(0x1f,0x3a,0x5f); st.font.bold=True; st.font.italic=False; st.paragraph_format.keep_with_next=True; st.paragraph_format.space_before=Pt(12 if st.name!='Heading 2' else 18); st.paragraph_format.space_after=Pt(4)
    else: st.paragraph_format.space_after=Pt(5); st.paragraph_format.space_before=Pt(0)
  for t in d.tables:
    pr=t._tbl.tblPr; b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
      x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'BFBFBF'); b.append(x)
    pr.append(b)
    for i,rw in enumerate(t.rows):
      trp=rw._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); trp.append(cs)
      for c in rw.cells:
        if i==0:
          sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),'E8EEF5'); c._tc.get_or_add_tcPr().append(sh)
        for q in c.paragraphs:
          q.paragraph_format.space_after=Pt(2)
          for n in q.runs:
            n.font.size=Pt(9)
            if i==0: n.font.bold=True
  d.save(p)
