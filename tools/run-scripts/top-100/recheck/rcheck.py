# rcheck.py : check the last batch against a fresh export, add good rows to done.json
import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys,json,re; sys.path.insert(0,CODE+'/top-100/recheck'); sys.path.insert(0,CODE+'/top-100/queue')
import rnext as R, next as nx, lib, statistics as st
S=nx.sheet();T=R.texts();L=R.J('last.json',{});D=R.J('done.json',[]);bad=[];ok=[];dl=[];O=R.J('sets.json',{})
for k,(ai,tot,stt) in L.items():
  if k not in S: bad.append((k,'row gone')); continue
  n,r=S[k]; g=str(r[12] or ''); b=lib.blocks(T[k][0])[0]
  if not isinstance(r[34],(int,float)) or not isinstance(r[2],(int,float)): bad.append((n,k,r[3],'no score',r[34],r[2])); continue
  if (r[1]=='Dealbreaker')!=g.startswith('Dealbreaker'): bad.append((n,k,r[3],r[1],'status and gaps differ',g[:60])); continue
  if r[1]=='Dealbreaker' and r[34]>40: bad.append((n,k,r[3],'dealbreaker above 40')); continue
  ok.append(k); dl.append(r[34]-(ai or 0))
  if r[1]!=stt: print('STATUS',n,stt,'->',r[1],r[3][:50],'|',r[7],'|',g[:110])
  if r[1]!='Dealbreaker' and b: print('BLOCK LINE, open',n,r[3][:45],'|',b[0][:200])
  if r[2]>=57 or r[34]>=66: print('HIGH',n,k,'total',tot,'->',r[2],'fit',ai,'->',r[34],r[1],r[3][:55],'|',r[7],'|',g[:120],'|',r[24])
  if r[34]-(ai or 0)>=10: print('UP',n,ai,'->',r[34],r[3][:50],'|',r[7])
same=sum(x==0 for x in dl)
json.dump(D+[k for k in ok if k not in D],open(R.B+'done.json','w'))
print('ok',len(ok),'of',len(L),'mean change',round(st.mean(dl),1) if dl else 0,'unchanged',same,'done',len(set(D)|set(ok)),'of',len(O['order']),'problems',len(bad)); [print('  ',x) for x in bad]
