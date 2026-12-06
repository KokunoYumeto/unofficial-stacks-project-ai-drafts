import re,ast,zipfile,gzip,json,math,sys
from pathlib import Path
from collections import defaultdict,Counter
from fractions import Fraction as F
z=zipfile.ZipFile(sys.argv[1]);cp=zipfile.ZipFile(sys.argv[2])
ds={r['D'] for l in gzip.GzipFile(fileobj=cp.open('audits/selmer/SER_SELMER_OGG_quartic_height200_classification.jsonl.gz')) if (r:=json.loads(l))['rank_bounds']==[1,2]}
# All of the printed V arrays contain numeric literal fractions in nested brackets, so parse at the record boundary.
ps=defaultdict(set);nm=[]
for n in z.namelist():
 if '/records/quartic_height200_rank_scan' not in n or not n.endswith('.gp'):continue
 nm.append(n);d=z.read(n).decode().splitlines()[2]
 for dd,ch in re.findall(r'\[(-?\d+),\[(.*?)\]\](?=,\[-?\d+,\[|\];)',d):
  a=int(dd)
  if a not in ds:continue
  for x,y in re.findall(r'\[(-?\d+(?:/\d+)?),(-?\d+(?:/\d+)?)\]',ch):
   x,y=F(x),F(y);assert y*y==x**3-a*x;ps[a].add((x,y))
assert set(ps)==ds
def orbit(P,d):
 x,y=P
 # [-1] and translation by (0,0), the universal two-torsion, give these four representatives.
 return {(x,y),(x,-y),(-d/x,d*y/(x*x)),(-d/x,-d*y/(x*x))}
def equivalence(arr,d):
 rem=set(arr);k=0
 while rem:
  Q=rem.pop();rem-=orbit(Q,d);k+=1
 return k
freq=Counter(equivalence(v,d) for d,v in ps.items())
print('models',len(ps),'points',sum(len(v) for v in ps.values()),'orbits_mod_sign_and_torsion',freq)
for d,v in sorted(ps.items()):
 if equivalence(v,d)>1:print(d,[(str(x),str(y)) for x,y in v])
out=dict(models=len(ps),distinct_seed_points=sum(map(len,ps.values())),orbits_per_model=freq,files=nm)
Path(__file__).with_name('quartic-seeds.json').write_text(json.dumps(out,indent=2))
