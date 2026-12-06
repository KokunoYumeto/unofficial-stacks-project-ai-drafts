"""Rebuild small-prime witnesses for the quartic recursion and the added puncture."""
from fractions import Fraction as F
from math import gcd
from itertools import chain
from collections import Counter
from sympy import primerange,isprime
R=F(529,382); c=F(-338,191); h=F(1,2); cp=1-c; q=139; r=1119169; Q=q*r
assert isprime(r) and isprime(4679)
d=7*17*Q; a=(R,R-1,F((13*Q)**2,191)); I=(F(0),F(1),h)
G=((-1146,-382),(382,), (191,-573))
b=4*c*(1-c); assert b==F(-715208,36481) and d==18512174429
def vp(x,p):
 n,d=x.numerator,x.denominator;k=0
 while not n%p:n//=p;k+=1
 while not d%p:d//=p;k-=1
 return k,n,d
def residue(a,b,m):return a*pow(b,-1,m)%m
def hilbert(x,y,p):
 a,an,ad=vp(F(x),p);b,bn,bd=vp(F(y),p)
 if p==2:
  u=residue(an,ad,8);v=residue(bn,bd,8)
  return ((u-1)*(v-1)//4+a*(v*v-1)//8+b*(u*u-1)//8)%2
 u=residue(an,ad,p);v=residue(bn,bd,p)
 return ((p-1)//2*a*b+b*(pow(u,(p-1)//2,p)!=1)+a*(pow(v,(p-1)//2,p)!=1))%2
def checks(t,p):
 if t in (*I,c,cp): return False
 for i,coef,gg in zip(I,a,G):
  e,n,z=vp((t-i)/coef,p)
  if e%4:return False
  if p==2:
   if residue(n,z,16)!=1:return False
  else:
   if pow(residue(n,z,p),(p-1)//gcd(4,p-1),p)!=1:return False
   if p not in [3,191] and (e//4)%2 and any(g%p and pow(g%p,(p-1)//2,p)!=1 for g in gg):return False
 return hilbert(4*t*(1-t)-b,d,p)==int(p==4679)
pres={2:F(31,2),3:R,7:R,13:R,23:R,191:R,17:F(12277969,382),139:F(6530689,382),r:F(8179705070710109569,382),4679:cp+4679}
results=[]
for p in [*primerange(2,5001),r]:
 arr=([pres[p]] if p in pres else chain([R],(i+aa*F(p)**e for i,aa in zip(I,a) for e in [-8,-4,4,8]),(h+(R-h)*s*s*p**4 for s in range(1,22)),(F(j) for j in range(1,p))))
 w=next((t for t in arr if checks(t,p)),None)
 if w is None:print('missing',p)
 else:results.append((p,w))
print(len(results),'accepted;',len([p for p in primerange(2,5001)])+1,'required')
if __name__=='__main__':
 from pathlib import Path
 Path(__file__).with_name('harmonic-witnesses.tsv').write_text(''.join(f'{p}\t{t}\n' for p,t in results))
 for p in pres:print(p, pres[p], hilbert(4*pres[p]*(1-pres[p])-b,d,p),checks(pres[p],p))
