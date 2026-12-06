from functools import lru_cache
from itertools import product
import numpy as np
from math import factorial
from fractions import Fraction
N=12; prime=13
Z0=lambda n: np.zeros(2**n,dtype=np.int16)
def pconst(t): return {0:np.array([t],dtype=np.int16)}
X={1:np.array([1,0],dtype=np.int16)};Y={1:np.array([0,1],dtype=np.int16)}
def add(u,v,sign=1):
 out={n:(u.get(n,0)+sign*v.get(n,0))%13 for n in set(u)|set(v)}
 return {n:c for n,c in out.items() if c.any()}
def scale(v,t):return {n:(t*c)%13 for n,c in v.items()}
def mul(u,v):
 out={}
 for n,f in u.items():
  for m,g in v.items():
   if n+m>N:continue
   t=np.multiply.outer(f,g).ravel();out[n+m]=(out.get(n+m,0)+t)%13
 return out
def series(x,coeff):
 z={};p=pconst(1)
 for t in coeff:z=add(z,scale(p,t));p=mul(p,x)
 return z
exp=[pow(factorial(i),-1,13) for i in range(13)]
t=add(mul(series(X,exp),series(Y,exp)),pconst(1),-1)
Z=series(t,[0]+[(-1)**i*pow(i,-1,13)%13 for i in range(1,13)]);Z={k:v for k,v in Z.items() if k<=6}
@lru_cache(None)
def ly(w):return all(w<w[i:] for i in range(1,len(w)))
words=lambda n: [''.join(q) for q in product('xy',repeat=n) if ly(''.join(q))]
args=[(X,Y),(Y,X),(Z,X),(Y,Z)]
@lru_cache(None)
def b(w,j):
 if len(w)==1:return args[j][w=='y']
 k=next(i for i in range(1,len(w)) if ly(w[i:]));u,v=b(w[:k],j),b(w[k:],j);return add(mul(u,v),mul(v,u),-1)
def equations(w):
 a=add(b(w,0),b(w,1));c=add(add(b(w,0),b(w,2)),b(w,3));return np.concatenate([v.get(n,Z0(n)) for v in (a,c) for n in range(7,13)])
Q={'xxxyxyy':3,'xxxyyxy':3,'xxyxyxy':1,'xxyxyyy':-3,'xxyyxyy':-3,'xxyyyxy':-3,'xyxyxyy':-1}
w=words(9)+words(11); rhs=-sum(k*equations(v) for v,k in Q.items())%prime
cols=[equations(v) for v in w];A=np.column_stack(cols); piv=[];basis=[]; n=len(w)
for i,col in enumerate(cols):
 v=col.copy();e=np.zeros(n,dtype=np.int16);e[i]=1
 for p,(r,rep) in zip(piv,basis):
  z=v[p];
  if z:v=(v-z*r)%13;e=(e-z*rep)%13
 ind=np.flatnonzero(v)
 if not len(ind):continue
 p=ind[0];f=pow(int(v[p]),-1,prime);piv.append(p);basis.append((v*f%13,e*f%13))
v=rhs.copy();e=np.zeros(n,dtype=np.int16)
for p,(r,rep) in zip(piv,basis):
 z=v[p];
 if z:v=(v-z*r)%13;e=(e+z*rep)%13
assert not v.any();assert np.all((A.astype(np.int32)@e.astype(np.int32)-rhs)%13==0)
print('dimensions', [len(words(n)) for n in range(1,13)],'variables',n,'rank',len(piv),'verified',len(rhs),'coefficients',np.count_nonzero(e))
