"""Direct point counts on the original Weierstrass and Fermat models (p <= 2000)."""
from functools import cache
from math import isqrt
from collections import Counter
import json
@cache
def prime(p):
 return p>1 and all(p%k for k in range(2,isqrt(p)+1))
@cache
def qt(d,p):
 squares=Counter(y*y%p for y in range(p))
 return p-sum(squares[(x**3-d*x)%p] for x in range(p))
@cache
def ct(d,p):
 cubes=Counter(y**3%p for y in range(p))
 affine=sum(c*cubes[(d-k)%p] for k,c in cubes.items())
 return p+1-affine-cubes[-1%p]
hits=Counter()
for d in [v for v in range(-35,36) if v]:
 sign=(1 if d<0 else -1)*(-1 if d%16 in (1,3,11,13) else 1)
 kap=1 if d%16 in (1,5) else -1
 for m in range(1,7):
  a=m*abs(d)
  for t in range(36):
   n=a*a+t*t
   if 2<n<=2000 and prime(n):
    if m%2==0 or d%4==0: outcomes=[2*t,-2*t]; branch='quartic transverse'
    elif d%4 in (2,3): outcomes=[sign*(-1)**((m-1)//2)*2*a];branch='quartic ordinary'
    else:outcomes=[sign*kap*(-1)**((m-1+t)//2)*2*a];branch='quartic alternate'
    assert qt(d,n) in outcomes,(d,m,t,n,outcomes,qt(d,n))
    hits[branch]+=1
   if m%2==1 and d%4==1 and t%2==1 and 2<n//2<=2000 and prime(n//2):
    assert qt(d,n//2)==sign*(-1)**((m-1)//2)*a+kap*(-1)**((t-1)//2)*t
    hits['quartic divided']+=1
  if d>0 and d*m%3 and all(d%(k*k) for k in range(2,isqrt(d)+1)):
   w=1 if d%9 in (1,2,5) else -1
   chi=1 if m%3==1 else -1
   for b in range(-25,26):
    n=a*a-a*b+b*b
    if d%9 in (1,4,5,8) and (a+b)%3 and 3<n<=2000 and prime(n):
     assert 2*w*ct(d,n) in (3*chi*a+(2*b-a),3*chi*a-(2*b-a))
     hits['cubic ordinary']+=1
    if d%9 in (2,7) and (a+b)%3==0 and 3<n//3<=2000 and prime(n//3):
     assert w*ct(d,n//3)==chi*a
     hits['cubic divided']+=1
print(json.dumps(dict(hits),sort_keys=True,indent=2))
