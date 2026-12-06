"""Reproduce the formal and full norm indices in the two ramified dyadic fields."""
from pathlib import Path
from fractions import Fraction as Q
import importlib.util,json
from itertools import product,combinations
from sympy import Matrix
src=Path(__file__).with_name('finite_cm.py')
s=importlib.util.spec_from_file_location('cm59models',src);zmod=importlib.util.module_from_spec(s);s.loader.exec_module(zmod)
F=zmod.models[59];h=zmod.Poly(zmod.hp[59],zmod.x); f=(F-h**2).exquo_ground(4)
D=5
# Reciprocal w^2+(1+u^6)w=u^12 f(1/u) with w(0)=0.
w=[];c=[]
for j in range(26):
 t=int(f.nth(12-j)) if j<=12 else 0
 w.append(t-sum(w[i]*w[j-i] for i in range(1,j))-(w[j-6] if j>=6 else 0))
 c.append((1 if j==0 else 0)-sum((2*w[i]+(i==6))*c[j-i] for i in range(1,j+1)))
assert w[0]==0 and c[0]==1
def mul(a,b):
 return [sum(a[i]*b[j-i] for i in range(max(0,j-len(b)+1),min(j+1,len(a)))) for j in range(D+1)]
def add(a,b):return [i+j for i,j in zip(a,b)]
def log(z):
 p=[[0]*6]
 for n in range(1,26):
  t=[0]*6 if n>5 else [n*x for x in z[n-1]]
  for i in range(1,min(n,6)):t=add(t,mul(z[i-1],p[n-i]))
  p.append(t)
 return [[sum(Q(c[n-i],n)*p[n][j] for n in range(i,26)) for j in range(6)] for i in range(1,6)]
A=Matrix(5,5,lambda i,j:c[j-i] if j>=i else 0);I=A.inv()
def decode_log(v):
 Z=[[0]*6 for _ in range(5)]
 for j in range(1,D+1):
  lower=log(Z);w=I*Matrix([v[i][j]-lower[i][j] for i in range(5)])
  for i in range(5):Z[i][j]=Q(w[i])
 return Z
def gen_law():
 e=lambda n:[[0,int(i==n),0,0,0,0] for i in range(5)]
 B=[]
 for i in range(5):
  br=[]
  for j in range(5):
   a,b=log(e(i)),log(e(j));v=decode_log([add(x,y) for x,y in zip(a,b)])
   br.append([int(z[2])%2 for z in v])
  B.append(br)
 return B
B=gen_law()
def plus(v,w):
 return tuple((v[t]+w[t]+2*sum(B[i][j][t]*v[i]*w[j] for i in range(5) for j in range(5)))%4 for t in range(5))
def code(v):return sum(x*4**i for i,x in enumerate(v))
def axis(L,j,k):
 # For a single source axis logarithm, replacing T by an element times T
 # multiplies the mth coefficient by that element to its mth power.
 e=[[0,int(i==j),0,0,0,0] for i in range(5)];a=log(e)
 tr,norm=(2,2) if L==-4 else (0,2)
 trp=[2,tr]
 for _ in range(2,26):trp.append(tr*trp[-1]-norm*trp[-2])
 v=[[x*trp[k*m] for m,x in enumerate(row)] for row in a]
 Z=decode_log(v);coords=[]
 for r in Z:
  val=sum(r);assert val.denominator==1 and val.numerator%2==0
  coords.append((val.numerator//2)%4)
 return tuple(coords)
report={'H':[[B[j][j][i] for j in range(5)] for i in range(5)]}
for key in [-4,-8]:
 gs=set(axis(key,j,k) for j in range(5) for k in range(1,6));seen={(0,)*5}
 for g in gs:
  older=seen.copy();acc=(0,)*5
  for n in range(1,1025):
   acc=plus(acc,g)
   if acc in older:break
   seen.update(plus(x,acc) for x in older)
 target={-4:(512,4),-8:(64,32)}[key]
 assert len(seen)==target[0] and 2*1024//len(seen)==target[1]
 report[key]={'axis_generators':sorted(map(code,gs)),'norm_image_mod_8':len(seen),'formal_index':1024//len(seen),'full_norm_index':2*1024//len(seen)}
print(report);src.with_name('formal59.json').write_text(json.dumps(report,indent=1)+'\n')
