"""Run from any directory with cypari on PYTHONPATH. Recompute the finite tables from the TeX and recovered cover coefficients."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
from itertools import combinations,combinations_with_replacement
from collections import Counter,defaultdict
import json,re,sys
from cypari import pari as gp
gp.allocatemem(64000000,256000000,silent=True)
here=Path(__file__).resolve().parent
tex=next((here.parents[2]/'units/sources/lib-0847').glob('*.tex')).read_text()
polys=json.load(open(here/'original-cover-equations.json'))
hcp=json.load(open(here/'original-class-polynomials.json'))
inputs=json.load(open(here/'original-cm-eliminations.json'))
def square(n):
 n=Q(n)
 return n>=0 and isqrt(n.numerator)**2==n.numerator and isqrt(n.denominator)**2==n.denominator
for d,L in hcp.items():assert gp(f'polclass({d})==({L})')==1
P={z['p']:[int(s) for s in z['F_coefficients']] for z in polys}
for z in polys:
 f=z['F'];g=z['genus'];assert gp(f'poldegree({f})')==2*g+2 and gp(f'pollead({f})')==1 and gp(f'issquarefree({f})')==1
 # The printed equation is parsed independently of the original arithmetic JSON.
 eq=re.search(r'F_\{'+str(z['p'])+r'\}\(t\)&=(.*?)\\end\{split\}',tex,re.S)[1]
 eq=eq.replace('\\','').replace('&','').replace('\n','').replace(' ','').replace('^{','^').replace('}','').replace('t','x')
 eq=re.sub(r'(\d)x',r'\1*x',eq)
 assert gp(f'({eq})==({f})')==1
def eval_curve(p,t):
 v=Q(0);t=Q(t)
 for c in P[p][::-1]:v=v*t+c
 return v
# Reconstruct every admissible pair of endpoint singular moduli.
one={int(d):-int(gp(f'polcoef({h},0)')) for d,h in hcp.items() if int(gp(f'poldegree({h})'))==1}
two={int(d):(-int(gp(f'polcoef({h},1)')),int(gp(f'polcoef({h},0)'))) for d,h in hcp.items() if int(gp(f'poldegree({h})'))==2}
cases={(a+b,a*b) for a,b in combinations_with_replacement(one.values(),2)}|set(two.values())
assert len(cases)==120
C=defaultdict(set); grouped=defaultdict(dict)
for r in inputs:grouped[r['p']][(int(r['sum']),int(r['product']))]=r
for z in polys:
 p=z['p'];A=z['A'];B=z['B'];assert set(grouped[p])==cases
 gp(f'A=({A});B=({B})')
 for (s,k),r in grouped[p].items():
  G=gp(f'G=gcd(A-({s}),B-({k}));G/pollead(G)')
  assert gp(f'({G})==({r["gcd"]})')==1
  fs=gp(f'factor({G})');roots={int(-f.polcoef(0)/f.polcoef(1)) for f in fs[0] if f.poldegree()==1}
  assert roots==set(map(int,r['rational_roots']))
  C[p]|=roots
cm={}
for m in re.finditer(r'^(\d+) & \$(-?\d+)\$ & \$(-?\d+(?:,-?\d+)?)\$ & \$(.*?)\$\\\\',tex,re.M):
 p,t,ds,d=m.groups();p=int(p);t=int(t);d=None if 'mathrm' in d else int(d);v=eval_curve(p,t)
 assert v==0 if d is None else (v and square(v/d))
 cm[p,t]=d
assert set(cm)=={(p,t) for p,roots in C.items() for t in roots}
pairs=[]
for p,roots in sorted(C.items()):
 for t,u in combinations(sorted(roots),2):
  F=gp(f'factor({u-t})');fac=[(int(q),int(e)) for q,e in zip(F[0],F[1])];value=1
  for q,e in fac:assert gp(f'isprime({q})')==1;value*=q**e
  assert value==u-t;pairs.append((p,t,u,fac))
def numbers(ln):return [Q(x) for x in re.findall(r'\$(-?\d+(?:/\d+)?)\$',ln.replace(r'\allowbreak{}',''))]
def extract_table(label):
 pos=tex.index(label)
 return tex[pos:tex.index(r'\end{longtable}',pos)].splitlines()
def points(table,group,level):
 out=[]
 for ln in table:
  a=numbers(ln)
  for n in range(0,len(a),group):
   row=a[n:n+group]
   if len(row)!=group:continue
   if level:p=level;d,t=row
   else:p,d,t=row
   val=eval_curve(int(p),t)/d;assert square(val) and val>0,(p,d,t,val)
   out.append([int(p),int(d),str(t),str(Q(isqrt(val.numerator),isqrt(val.denominator)))])
 return out
low=points(extract_table(r'\label{tab-ogg-17-points}'),2,17)
high=points(extract_table(r'\begin{longtable}{rrl@{\qquad}rrl}'),3,None)
assert len(low)==len({r[1] for r in low})==122
assert len(high)==len({tuple(r[:2]) for r in high})==62
basis=[];base={11:'[0,-1,1,-10,-20]',17:'[1,-1,1,-1,-14]',19:'[0,1,1,-9,-15]'}
for p,E in base.items():
 lines=extract_table(r'\subsection*{Level $'+str(p)+'$}')
 for ln in lines:
  m=re.match(r'^(-?\d+) & (.*?)\\\\',ln)
  if not m:continue
  d=int(m[1]);gp(f'e=ellminimalmodel(elltwist(ellinit({E}),{d}))')
  xs=m[2].replace(r'\allowbreak{}','').split(r'\enspace$\diamond$\enspace ')
  for x in xs:
   x=x.strip();assert re.fullmatch(r'-?\d+(?:/\d+)?',x)
   ys=gp(f'ellordinate(e,{x})');assert len(ys)==2 and gp(f'ellisoncurve(e,[{x},{ys[0]}])')==1
   basis.append([p,d,x,str(ys[0])])
assert len(basis)==2384 and len({tuple(v[:2]) for v in basis})==2104
for name,data in [('coordinate-differences',pairs),('rational-witnesses',low+high),('elliptic-points',basis)]:
 (here/(name+'.json')).write_text(json.dumps(data,separators=(',',':'))+'\n')
receipt=dict(PARI=str(gp('version()')),class_polynomials=len(hcp),rational_eliminations=len(inputs),CM_parameters=len(cm),differences=len(pairs),level17_witnesses=len(low),higher_witnesses=len(high),elliptic_points=len(basis),elliptic_positive_rank_groups=len({tuple(v[:2]) for v in basis}))
print(json.dumps(receipt,indent=2))
