# Rebuild the queue from the newest exports of the master sheet and the Job Postings sheet, then look up missing texts on freehire.me
import sys,collections,subprocess,os; D='/mnt/project-files/top-100/queue/'; sys.path.insert(0,D)
import importlib.util as iu
_s=iu.spec_from_file_location('nx',D+'next.py');nx=iu.module_from_spec(_s);_s.loader.exec_module(nx)
SH=nx.sheet()
import json,re
R=lambda p:re.compile(p,re.I)
DEF=R(r"anduril|bae systems|l3harris|leidos|northrop|raytheon|rtx|lockheed|collins aero|blue origin|booz allen|boeing|\bshield\b|hadrian|general atomics|kratos|voyager|mach industries|curtiss|cesium|amentum|general dynamics|leonardo|saab|true anomaly|york space|epirus|castelion|saronic|sierra nevada|caci|saic|mercury systems|spacex|rocket lab|relativity|stoke|firefly|ursa major|millennium|red cat|overland ai|silvus|draper|mitre|parsons|peraton|mantech|sift|muon|apex space|k2 space|chaos industries|allen control|forterra|teledyne flir|textron|bell |oshkosh defense|elbit|hrl|aerovironment|stratolaunch|vast$|impulse space|varda|astranis|hermeus|umbra|picogrid|long wall|neros|viasat|jhu|johns hopkins applied|sandia|lincoln lab|jet propulsion|nasa|ge aerospace|honeywell aero|moog|parker aero|odin|galvion|echodyne|dzyne|skydio|shield ai|scientific research|cubic|v2x|kbr|serco|gdit|naval|army|air force|\bsr2\b|crane|frontgrade|ball aero|planet labs|terran|quantum-?systems|swarm aero|vannevar|second front|govini|palantir|unmanned|defen[cs]e|federal|missile")
NOS=R(r"(?!)") # the user's own list of companies to read later; kept out of the public repo
CLR=R(r"clearance|ts/sci|secret|missile|weapon|munition|warfare|c5isr|c4isr|dod\b|polygraph|us citizen|satcom|fighter")
EMB=R(r"embedded|firmware|\bbsp\b|rtos|microcontroller|yocto|device software|low.level")
IOT=R(r"\biot\b|internet of things|connected (device|product|platform)|\bedge\b|\bdevices?\b|smart home|telematics|fleet")
ROB=R(r"robot|mechatron|automation|motion control|machine control|autonom|drone|uas\b|uav|vehicle|automotive|adas|avionic|flight software")
SW=R(r"software|engineering|developer|platform|architect|cloud|systems|technical|engineer")
MGR=R(r"manager|director|head of|\bvp\b|vice president|\bmgr\b|leader|chief|cto\b|group lead")
LEAD=R(r"\blead\b|principal|staff|founding|architect|\bsr\b|senior|forward deployed|field engineer|solutions? engineer|deployment")
TPM=R(r"program manager|project manager|\btpm\b|delivery manager")
BAD=R(r"intern\b|internship|co-?op\b|new grad|graduate|junior|\bjr\b|apprentice|technician|sales|account exec|recruit|marketing|product manager|product marketing|product owner|designer|\bux\b|tax|audit|account manager|nurse|clinical|mechanical|civil|structural|rf\b|antenna|analog|asic|\brtl\b|silicon|physical design|photonic|optical|propulsion|thermal|manufacturing engineer|process engineer|quality engineer|test engineer|validation engineer|verification engineer|electrical engineer|hardware engineer|design verification|professor|postdoc|scientist|research|network engineer|site reliability|\bsre\b|devops|security engineer|data engineer|ml engineer|machine learning|deep learning|\bgnc\b|guidance|perception|slam|computer vision|planning|kernel engineer|compiler|gpu|salesforce|sap\b|servicenow|workday|oracle|guidewire|mainframe|consultant|analyst|business development|supply chain|construction|data center|facilities|hris|game|unreal|ios\b|android|front.?end|full.?stack|back.?end|java\b|controls engineer|plc\b|supervisor|technolog(y|ist) risk|bank|payments|actuar|legal|reliability|supplier|procure|cost|policy")
ENTRY=R(r"\b(i|1)\b(?!.*\b(ii|iii|iv)\b)|entry|associate engineer|early career|trainee")
A=[r for n,r in SH.values()]
U=[r for r in A if r[1]=='Unscored' and not str(r[12] or '').startswith('Duplicate of')]
JR=R(r"intern\b|internship|co-?op\b|new grad|graduate|junior|\bjr\b|apprentice|technician|trainee|early career|entry.level")
# titles that name another discipline
OTHER=R(r"\bsales\b|account (exec|manager)|recruit|marketing|e-?commerce|product (manager|marketing|owner|design|management|lead|membership)|designer|\bux\b|\btax\b|audit|nurse|clinical|\bmechanical|\bcivil\b|structural|\bchemical|\brf\b|antenna|analog|\basic\b|\brtl\b|silicon|physical design|photonic|optical|propulsion|thermal|manufacturing engineer|process (engineer|manager)|quality (engineer|manager|director)|professor|postdoc|scientist|researcher|research (engineer|&)|network (engineer|architect|manager)|site reliability|\bsre\b|devops|dev ?sec|security|cyber|data (engineer|scien|analytics|platform|architect|cent|system|governance|management)|analytics|machine learning|\bml\b|\bmlops|deep learning|\bllm|\bgnc\b|guidance|perception|\bslam\b|computer vision|motion planning|compiler|salesforce|\bsap\b|servicenow|workday|oracle|guidewire|mainframe|dynamics 365|\berp\b|\bcrm\b|analyst|business (development|intelligence)|supply chain|construction|facilities|\bhris\b|\bhr\b|gam(e|ing|eplay)|unreal|\bios\b|android|front.?end|full.?stack|back.?end|\bjava\b|\.net\b|php|react|payments?|\bbank|risk|actuar|legal|supplier|procure|policy|equity|derivative|trading|insurance|wealth|treasury|lending|mortgage|credit|merchant|monetiz|\bads?\b|advertis|customer success|customer support|information technology|\bit\b|infrastructure|cloud (ops|operations|engineer|architect)|database|storage|kubernetes|web (dev|engineer)|\bai\b|genai|generative|restaurant|retail|real estate|\bnews\b|content|electrical engineering|power systems|substation|building|architectural|hvac design|transportation|water|process control|\bgpu\b|cpu|soc (arch|design)|design verification")
# the user's own target titles (search-strategy.md) are read even when they name another field, unless it is plainly another job
TARGET=R(r"forward.deployed|founding|engineering (manager|lead|leader|director)|(manager|director|head|vp|vice president|chief)\b.{0,25}(software|engineering|firmware|robotics|iot)|(software|firmware|robotics|iot|platform)\b.{0,20}(manager|director|head|lead)\b|solutions? architect|technical program manager|\btpm\b|tech(nical)? lead")
HARD=R(r"\bsales|account (exec|manager)|recruit|marketing|\btax\b|audit|actuar|nurse|clinical|mechanical|\bcivil|structural|chemical|\brf\b|antenna|analog|\basic\b|\brtl\b|silicon|photonic|optical|propulsion|thermal|manufactur|quality|professor|scientist|supply chain|construction|facilities|\bsap\b|s/4hana|servicenow|workday|oracle|guidewire|mainframe|dynamics 365|salesforce|\berp\b|\bcrm\b|electrical|power systems|substation|building|hvac|water|high voltage|battery|real estate|intern\b|legal|procure|product (manager|marketing|management)|data cent|design|\bcpu|\bsoc\b|gpu|transportation|architectural|insurance")
def cls(t):
  t=re.sub(r'embarqu\w*','embedded',t,flags=re.I)
  if re.search('robot|autonom|embedded',t,re.I): t=re.sub(r'\b(gen)?ai\b','',t,flags=re.I)
  emb,iot,rob=EMB.search(t),IOT.search(t),ROB.search(t); m,l,p=MGR.search(t),LEAD.search(t),TPM.search(t)
  if JR.search(t): return 0,''
  if emb: return (90 if m or p else 86 if l else 78),'embedded'
  hw=re.search(r'c\+\+|hardware|linux|sensor|electronic|medical device|instrument|real.?time|control(s| system)|mechatronic|avionic|flight software|r&d',t,re.I)
  if OTHER.search(t): return (40,'target title') if TARGET.search(t) and not HARD.search(t) else (0,'')
  sw=re.search(r'software|engineer|develop|technical|technology|architect|program|platform|system|r&d|cto',t,re.I)
  if iot or rob or hw: return (74 if m or p else 70 if l else 60),'device/robotics'
  if (m) and re.search(r'software|engineering|r&d|technology|\bcto\b|development|technical',t,re.I): return 56,'leadership'
  if p: return 50,'program'
  if re.search(r'solutions? architect|founding|forward deployed|solutions? engineer|field engineer',t,re.I): return 48,'architect/founding'
  if l and re.search(r'software|systems? (engineer|architect)|engineering lead|tech(nical)? lead|lead engineer|principal engineer|staff engineer|technical staff|architect',t,re.I): return 44,'senior software'
  return 0,''
Q=[];skip=[];seen={}
norm=lambda s:re.sub(r'\W+',' ',str(s or '').lower()).strip()
for r in A:
  if r[1]!='Unscored': seen[(norm(r[3]),norm(r[7]),norm(r[8]))]=str(r[17])
for r in U:
  j=re.sub(r'\.0$','',str(r[17])); s,g=cls(r[3] or ''); why=''
  c=re.sub(r'\.0$','',str(r[7] or '')); loc=str(r[8] or '')
  if not re.search(r'united states|canada|, [A-Z]{2}\b',loc) and re.search(r'mexico|méxico|puebla|querétaro|remote work \| ref|india\b|brazil|argentina|\buk\b|united kingdom|japan|\bsydney|singapore|germany|france\b|uae\b|switzerland|spain\b|ireland|south korea|denmark|stockholm|zurich|costa rica|el salvador|guatemala|\bcmx\b|israel|china\b|taiwan|philippines|poland|netherlands',loc+' '+(r[3] or ''),re.I): s=0;why='outside US/Canada'
  k=(norm(r[3]),norm(c),norm(loc))
  if s and k in seen: why='same posting as '+seen[k]; s=0
  if s: seen[k]=j
  lo=(8 if (DEF.search(c) or CLR.search(r[3])) else 4 if NOS.search(c) else 0)
  d=dict(id=j,title=r[3],co=c,loc=loc,posted=str(r[10] or '')[:10],link=r[4],prio=s-lo if s else 0,group=g,note='defense or clearance likely' if lo==8 else 'no sponsorship on record' if lo==4 else '',state='todo')
  if s: Q.append(d)
  else: d['state']='skip'; d['why']=why or 'title is not a match'; skip.append(d)
Q.sort(key=lambda d:(-d['prio'],d['posted']and -int(d['posted'].replace('-','')) or 0))
json.dump(Q,open(D+'queue.json','w')); json.dump(skip,open(D+'skipped.json','w'))

subprocess.run([sys.executable,'-I',D+'postings_add.py']) # the sheet is too large to export since 2026-12-30
f=None; li=json.load(open(D+'li.json'))
if f:
  import openpyxl
  it=openpyxl.load_workbook(f,data_only=True,read_only=True)['Postings'].iter_rows(values_only=True); h=list(next(it))
  for r in it:
    x=dict(zip(h,r))
    if x.get('Job ID') and len(str(x.get('Description') or ''))>400: li[re.sub(r'\.0$','',str(x['Job ID']))]=str(x['Description']).replace(' ¶ ','\n').replace('¶','\n')+'\n'+str(x.get('Work authorization lines') or '').replace('None','')
if f: json.dump(li,open(D+'li.json','w'))
print('queue',len(Q),'skipped by title',len(skip),'saved LinkedIn texts',len(li),flush=True)
subprocess.run([sys.executable,'-I',D+'fh.py','9999'])
T=nx.texts(); import csv
left=sorted([d for d in Q if d['id'] not in T and d['id'].isdigit()],key=lambda d:(d['note'].startswith('defense'),nx.group(d,''),nx.tier(d,str(SH[d['id']][1][14]),''),-d['prio']))
with open('/mnt/project-files/top-100/linkedin-next.csv','w',newline='') as o:
  w=csv.writer(o); w.writerow(['Job ID','Title','Company','Location','Job link'])
  # scored jobs whose posting was never saved are read first (the user, 2026-12-30)
  try: [w.writerow(x) for x in csv.reader(open('/mnt/project-files/top-100/recheck/linkedin-first.csv')) if x and x[0] not in li]
  except FileNotFoundError: pass
  [w.writerow([d['id'],d['title'],d['co'],d['loc'],d['link']]) for d in left]
print('with text',len(Q)-len(left),'still without text',len(left))
