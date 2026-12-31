import os; CODE=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HOME=os.environ.get('JSA_HOME',CODE) # code here, the user's own data in JSA_HOME
import sys;sys.path[:0]=[CODE+'/top-100/queue',CODE+'/top-100/recheck']
import next as nx,rnext as rr,lib,re
S=nx.sheet();T=rr.texts()
P=re.compile(r'[^.\n]{0,160}(unrestricted (?:u\.?s\.? )?(?:work )?authoriz|sponsorship[^.\n]{0,60}(?:exclusively|only) for|roles? below[^.\n]{0,60}level|without (?:the )?(?:need|requirement) (?:for|of)[^.\n]{0,40}sponsor|(?:not|unable to|cannot|won.t|do(?:es)? not)\W+(?:\w+\W+){0,6}sponsor|sponsorship (?:is|will) not|no (?:visa )?sponsorship|not (?:eligible|available) for[^.\n]{0,40}sponsor)[^.\n]{0,200}',re.I)
for i,(n,r) in S.items():
  if i in T and r[1] in('New','Resume ready') :
    t=T[i][0]
    if lib.blocks(t)[0]: continue
    m=P.search(t)
    if m: print(n,i,r[2],r[34],r[7],'|',r[3][:45],'|',re.sub(r'\s+',' ',m[0])[:330])
