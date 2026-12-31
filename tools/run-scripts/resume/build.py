"""Build tailored resumes that fill exactly two pages. Every line comes from resume.json, word for word.

Reads from $JSA_HOME/resume/: resume.json (the CV lines), template.docx (the layout), jd.json (posting text by job
number) and new.txt (one line per resume: number|archetype|company|role|headline|summary|picks). Writes to out/ there.
Needs python-docx, soffice and pdftotext.
"""
import docx,copy,json,re,subprocess,glob,os
HOME=os.path.join(os.environ.get('JSA_HOME','.'),'resume')
R=json.load(open(f'{HOME}/resume.json'))
B,S,AR,JOBS,T=R['bullets'],R['skills'],R['archetypes'],R['jobs'],R['template_paragraphs']
JD=json.load(open(f'{HOME}/jd.json'))
def txt(r):
  return JD[str(r)]
def order(line,j):
  parts=re.split(r', (?![^()]*\))',line)
  def hit(p):
    ws=[w for w in re.split(r'[^A-Za-z0-9+#.]+',p) if len(w)>2 or w in('C','C#')]
    return any(re.search(r'(?<![A-Za-z0-9])'+re.escape(w)+r'(?![A-Za-z0-9+#])',j) for w in ws)
  o=sorted(parts,key=lambda p:not hit(p))
  for x,i in R.get('pinned_skills',{}).items():
    if x in o: o.remove(x); o.insert(i,x)
  return ', '.join(o)
SP=[]
for l in open(f'{HOME}/new.txt'):
  f=l.rstrip('\n').split('|'); assert len(f) in(6,7),l[:60]
  r,ar,co,role,head,summ=f[:6]; fr={}
  for g in (f[6].split(';') if len(f)>6 else []):
    k=g.split()
    if k[0] in('S','E'): fr[k[0]]=k[1:]
    else: fr[k[0][0]]=k
  SP.append(dict(r=int(r),ar=ar,co=co,role=role,head=head,summ=summ,fr=fr))
def picks(s,n):
  a=AR[s['ar']]; out={}
  for job in JOBS:
    b=job['key']
    fr=s['fr'].get(b,[]); d=a.get(b,'').split()
    lst=fr+[x for x in d if x not in fr]
    c=job['max'] or n   # max null: this job takes the lines that fill the page
    if job.get('picks_set_length') and fr: c=max(len(fr),1)
    if n>=8: c=max(c,job.get('min',0))
    out[b]=lst[:c]
  return out
def build(s,n,fn,preview=False,extra=0):
  d=docx.Document(f'{HOME}/template.docx'); ps=d.paragraphs
  tp={k:ps[i] for k,i in T.items()}
  tp={k:copy.deepcopy(v._p) for k,v in tp.items()}
  sect=d.element.body.sectPr
  for e in list(d.element.body):
    if e is not sect: d.element.body.remove(e)
  from docx.text.paragraph import Paragraph
  def add(k,*t):
    p=copy.deepcopy(tp[k]); sect.addprevious(p); P=Paragraph(p,d); rs=P.runs
    for i,x in enumerate(t): rs[i].text=x
    for r in rs[len(t):]: r._r.getparent().remove(r._r)
    return P
  add('name',R['name']); add('contact',ps_contact)
  add('title',s['head']); add('summ',s['summ'])
  add('h','EXPERIENCE'); pk=picks(s,n)
  for i,job in enumerate(JOBS):
    b=job['key']; e,l,ro,dt=job['heading']; P=add('emp',e,'\t'+l)
    if i: P.paragraph_format.space_before=docx.shared.Pt(4+extra)
    add('role',ro,'\t'+dt)
    for x in pk[b]: add('b',B[x])
  add('h','EDUCATION'); e,l,ro,dt=R['education']; add('emp',e,'\t'+l)
  add('role',ro,'\t'+dt)
  if R.get('education_line'): add('b',B[s['fr'].get('E',[R['education_line']])[0]])
  add('h','SKILLS'); j=txt(s['r'])
  for k in s['fr'].get('S',AR[s['ar']]['S'].split()):
    n1,l=S[k]; add('sk',n1+':',' '+order(l,j))
  if R.get('recognition'): add('sk',R['recognition'][0]+':',' '+R['recognition'][1])
  for e in d.part.numbering_part._element.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts'):
    for k in list(e.attrib): e.set(k,'Arial')
  d.core_properties.title=''; d.save(fn)
  return pk
ps_contact=docx.Document(f'{HOME}/template.docx').paragraphs[T['contact']].text
def measure(pdf):
  t=subprocess.run(['pdftotext','-bbox-layout',pdf,'-'],capture_output=True,text=True).stdout
  return [round((max(float(y) for y in re.findall(r'<word [^>]*yMax="([\d.]+)"',p))-43)/(792-86),3) for p in t.split('<page ')[1:] if '<word' in p]
if __name__=='__main__':
  os.makedirs(f'{HOME}/out',exist_ok=True); os.chdir(f'{HOME}/out')
  st={s['r']:dict(n=14,lo=4,hi=22,done=None) for s in SP}
  # refit loop
  for it in range(12):
    todo=[s for s in SP if not st[s['r']]['done']]
    if not todo: break
    for f in glob.glob('*.pdf')+glob.glob('*.docx'):
      if int(f.split('.')[0]) in [s['r'] for s in todo]: os.remove(f)
    for s in todo: build(s,st[s['r']]['n'],f"{s['r']}.docx",extra=st[s['r']].get('x',0))
    subprocess.run(['soffice','--headless','--convert-to','pdf']+[f"{s['r']}.docx" for s in todo],capture_output=True)
    for s in todo:
      z=st[s['r']]; m=measure(f"{s['r']}.pdf"); z['m']=m
      over=len(m)>2; p2=m[1] if len(m)>1 else 0
      if not over and 0.94<=p2<=0.986 and m[0]>=.93: z['done']=1; continue
      if over: z['hi']=min(z['hi'],z['n']-1)
      else: z['lo']=max(z['lo'],z['n']); z['best']=z['n']
      if z['lo']>=z['hi']:
        z['n']=z['lo']; z['x']=z.get('x',0)+ (1.5 if not over else -1); 
        if z['x']<-3 or z['x']>8: z['done']=2
        z['hi']=z['lo']
      else:
        step=max(1,int((1-p2)/.035)) if not over else max(1,int(m[2]/.03)+1)
        z['n']=min(z['hi'],z['n']+step) if not over else max(z['lo'],z['n']-step)
    print(it,sum(bool(z['done']) for z in st.values()),flush=True)
  json.dump(st,open(f'{HOME}/state.json','w'))
  for r,z in st.items():
    if z['done']!=1: print(r,z)
