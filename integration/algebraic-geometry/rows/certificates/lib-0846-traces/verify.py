"""Reconstruct the signed cohort and every integral endpoint, then verify an independent recount.
Run 'python verify.py edges' to emit rank-free C++ input, or 'python verify.py' to compare all cells
and print the original-rank-conditioned exact statistic. Only the rank partition is imported.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys,math
p=Path(__file__).resolve().parent
part=json.loads((p/'original-rank-partition.json').read_text())
ranks={d:r for r in (0,2) for d in part[f'rank{r}_D']}
ds=[]
for d in range(-1400,1401):
 if 700<=abs(d)<=1400 and all(d%(v*v) for v in range(2,math.isqrt(abs(d))+1)):
  root=(1 if d<0 else -1)*(-1 if d%16 in (1,3,11,13) else 1)
  if root==1:ds.append(d)
assert set(ds)==set(ranks) and len(ds)==425
def edges(d):
 n=(32 if d%4==1 else 64)*d*d
 es=[]
 for j in range(64):
  mult=1<<max(54-j,0);threshold=n**6*(1<<max(j-54,0))
  l,h=0,4*n
  while l<h:
   m=(l+h)//2
   if m**6*mult>=threshold:h=m
   else:l=m+1
  assert (l-1)**6*mult<threshold<=l**6*mult
  es.append(l)
 return [d,n,*es]
if sys.argv[1:]==['edges']:
 print(425,63)
 for d in ds: print(*edges(d))
 sys.exit()
receipt=json.loads((p/'original-counts.json').read_text()); archived={r['D']:r for r in receipt['curves']}
cells={}
for ln in (p/'recount.txt').read_text().splitlines():
 a=list(map(int,ln.split())); d,n=a[:2];s=a[2::2];c=a[3::2]
 assert edges(d)[1]==n and archived[d]['S']==s and archived[d]['C']==c and len(s)==63
 cells[d]=(s,c)
assert cells.keys()==ranks.keys()
def group(r,left,right):
 q=[(sum(cells[d][0][left:right]),sum(cells[d][1][left:right])) for d in ds if ranks[d]==r]
 den=sum(c for _,c in q); mean=F(sum(s for s,_ in q),den)
 variance=sum((s-mean*c)**2 for s,c in q)/den**2
 return mean,variance
total=F(0);mass=F(0)
for j in range(0,63,6):
 a,va=group(2,j,min(j+6,63));b,vb=group(0,j,min(j+6,63))
 total+=(a-b)/(va+vb);mass+=1/(va+vb)
fit=total/mass;assert F('-5.364179987410')<fit<F('-5.364179987409')
print(json.dumps({'curve_prime_pairs':sum(sum(c) for s,c in cells.values()),'matched_integer_cells':2*63*len(ds),'integer_bin_edges':64*len(ds),'rank0':sum(r==0 for r in ranks.values()),'rank2':sum(r==2 for r in ranks.values()),'numerator':str(fit.numerator),'denominator':str(fit.denominator),'approximation':float(fit)},indent=2))
