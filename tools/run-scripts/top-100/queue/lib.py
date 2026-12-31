import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import json,re,os,html
P=HOME+'/top-100/queue/'
J=lambda f,z=None:json.load(open(P+f)) if os.path.exists(P+f) else ({} if z is None else z)
KEY=re.compile(r"already have (?:\w+ ){0,3}authoriz|sponsor|visa|citizen|\bus persons?\b|clearance|ts/sci|itar\b|green card|lawfully admitted|permanent resident",re.I)
BL=re.compile(r"ineligible for.{0,40}sponsor|already have (?:\w+ ){0,3}authoriz|\b(?:not|unable|cannot|can't|won't|isn't|no|without)\b.{0,70}(?:sponsor|visa)|sponsorship.{0,40}(?:not (?:available|offered|provided|eligible|be)|unavailable|is not)|\bus citizen(?!s and)|\bus persons?\b|(?:active|current|obtain|maintain|eligib\w+ for|hold|require).{0,60}(?:clearance|ts/sci)|(?:secret|ts/sci).{0,20}clearance|clearance.{0,20}required|\bitar\b|green card (?:holders?|or)|lawfully admitted",re.I)
YES=re.compile(r"(?:do|will|we|can|able to|offer|provide|may|eligible for).{0,25}(?:sponsor\w*.{0,20}(?:visa|h-?1b|work)|(?:visa|immigration|h-?1b).{0,15}sponsorship)|sponsorship (?:is |may be )?available|immigration sponsorship\?: yes",re.I)
FP=re.compile(r"regardless(?! of expir)|equal opportunit|without regard|discriminat|protected|citizenship status|all qualified|e-?verify",re.I)
MUST=re.compile(r"(?:must|required to|(?<!may )need to) (?:be|qualify as|have|hold)(?! able)[^.;\n]{0,45}\bUS ?(?:citizen|person)|applicants? must be (?:a )?US citizen",re.I)
def blocks(t):
  b,y=blocks0(t); u=re.sub(r"\bu\.\s?s\.?(?=[\s,)])","US",t,flags=re.I)
  for m in MUST.finditer(u): # FP words such as 'protected individual' used to hide these
    if not b and not re.search(r'export (?:licen|authori)',u[m.start():m.end()+330],re.I): b=[re.sub(r'\s+',' ',u[max(0,m.start()-60):m.end()+230])]
  return b,y
def blocks0(t):
  if not KEY.search(re.sub(r"\bu\.\s?s\.?(?=[\s,)])","US",t,flags=re.I)): return [],[]
  t=re.sub(r"\bu\.\s?s\.?(?=[\s,)])","US",t.replace("\u2019","'"),flags=re.I); b=[];y=[]
  for c in re.split(r"(?<=[a-z)])\.\s|[\n;]",t):
    if not KEY.search(c) or FP.search(c): continue
    m=BL.search(c)
    if m: b.append(c[max(0,m.start()-60):m.start()+170].strip(" -*"))
    elif YES.search(c): y.append(c.strip(" -*")[:160])
  return list(dict.fromkeys(b))[:3],list(dict.fromkeys(y))[:2]
REQ=re.compile(r"(qualif|requirement|what you.ll need|you have\b|you bring|must.have|experience (you|and skills)|skills|who you are|looking for|need to succeed|about you\b|basic|preferred|education|nice to have|bonus|minimum|what we.re|your background|you.ll have)",re.I)
DO=re.compile(r"(responsib|what you.ll do|you will\b|duties|the role|role overview|the opportunity|job description|about the job|summary|essential func|impact|day.to.day)",re.I)
END=re.compile(r"(benefit|perks|compensation|salary|pay range|pay transparency|equal (opp|emp)|what we offer|why (join|work)|about (us|the company|the team)|eeo|privacy|accommodation|our (values|culture)|disclaimer|working conditions|physical|we offer|how to apply|additional information)",re.I)
def cond(t,m=2300):
  L=[re.sub(r'\s+',' ',l).strip(' -*•·') for l in t.split('\n')]; L=[l for l in L if len(l)>2]
  A={'d':[],'q':[],'x':[]}; s='x'
  for l in L:
    if len(l)<75 or l.isupper():
      if END.search(l): s='e'; continue
      if REQ.search(l): s='q'; 
      elif DO.search(l): s='d'; continue
    if s=='e': continue
    A[s].append(l[:260])
  q=' / '.join(A['q']); d=' / '.join(A['d'] or A['x'])
  if len(q)<250: q=' / '.join(x for x in L if re.search(r"years|experience|degree|proficien|knowledge|skill|familiar|ability",x,re.I) and len(x)<420)
  if len(q)<150: return 'WHOLE TEXT: '+' / '.join(L)[:3200]
  q=q[:int(m*.72)]; return d[:max(m-len(q),int(m*.28))]+'\n  NEEDS: '+q
def same(a,b):
  import difflib
  n=lambda s:re.sub(r'[^a-z0-9+]+',' ',s.lower().replace('sr.','senior').replace('sr ','senior ')).strip()
  if '(' in a or '(' in b or ' - ' in a or ' - ' in b: return difflib.SequenceMatcher(None,n(a),n(b)).ratio()>=.86
  return True
FOREIGN=re.compile(r'Bengaluru|Hungary|Sweden|Israel|Spain|France|Portugal|Netherlands|Japan|Taiwan|China|Emirates|Bangalore|Hyderabad|Pune|Gurugram|Chennai|India$|United Kingdom|, UK$|, GB$|^London$|^UK$|Pakistan|Malaysia|Poland|, it$|, RO,|, IN,|Sydney|Australia|Singapore|Dublin|Ireland|Germany|Mexico|Brazil')
PROF=json.load(open(HOME+'/profile.json')) if os.path.exists(HOME+'/profile.json') else {} # the user's own choices, see profile.example.json
GEN=set('senior sr staff principal lead leader software engineer engineering engineers manager director developer development technical program project architect ii iii iv i 1 2 3 4 of and the head team systems system solutions product vice president tpm member'.split())|set(PROF.get('field_words',[]))
def generic(t): return not [w for w in re.findall(r'[a-z0-9+#]+',t.lower()) if w not in GEN]
NEAR=re.compile(r'\b(US|USA|U\.S\.|United States|Canada|CAN|Ontario|Quebec|British Columbia|Alberta|Manitoba|Nova Scotia|Remote|Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|Carolina|Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|Tennessee|Texas|Utah|Vermont|Virginia|Washington|Wisconsin|Wyoming|San Francisco|Seattle|Boston|Chicago|Austin|SF|NYC|Bay Area|Silicon Valley|A[LKZR]|C[AOT]|D[EC]|FL|GA|HI|I[DLA]|K[SY]|LA|M[EDAINSOT]|N[EVHJMYCD]|O[HKR]|PA|RI|S[CD]|T[NX]|UT|V[TA]|W[AVIY]|ON|QC|BC|AB|MB|NS|SK)\b')
ST=dict(CA='California',NY='New York',TX='Texas',MA='Massachusetts',WA='Washington',CO='Colorado',MI='Michigan',OH='Ohio',IL='Illinois',PA='Pennsylvania',GA='Georgia',FL='Florida',NC='North Carolina',VA='Virginia',MD='Maryland',MN='Minnesota',WI='Wisconsin',AZ='Arizona',NJ='New Jersey',CT='Connecticut',OR='Oregon',UT='Utah',KS='Kansas',MO='Missouri',TN='Tennessee',IN='Indiana',ON='Ontario',QC='Quebec',BC='British Columbia',AB='Alberta',NH='New Hampshire',AL='Alabama',KY='Kentucky',NV='Nevada',SC='South Carolina',IA='Iowa',LA='Louisiana')
def states(l):
  l=l.replace('San Francisco Bay','CA').replace('Greater Boston','MA').replace('Greater Seattle','WA').replace('Denver Metro','CO').replace('Los Angeles','CA').replace('Pittsburgh','PA').replace('Toronto','ON').replace('Québec','QC').replace('Montr','QC ')
  o=set(re.findall(r'\b[A-Z]{2}\b',l))&set(ST); return o|{a for a,b in ST.items() if b in l}
def wrongplace(v,title,want=''):
  l=v.get('loc') or ''
  if FOREIGN.search(l): return True
  if v['lk']>=1: return bool(l) and not NEAR.search(l) and v['lk']==1
  a,b=states(want),states(l)
  ca=lambda w:bool(re.search(r'Canada|, CA$(?<=ON, CA)|Ontario|Quebec|Québec|British Columbia|Alberta',w)); us=lambda w:bool(re.search(r'USA|United States',w) or states(w)-{'ON','QC','BC','AB'})
  if v['lk']<1 and (ca(want) and us(l) and not ca(l) or us(want) and ca(l) and not us(l)): return True
  if re.search(r'\bjobot|cybercoders|motion recruitment|insight global',str(v.get('url'))+str(v.get('c')),re.I) and v['lk']<1 and not(a and b and a&b and not generic(title)): return True
  if a and b and a&b or re.fullmatch(r'\W*(US|USA|United States|Canada)?\W*',l): return False
  return generic(title) or not NEAR.search(l)
def texts():
  T={k:(v,'','','',2) for k,v in J('added.json').items()};QL={d['id']:d for d in J('queue.json',[])};QT={k:d['title'] for k,d in QL.items()}
  for h in J('hits3.json',[]):
    if h['locok'] and h['ratio']>=.93 and 'Hungary' not in str(h['p']['loc']) and not FOREIGN.search(str(h['p']['loc'])): T[h['id']]=(re.sub(r'\n\s*\n+','\n',html.unescape(re.sub('<[^>]+>','',re.sub(r'<(li|br|/p|/h\d|/div)[^>]*>','\n',html.unescape(h['p']['d']))))),h['p']['url'],h['p']['loc'],h['p']['t'],2)
  for k,v in J('fh.json').items():
    if k in T or k not in QT or not v.get('d') or not same(v['t'],QT[k]) or len(v['d'])<500 or v['tr']<.93: continue
    if wrongplace(v,QT[k],QL[k]['loc']): continue
    if v['lk']>=1 or v['tr']==1: T[k]=(v['d'],v['url'],v.get('loc') or '',v['t'],v['lk'])
  for k,v in J('boards.json').items():
    if k not in T and k in QT and not wrongplace(v,QT[k],QL[k]['loc']): T[k]=(v['d'],v['url'],v['loc'],v['t'],v['lk'])
  for k,v in J('li.json').items(): T[k]=(v,'','','',2)
  return T
