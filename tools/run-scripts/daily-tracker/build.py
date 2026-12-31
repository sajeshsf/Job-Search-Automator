#!/usr/bin/env python3
"""Task file. build.py <day> <master.xlsx> <network.xlsx> <recruiter.xlsx> <out.xlsx> [prev=<file of the day before>.xlsx] [own=<that day's current file>.xlsx] [now=YYYY-MM-DD] [apps=0]
plan.json holds the task keys given to each day; a key planned for another day from `now` on is not used again.
Reads daily.json (day-specific inbox items), state.json, cv_queue.json next to this file. Read README.md first."""
import sys,json,re,datetime as dt,os
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
H=os.path.join(os.environ['JSA_HOME'],'daily-tracker') if os.environ.get('JSA_HOME') else os.path.dirname(os.path.abspath(__file__))
day=dt.date.fromisoformat(sys.argv[1]); mp,npth,rp,out=sys.argv[2:6]; opt=dict(a.split('=',1) for a in sys.argv[6:]); prev=opt.get('prev'); own=opt.get('own'); now=dt.date.fromisoformat(opt.get('now') or sys.argv[1])
J=lambda n:json.load(open(os.path.join(H,n)))
state=J('state.json'); inbox=J('daily.json'); cvq=J('cv_queue.json'); T=state['targets']; T['applications']=int(opt.get('apps',T['applications']))
def rows(p,tab):
    q=[x for x in openpyxl.load_workbook(p,data_only=True)[tab].iter_rows(values_only=True) if any(x)]
    return [dict(zip(q[0],x)) for x in q[1:]]
def d(v):
    if hasattr(v,'date'): return v.date()
    m=re.match(r'\d{4}-\d\d-\d\d',str(v or '')); return dt.date.fromisoformat(m[0]) if m else None
tabs=openpyxl.load_workbook(npth,read_only=True).sheetnames
A=[x for x in rows(mp,'All jobs') if x['Company']]; N=rows(npth,'People at companies' if 'People at companies' in tabs else 'Network'); R=rows(rp,'Recruiters')
START=dt.date.fromisoformat(state['project_start'])  # nothing before it counts
week=lambda x:(x-(START-dt.timedelta(START.weekday()))).days//7+1  # Monday to Sunday, week 1 holds the start
# Job Ref shown on every task about a job, found from the task's key
byjob={'app:'+str(x['Job ID'] or x['Job link']):str(x['Job Ref'] or '') for x in A}
bylink={str(x['Job link']):str(x['Job Ref'] or '') for x in A if x['Job link']}; refset={v for v in byjob.values() if v}
netref={f"net:{x['Send order']:.0f}":str(x['Job Refs'] or '') for x in N if isinstance(x['Send order'],(int,float))}
recref={f"rec:{x['LinkedIn']}":bylink.get(str(x['Job link']),'') for x in R}
def refof(key,given=()):
    v=given or inbox.get('job_refs',{}).get(key) or byjob.get(key) or netref.get(key) or recref.get(key) or (key[4:] if key.startswith('ref:') else '')
    if isinstance(v,str): v=re.split(r'[,;\s]+',v)
    return '\n'.join(dict.fromkeys(z for z in v if z in refset))
ticked=set(); mine=[]
PL=os.path.join(H,'plan.json'); plan=json.load(open(PL)) if os.path.exists(PL) else {}
planned=set(plan.get(str(day),[]))
for f in (prev,own):
    if not f: continue
    for s in openpyxl.load_workbook(f):
        if s.title in('Activity log','How am I doing'): continue
        kc=11
        if f==own:  # rows ticked in this day's own file stay in it, ticked
            it=s.iter_rows(values_only=True); hd=next(it,())
            for r in it:
                m_=dict(zip(hd,r))
                if m_.get('Done') is True and m_.get('Key'): mine.append(m_)
        for r in s.iter_rows(values_only=True):
            if r and 'Key' in r: kc=r.index('Key'); continue
            if r and r[0] is True and len(r)>kc and r[kc]: ticked.add(r[kc])
ticked|={k for e,ks in plan.items() if e!=str(day) and dt.date.fromisoformat(e)>=now for k in ks}
done_cv=set(state['cv_done'])|{k[3:] for k in ticked if k.startswith('cv:')}
sent=[x for x in A if x['Status'] in('Applied','Shortlisted','Rejected')]
MINS={'Resume Only':5,'Resume+CL':8,'Long':15,'Company site':12}
num=lambda v:v if isinstance(v,(int,float)) else 0
url=lambda u,t:f'=HYPERLINK("{u}","{t}")' if u else ''
sign=lambda s:(s or '').strip()
Counter=__import__('collections').Counter
fit=lambda sc:min(30,num(sc)/80*30)
def urg(due):
    if not due: return 0
    n=(due-day).days; return 15 if n<=2 else 10 if n<=4 else 5
WARM=dict(process=50,referred=45,friend=35,short=30,recruiter=20,applied=15,cold=10)
def val(warm,f,u=0): return round(min(100,WARM[warm]+f+u))
def job(x,why,link=None):
    how=x['Apply type']
    if how=='Referral' and x['Was'] in MINS: how=x['Was']
    m=MINS.get(how,10)
    if why.startswith('Referred'): m=15
    w='referred' if why.startswith('Referred') else 'cold'
    u=10 if w=='referred' else urg(closes.get(x['Job Ref'])) or (5 if d(x['Posted Date']) and (day-d(x['Posted Date'])).days<=3 else 0)
    return dict(type='Apply with referral' if w=='referred' else 'Apply',value=val(w,fit(x['Total score']),u),key='app:'+str(x['Job ID'] or x['Job link']),task=f"{x['Company']}: {x['Title']}",how=f"Score {num(x['Total score']):.0f}. {x['Location'] or ''}. {why}".replace('. . ','. '),
        open=link or x['Job link'],resume=x['Final Resume link'],cl=x['Final CL link'],msg='',min=m)
ready=sorted([x for x in A if x['Status']=='Resume-Ready' and x['Final Resume link'] and x['Job Ref'] not in inbox.get('hold',{})],key=lambda x:-num(x['Total score']))
ready=[x for x in ready if 'app:'+str(x['Job ID'] or x['Job link']) not in ticked]
got={k:v for k,v in inbox['referred'].items()}; closes={k:dt.date.fromisoformat(v) for k,v in inbox['closes'].items()}
g0,g1,g2,g3=[],[],[],[]; cos=set()
for x in ready:
    ref=x['Job Ref']; asked=str(x['Stage'] or '').startswith('Referral asked'); fu=d(x['Next follow-up'])
    if ref in got: g0.append(job(x,'Referred. Apply through this link so the referral counts.',got[ref])); continue
    if str(x['Stage'] or '').startswith('Referred'): g0.append(job(x,'Referred. Apply through the personal link in the referral email so the referral counts.')); continue
    if x['Apply type']=='Referral':
        if not(asked and fu and fu<=day): continue  # Next follow-up = the day the user applies alone
        who=(x['Connection'] or 'your contact').split(' (')[0]; who='your friend' if who.startswith('Friend') else 'your contact' if ';' in who else who
        u=re.search(r'\((https?://[^)\s]+)\)',str(x['Notes'] or '')); wd=d(re.search(r'\d{4}-\d\d-\d\d',str(x['Stage']))[0]); why=f"You asked {who} on {wd:%B} {wd.day}, so apply from {fu:%B} {fu.day} on if there is no answer. If you have a referral link, use it."
        if ref in closes: g1.append(job(x,f"Closes {closes[ref]:%b} {closes[ref].day}. "+why,u and u[1]))
        else: g2.append(job(x,why,u and u[1]))
        continue
    if ref in closes: g1.append(job(x,f"Closes {closes[ref]:%b} {closes[ref].day}.")); continue
    if x['Company'] in cos: continue
    cos.add(x['Company']); g3.append(job(x,{'Long':'Long form.','Resume Only':'Easy Apply.','Resume+CL':'Easy Apply with cover letter.'}.get(x['Apply type'],'')))
for g_ in (g0,g1,g2,g3):
    for a in g_:
        t_=inbox.get('job_notes',{}).get(a['key'])
        if t_: a['how']+=' '+t_
n=T['applications']; cap=T['waited_max']
apps=(g0+g1+g2[:cap]+g3)[:n]; used={a['key'] for a in apps}
more=[a for a in sorted(g2+g3,key=lambda a:-int(re.search(r'\d+',a['how'])[0])) if a['key'] not in used][:T['extra']]
# people: at least 10 recruiters a day, at most 2 per company
isrec=lambda t:re.search(r'recruit|talent acq|head of talent|staffing|u\.s\. managing partner',str(t),re.I)
notes=[]; per=Counter(); pin=inbox.get('pin_people',[])
chk=lambda x:(' '+str(x['Check first']).rstrip('.')+'.') if x['Check first'] else ''
pool=[x for x in R if x['Status']=='To send' and not str(x['Connection']).startswith('1st')]
print('recruiters left in the Recruiter Tracker:',len(pool))
pool.sort(key=lambda x:(f"rec:{x['LinkedIn']}" not in planned,-num(x['Rating']),x['Link type']!='Profile'))
took=set()
for lim in (2,3,5,99):  # at most 2 per company; more only when a day would stay under 10
    for x in pool:
        if len(notes)>=T['recruiter_notes']: break
        key=f"rec:{x['LinkedIn']}"
        if per[x['Company']]>=lim or key in ticked or key in took: continue
        per[x['Company']]+=1; took.add(key); ap=num(x['Applied there'])>0
        notes.append(dict(type='Message recruiter',value=val('recruiter',num(x['Rating'])*.3,5 if ap else 0),key=key,task=f"{x['Name']}, {x['Title']}, {x['Company']}",how=f"Rated {num(x['Rating']):.0f} of 100.{' You have applied there.' if ap else ''}{chk(x)}",open=x['LinkedIn'],resume='',cl='',msg=sign(x['Connection note']),min=3))
seen=set(per)
byco={}
for x in sent:
    if x['Status']=='Rejected': continue
    k=(x['Status']=='Shortlisted',d(x['Applied Date']) or dt.date.min); byco[x['Company']]=max(byco.get(x['Company'],k),k)
cand=[x for x in N if x['Status']=='To send' and x['Company'] in byco and x['Company'] not in seen]
cand.sort(key=lambda x:(f"net:{num(x['Send order']):.0f}" not in planned,len(notes)<T['recruiter_notes'] and not isrec(x['Title']),x['Name'] not in pin,not byco[x['Company']][0],x['Link type']!='Profile',bool(x['Check first']),-byco[x['Company']][1].toordinal(),num(x['Send order'])))
pn={k for ks in plan.values() for k in ks}-planned
c2={x['Company'] for x in N if f"net:{num(x['Send order']):.0f}" in pn and not isrec(x['Title'])}; k=0; c3=set()  # one leader per company over the week; a recruiter there is still fine
for x in cand:
    if k>=T['company_notes'] and not isrec(x['Title']): continue
    if (x['Company'] in c2 and not (isrec(x['Title']) and x['Company'] not in c3)) or f"net:{num(x['Send order']):.0f}" in ticked: continue
    c2.add(x['Company']); c3.add(x['Company']); k+=1
    st='you are shortlisted there' if byco[x['Company']][0] else f"you applied {byco[x['Company']][1]:%b} {byco[x['Company']][1].day}"
    rc=isrec(x['Title']); w='short' if byco[x['Company']][0] else 'recruiter' if rc else 'applied'
    notes.append(dict(type='Message recruiter' if rc else 'Connect with leader',value=val(w,20,5 if x['Name'] in pin else 0),key=f"net:{num(x['Send order']):.0f}",task=f"{x['Name']}, {x['Title']}, {x['Company']}",how=f"{st[0].upper()+st[1:]}.{chk(x)}",open=x['LinkedIn'],resume='',cl='',msg=sign(x['Connection note']),min=3))
    if k>=T['company_notes'] and sum(a['type']=='Message recruiter' for a in notes)>=T['recruiter_notes']: break
bad=[x['task'] for x in notes if len(x['msg'])>300]; assert not bad,bad
# one-off tasks written by hand in daily.json: todo (today) and extra (optional tab)
jobs={str(x['Job Ref']):x for x in A if x['Job Ref']}
def hand(i):
    j=[jobs[r] for r in i.get('jobs',[]) if r in jobs]; best=max([num(x['Total score']) for x in j],default=0)
    v=i.get('value') or val(i['warm'],fit(best),urg(dt.date.fromisoformat(i['due']) if i.get('due') else None))
    r=next((x['Final Resume link'] for x in j if x['Final Resume link']),'')
    return dict(type=i['type'],value=v,key=i['key'],task=i['task'],how=i['how'],open=i.get('open') or (j[0]['Job link'] if j else ''),jobs=i.get('jobs'),resume=i.get('resume') or r,cl=i.get('cl',''),msg=re.sub(r'\{resume:(\w+)\}',lambda m:jobs[m[1]]['Final Resume link'] or '',i.get('msg','')),min=i['min'])  # {resume:<Job Ref>} = that job's resume link
todo=[hand(i) for i in inbox['todo'] if i['key'] not in ticked and (not i.get('from') or dt.date.fromisoformat(i['from'])<=day)]
# referral asks: one task per person, only jobs nobody was asked about
handrefs={r for i in inbox['todo']+inbox.get('extra',[]) for r in i.get('jobs',[])}
ppl={x['Connection'] for x in ready if x['Connection'] and (str(x['Stage'] or '').startswith('Referral asked') and d(x['Next follow-up']) and d(x['Next follow-up'])>day or x['Job Ref'] in handrefs)}
from urllib.parse import quote
CON={x['Company']:x for x in rows(npth,'Connections')} if 'Connections' in tabs else {}
def person(who,co):  # LinkedIn profile from the tab Connections; else a search among the user's own connections
    p=re.search(r'https://\S+',str((CON.get(co) or {}).get('LinkedIn profile') or ''))
    if p: return p[0].rstrip(';,')
    n=(who or '').split(';')[0]; m=re.match(r'(.*?) \((.*)\)$',n.strip()); q=m[1] if m else n.strip()
    if ' ' not in q: q=(q+' '+co).strip()
    return 'https://www.linkedin.com/search/results/people/?keywords='+quote(q)+'&network=%5B%22F%22%5D'
SIGN='Thanks,\n'+state['signature']
refs=[]
for x in ready:
    if len(refs)>=T['referrals'] or not n: break
    if x['Apply type']!='Referral' or x['Stage'] or x['Job Ref'] in got or x['Job Ref'] in handrefs: continue
    who=x['Connection'] or ''; co=x['Company']
    if (who or co) in ppl or 'ref:'+str(x['Job Ref']) in ticked: continue
    ppl.add(who or co); nm=who.split(' (')[0].split(';')[0].split()[0] if who and not who.startswith('http') and not who.startswith('Friend') else '[Name]'
    refs.append(dict(type='Ask for referral',value=val('friend',fit(x['Total score'])),key='ref:'+str(x['Job Ref'] or x['Job ID']),task=f"{nm if nm!='[Name]' else 'Your contact'}, {co}: ask for a referral, {x['Title']}",how="Tick this when it's sent. The one-day wait starts then.",open=person(who,co),resume=x['Final Resume link'],cl='',
      msg=f"Hi {nm}, hope you're doing well. I'm looking for my next role, and this one at {co} fits my background: {x['Title']}, {x['Job link']}. Would you be comfortable referring me? I haven't applied yet, so your referral can go in first. My resume is attached{', and it is also here: '+x['Final Resume link'] if x['Final Resume link'] else ''}. No worries at all if it isn't possible.\n\n{SIGN}",min=5))
cv=[dict(type='Improve CV',value=i.get('value',40),key='cv:'+i['id'],task=i['task'],how=i['how']+' Only add what is true.',open=state['cv_link'],resume='',cl='',msg='',min=i['min']) for i in cvq if i['id'] not in done_cv][:T['cv']]
handapps={'app:'+str(jobs[r]['Job ID'] or jobs[r]['Job link']) for i in inbox['todo'] for r in i.get('jobs',[]) if i['key'].startswith('app:') and r in jobs}
apps=[a for a in apps if a['key'] not in handapps][:n-sum(t['key'].startswith('app:') for t in todo)]
used={a['key'] for a in apps}|handapps
more=[a for a in sorted(g2+g3,key=lambda a:-a['value']) if a['key'] not in used][:T['extra']] if n else []
S=sorted(todo+apps+refs+notes+cv,key=lambda a:(-a['value'],a['min']))
assert len({a['key'] for a in S})==len(S)
mk={m['Key'] for m in mine}; S=[a for a in S if a['key'] not in mk]
MSG={'Message recruiter','Connect with leader','Ask for referral','Ask for introduction','Ask a friend','Answer recruiter','Send correction','Send write-up'}
nrec=sum(a['type']=='Message recruiter' for a in S)+sum(m['Key'].startswith('rec:') for m in mine)
for a in S: a['type']='Message Connection' if a['type'] in MSG else a['type']
for m in mine: m['Task type']='Message Connection' if m['Task type'] in MSG else m['Task type']
wb=openpyxl.Workbook(); ws=wb.active; ws.title='Today'
navy='1F3A5F'; fill=lambda c:PatternFill('solid',fgColor=c); F=lambda **k:Font(name='Arial',size=k.pop('size',10),**k); wrap=Alignment(wrap_text=True,vertical='top')
HD=['Done','#','Task type','Job Ref','Task','What to do','Value','Open','Resume','Cover letter','Message to copy','Min','Key']; W=[7,5,20,20,42,46,8,9,10,12,62,6,12]
boxes=[]
def put(ws,r,items):
    for k,a in enumerate(items,1):
        vals=[False,k,a['type'],refof(a['key'],a.get('jobs') or ()),a['task'],a['how'],a['value'],url(a['open'],'Open'),url(a['resume'],'Resume'),url(a['cl'],'Letter'),a['msg'],a['min'],a['key']]
        for c,v in enumerate(vals,1):
            e=ws.cell(r,c,v or (False if c==1 else None)); e.alignment=Alignment(vertical='top',horizontal='center') if c in(1,2,7,12) else wrap; e.font=F(color='1155CC',underline='single') if c in(8,9,10) and v else F(bold=(c==5))
        r+=1
    return r
def head(ws,r):
    for c,v in enumerate(HD,1): e=ws.cell(r,c,v); e.font=F(bold=True,color='FFFFFF'); e.fill=fill(navy); e.alignment=wrap
def fmt(ws):
    for c,w in enumerate(W,1): ws.column_dimensions[L(c)].width=w
    ws.column_dimensions['M'].hidden=True
total=len(S)+len(mine)
head(ws,1); r=2
for k,a in enumerate(sorted(S+mine,key=lambda a:-(a.get('value',a.get('Value')) or 0)),1):
    if 'key' in a: put(ws,r,[a])
    else:
        put(ws,r,[dict(type=a['Task type'],task=a['Task'],how=a['What to do'],value=a['Value'],open='',resume='',cl='',msg=a['Message to copy'],min=a['Min'],key=a['Key'])]); ws.cell(r,1).value=True
        for c in (8,9,10): ws.cell(r,c).value=a[HD[c-1]]
    ws.cell(r,2).value=k; r+=1
boxes=[('Today',1,r-1)]
last=r-1; fmt(ws); ws.freeze_panes='A2'
# scoreboard
g=wb.create_sheet('How am I doing'); t0=dt.date.fromisoformat(inbox['as_of'])
sent=[x for x in sent if (d(x['Applied Date']) or START)>=START]; ad=[d(x['Applied Date']) for x in sent if d(x['Applied Date'])]
rep=[(d(x['Last Update Date']),x['Status']) for x in sent if x['Status']!='Applied']
nd=[d(x['Date sent']) for x in N+R if d(x['Date sent']) and d(x['Date sent'])>=START]
rd=[dt.date.fromisoformat(m[1]) for x in A for m in [re.match(r'Referral asked (?:by )?(\d{4}-\d\d-\d\d)',str(x['Stage'] or ''))] if m]+[dt.date.fromisoformat(z) for z in state['referral_log']]
wk=lambda l,a,b:sum(1 for z in l if z and a<=z<=b)
a1,b1=t0-dt.timedelta(6),t0; a0,b0=t0-dt.timedelta(13),t0-dt.timedelta(7)
tot=len(sent); fwd=sum(x['Status']=='Shortlisted' for x in sent); rej=sum(x['Status']=='Rejected' for x in sent)
old=[x for x in sent if d(x['Applied Date']) and (t0-d(x['Applied Date'])).days>=7]; olda=sum(x['Status']!='Applied' for x in old)
ppln=len(N)+len(R); young=tot-len(old); w1=wk(ad,a1,b1); easy=sum(x['Apply type'] in('Resume Only','Resume+CL') for x in sent)
F_=dict(total=tot,forward=fwd,rejected=rej,week=w1,prev=wk(ad,a0,b0),old=len(old),old_answered=olda,young=young,notes_sent=len(nd),people=ppln,refs_week=wk(rd,a1,b1),easy=easy,today=wk(ad,t0,t0))
print(json.dumps(F_))
g['A1']='How am I doing?'; g['A1'].font=F(size=16,bold=True,color=navy)
g['A2']=f"Counted from {START:%B} {START.day}, the start of the search, through {t0:%B} {t0.day} (week {week(t0)})"; g['A2'].font=F(color='666666'); r=4
for ln in inbox['verdict']:
    g.cell(r,1,ln.format(**F_)).font=F(size=12 if r==4 else 10,bold=(r==4)); g.merge_cells(start_row=r,start_column=1,end_row=r,end_column=6); g.cell(r,1).alignment=wrap; g.row_dimensions[r].height=34; r+=1
r+=1
def tbl(r,h,rs):
    for c,v in enumerate(h,1): e=g.cell(r,c,v); e.font=F(bold=True,color='FFFFFF'); e.fill=fill(navy); e.alignment=wrap
    for x in rs:
        r+=1
        for c,v in enumerate(x,1):
            e=g.cell(r,c,v); e.font=F(bold=(c==1)); e.alignment=Alignment(wrap_text=True,vertical='top',horizontal='left')
    return r+2
ap,npd=T['applications'],T['recruiter_notes']+T['company_notes']
def verdict(v,t): return 'On track' if v>=t else ('Close' if v>=.7*t else 'Behind')
r=tbl(r,['Your effort, last 7 days','You','Target','Reading','Week before'],[
 ['Applications sent',w1,ap*7,verdict(w1,ap*7),wk(ad,a0,b0)],
 ['Messages to recruiters and leaders',wk(nd,a1,b1),npd*7,verdict(wk(nd,a1,b1),npd*7),wk(nd,a0,b0)],
 ['Referrals asked for',wk(rd,a1,b1),T['referrals']*7,verdict(wk(rd,a1,b1),T['referrals']*7),wk(rd,a0,b0)]])
r=tbl(r,['What comes back','You','What is normal'],[
 ['Moved forward (assessment or interview)',f"{fwd} of {tot} ({fwd/tot:.1%})",'About 3% of cold applications and 40% of referred ones reach an interview (Ashby, 2021 to 2024)'],
 ['Answered, of those sent 7 or more days ago',f"{olda} of {len(old)} ({olda/len(old):.0%})",'Answers take time: the median first interview comes 23 days after the first application (Huntr)'],
 ['Rejections',f"{rej} of your first goal of {state.get('rejection_goal',100)}",'Part of the volume, and most give no reason'],
 ['Sent through Easy Apply',f"{easy} of {tot} ({easy/tot:.0%})",'LinkedIn applications get a response 3.1% of the time (Huntr). Company sites and referrals are worth more of your day']])
c0=r; hist=state['history']; days=[t0-dt.timedelta(i) for i in range(13,-1,-1)]
r=tbl(r,['Day','Applications','Target','Answers received','Notes sent','Tracker tasks done'],[[f"{x:%a %b} {x.day}",wk(ad,x,x),ap,sum(1 for z,_ in rep if z==x),wk(nd,x,x),hist.get(str(x),'')] for x in days])
g.cell(r,1,'Sources'); g.cell(r,1).font=F(bold=True)
g.cell(r+1,1,url('https://www.ashbyhq.com/talent-trends-report/reports/referrals','Ashby: referrals report')); g.cell(r+2,1,url('https://huntr.co/blog/job-search-tips','Huntr: job search data'))
for i in(1,2): g.cell(r+i,1).font=F(color='1155CC',underline='single')
for c,w in zip('ABCDEF',(42,24,40,18,14,20)): g.column_dimensions[c].width=w
ex=[]; e2=1  # no optional tasks: a user who is done early opens the next day's file
lg=wb.create_sheet('Activity log')
for c,(v,w_) in enumerate(zip(['Time','Who','Workflow','What was done','Link','Minutes'],[11,10,18,90,34,9]),1):
    e=lg.cell(1,c,v); e.font=F(bold=True,color='FFFFFF'); e.fill=fill(navy); lg.column_dimensions[L(c)].width=w_
for r_ in range(2,201):
    for c in range(1,7): e=lg.cell(r_,c); e.alignment=wrap; e.font=F()
lg.freeze_panes='A2'
if day>now: wb.remove(g)  # the scoreboard comes with that day's own morning update
wb.save(out)
plan[str(day)]=[a['key'] for a in S]+sorted(mk); json.dump(plan,open(PL,'w'),indent=0)
json.dump(dict(boxes=boxes,last=last,extra_last=e2-1,chart=c0),open(os.path.splitext(out)[0]+'.layout.json','w'))
for a in S: print(a['value'],a['type'],'|',a['task'][:80],'|',a['how'][:110],'|',a['min'],a['key'][:30])
print(sum(a['min'] for a in S),'minutes;',nrec,'recruiters')
if nrec<10: print('SHORT OF RECRUITERS:',10-nrec)
print('## extra',len(ex),[a['task'][:40] for a in ex])
print(json.load(open(os.path.splitext(out)[0]+'.layout.json')),total)

def fmt_requests(l):
    q=[]; box=lambda sh,a,b:q.append({"setDataValidation":{"range":{"sheetId":sh,"startRowIndex":a,"endRowIndex":b,"startColumnIndex":0,"endColumnIndex":1},"rule":{"condition":{"type":"BOOLEAN"},"showCustomUi":True}}})
    for _,a,b in l['boxes']: box("TODAY",a,b)
    if l['extra_last']>1: box("MORE",1,l['extra_last'])
    q.append({"addConditionalFormatRule":{"index":0,"rule":{"ranges":[{"sheetId":"TODAY","startRowIndex":1,"endRowIndex":100,"startColumnIndex":1,"endColumnIndex":12}],"booleanRule":{"condition":{"type":"CUSTOM_FORMULA","values":[{"userEnteredValue":"=$A2=TRUE"}]},"format":{"textFormat":{"strikethrough":True,"foregroundColorStyle":{"rgbColor":{"red":.5,"green":.5,"blue":.5}}}}}}}})
    if day>now: q.append({"updateSpreadsheetProperties":{"properties":{"timeZone":state.get('timezone','UTC')},"fields":"timeZone"}}); return q
    c=l['chart']
    for t,col in(("On track",(.8,.92,.8)),("Behind",(.98,.85,.75))):
        q.append({"addConditionalFormatRule":{"index":0,"rule":{"ranges":[{"sheetId":"SCORE","startRowIndex":9,"endRowIndex":15,"startColumnIndex":3,"endColumnIndex":4}],"booleanRule":{"condition":{"type":"TEXT_EQ","values":[{"userEnteredValue":t}]},"format":{"backgroundColorStyle":{"rgbColor":dict(zip(("red","green","blue"),col))}}}}}})
    src=lambda k:{"sourceRange":{"sources":[{"sheetId":"SCORE","startRowIndex":c-1,"endRowIndex":c+14,"startColumnIndex":k,"endColumnIndex":k+1}]}}
    q.append({"addChart":{"chart":{"spec":{"title":"Applications a day, last 14 days","basicChart":{"chartType":"COMBO","legendPosition":"BOTTOM_LEGEND","headerCount":1,"domains":[{"domain":src(0)}],"series":[{"series":src(1),"type":"COLUMN","targetAxis":"LEFT_AXIS","colorStyle":{"rgbColor":{"red":.12,"green":.23,"blue":.37}}},{"series":src(2),"type":"LINE","targetAxis":"LEFT_AXIS","colorStyle":{"rgbColor":{"red":.9,"green":.5,"blue":.1}}}]}},"position":{"overlayPosition":{"anchorCell":{"sheetId":"SCORE","rowIndex":3,"columnIndex":7},"widthPixels":640,"heightPixels":340}}}}})
    q.append({"updateSpreadsheetProperties":{"properties":{"timeZone":state.get('timezone','UTC')},"fields":"timeZone"}})
    return q
json.dump(fmt_requests(dict(boxes=boxes,last=last,extra_last=e2-1,chart=c0)),open(os.path.splitext(out)[0]+'.requests.json','w'),separators=(',',':'))
