"""Finite local certificates for the marked fibres and the ternary cubic matrix at three."""
from pathlib import Path
from itertools import product
from functools import lru_cache
import json,math
from sympy import factorint, divisors, primitive_root
def val(n,p):
 if n==0:return 9999
 n=abs(n);i=0
 while n%p==0:n//=p;i+=1
 return i
@lru_cache(None)
def powers(p,h,e):
 m=p**h;d={}
 for i in range(m):d.setdefault(pow(i,e,m),i)
 return d
def cubic():
 m=3**7;cubes=powers(3,7,3);rows=[]
 for a,b,c,d in product(range(3),repeat=4):
  D=3**a*2**b;t=3**c*2**d
  raw=(t,-t*t,8*D);coef=[n//(3**(3*(val(n,3)//3))) for n in raw];witness=None
  for i in range(3):
   j,k=(i+1)%3,(i+2)%3
   B={coef[k]*z%m:y for z,y in cubes.items()}
   for z,x in cubes.items():
    target=(-coef[i]-coef[j]*z)%m
    if target in B:
     vv=[0]*3;vv[i],vv[j],vv[k]=1,x,B[target]
     poly=sum(v**3*n for v,n in zip(vv,coef));nu=min(val(3*n*v*v,3) for n,v in zip(coef,vv))
     assert poly%m==0 and val(poly,3)>2*nu
     witness=vv;break
   if witness is not None:break
  expected=(c==0 and d==0 if a==0 and b==0 else c==0 if a==0 else True if a==1 else (d+b*c)%3==0)
  assert expected==(witness is not None)
  rows.append(dict(D=[a,b],t=[c,d],coef=coef,witness=witness))
 return rows
def qlocal(a,c,p,h):
 m=p**h
 sq=powers(p,h,2);fourth=powers(p,h,4);passes=False
 for A,B in [(a,c),(c,a)]:
  for v,z in fourth.items():
   t=(A+B*v)%m
   if t not in sq:continue
   passes=True;w=sq[t]
   n=w*w-A-B*z**4;der=min(val(2*w,p),val(4*B*z**3,p))
   if n==0 or val(n,p)>2*der:return dict(chart=[A,B],z=z,w=w,modulus=m)
 assert not passes,(a,c,p,h)
 return None
def quartic(B):
 rows=[]
 for d in divisors(math.prod(factorint(abs(B)))):
  for a in [int(d),-int(d)]:
   c=B//a
   if max(a,c)<0:continue
   rr={str(p):qlocal(a,c,p,h) for p,h in [(2,11),(3,6),(5,5)]}
   if all(x is not None for x in rr.values()):rows.append(dict(a=a,witness=rr))
 return rows
def mod9(u):return {1:0,8:0,2:1,7:1,4:2,5:2}[u%9]
def chi(q,p):
 if q==3:return mod9(p)
 g=int(primitive_root(q));h=pow(g,(q-1)//3,q);return [1,h,h*h%q].index(pow(p%q,(q-1)//3,q))
def matrices(D):
 S=list(factorint(D));e=factorint(D);split=[p for p in S if p%3==1];qs=[3,*split];a=e.get(3,0);b=mod9(D//3**a)
 L=[(c,d) for c,d in product(range(3),repeat=2) if (c==0 and d==0 if a==0 and b==0 else c==0 if a==0 else True if a==1 else (d+b*c)%3==0)]
 ps=[];ph=[]
 for v in product(range(3),repeat=len(S)):
  t=math.prod(p**z for p,z in zip(S,v));c=val(t,3);d=mod9(t//3**c)
  if (c%3,d) not in L:continue
  if all((e[p]*sum(z*chi(p,q) for q,z in zip(S,v) if q!=p)-v[S.index(p)]*chi(p,D//p**e[p]))%3==0 for p in split):ps.append(v)
 for h in product(range(3),repeat=len(qs)):
  def evaluate(p):return sum(z*chi(q,p) for q,z in zip(qs,h) if p!=q)
  if any(evaluate(p)%3 for p in S if p%3==2):continue
  if any((e[p]*evaluate(p)-h[qs.index(p)]*chi(p,D//p**e[p]))%3 for p in split):continue
  if any((c*evaluate(3)-d*h[0])%3 for c,d in L):continue
  ph.append(h)
 return dict(D=D,primes=S,conductors=qs,psi=ps,phi=ph)
if __name__=='__main__':
 tab=cubic();q={str(x):quartic(x) for x in [-90,360]};r=[matrices(D) for D in (6,870,3401)]
 assert {i['a'] for i in q['-90']}=={1,15,10,6,-1,-15,-10,-6} and {i['a'] for i in q['360']}=={1,10}
 assert [(len(x['psi']),len(x['phi'])) for x in r]==[(9,1),(81,1),(9,9)]
 Path(__file__).with_suffix('.json').write_text(json.dumps({'cubic_3adic':tab,'quartic_classes':q,'cubic_matrix_kernels':r},indent=2)+'\n')
 print(len(tab),sum(r['witness'] is not None for r in tab),[len(x['psi']) for x in r])
