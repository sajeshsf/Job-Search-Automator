# rnext.py N [K] : next N scored jobs to score again (outside runs, or scored without a posting), best total first, split in K files /tmp/r1.txt.. ; done ids in done.json
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,json,re,os,glob; sys.path.insert(0,CODE+'/top-100/queue')
import next as nx, lib
B=HOME+'/top-100/recheck/'; J=lambda f,z:json.load(open(B+f)) if os.path.exists(B+f) else z
def texts():
  T=lib.texts() # saved texts (li.json = Job Postings) first
  X=J('found.json',{}); 
  for k,v in X.items(): T.setdefault(k,(v['d'],v['url'],v.get('loc') or '',v['t'],v['lk']))
  return T
if __name__=='__main__':
  N=int(sys.argv[1]);K=int(sys.argv[2]) if len(sys.argv)>2 else 1
  S=nx.sheet();T=texts();D=set(J('done.json',[]));O=J('sets.json',{});out=set(O['order'])
  todo=[k for k in O['order'] if k not in D and k in S and k in T and (S[k][1][1] in('New','Resume ready') or k in O['wrong_db'] and S[k][1][1]=='Dealbreaker')]
  todo.sort(key=lambda k:-(S[k][1][2] or 0))
  sig=lambda co,ti,t:(nx.nz(co),re.sub(r'\W+','',str(ti).lower()),re.sub(r'\W+','',t.lower())[300:1500])
  done={}
  for i,(n,r) in S.items():
    if i in T and (i not in out or i in D) and r[1] in('New','Resume ready','Dealbreaker','Applied') and r[18]=='Deep' and isinstance(r[34],(int,float)): done.setdefault(sig(r[7],r[3],T[i][0]),(n,r))
  R=todo[:N]; L=[]
  for k in R:
    n,r=S[k]; d=dict(id=k,title=str(r[3]),co=str(r[7]),loc=str(r[8] or '')); t,u,l,tt,lk=T[k]; b,y=lib.blocks(t); ct=lib.cond(t)
    x=f"\n## r{n} {d['title'][:80]} | {d['co'][:28]} | {d['loc'][:24]}"+(f" (posting says {l[:40]})" if lk<1 else '')+'\n'
    x+='  STATUS NOW: '+{'New':'Pending','Resume ready':'Resume-Ready','Dealbreaker':'Deal-breaker'}[r[1]]+'\n'
    v=nx.points(d,'')
    if v: x+=f'  AA: {v}\n'
    w=done.get(sig(d['co'],d['title'],t))
    if w: x+=f"  SAME POSTING as row {w[0]} ({w[1][8]}): AK {w[1][34]:.0f}, E {'Deal-breaker' if w[1][1]=='Dealbreaker' else 'Pending'}, L: {w[1][11]} | M: {w[1][12]} | N: {w[1][13]}\n"; L.append((sig(d['co'],d['title'],t),x)); continue
    m=nx.remote(t,d['loc'])
    if m: x+=f'  REMOTE? {m}\n'
    if y: x+=f'  SPONSORS? {y[0]}\n'
    if b: i=ct.find('NEEDS:'); x+='  BLOCK: '+' || '.join(b)+'\n  '+(ct[i:i+420] if i>=0 else ct[:420])+'\n'
    else: x+=ct+'\n'
    L.append((sig(d['co'],d['title'],t),x))
  L.sort(key=lambda z:z[0][0:2]) # copies of one posting land in the same file
  z=-(-len(L)//K)
  for i in range(K): open(f'/tmp/r{i+1}.txt','w').write(''.join(x for _,x in L[i*z:(i+1)*z]))
  json.dump({k:[S[k][1][34],S[k][1][2],S[k][1][1]] for k in R},open(B+'last.json','w'))
  print('left',len(todo),'in batch',len(R),'open without text',sum(1 for k in O['order'] if k not in D and k in S and k not in T and S[k][1][1] in('New','Resume ready')))
