# show.py <batch file> <row> ... : the scored job's posting excerpt, to check a high score
import re,sys
t=open(sys.argv[1]).read()
for r in sys.argv[2:]:
  m=re.search(r'## r'+r+r' .*?(?=\n## r|\Z)',t,re.S)
  if not m: print(r,'?'); continue
  m=m.group(0); k=m.find('NEEDS:'); print(m.split('\n')[0][:120],'\n ',[l for l in m.split('\n')[1:3] if 'BLOCK' in l or 'SPONS' in l],'\n ',m[k:k+900] if k>0 else m[:1300])
