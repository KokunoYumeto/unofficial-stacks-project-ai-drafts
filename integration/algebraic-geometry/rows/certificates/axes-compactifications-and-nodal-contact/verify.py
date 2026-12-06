"""Exact character counts, binary-field point, and projective degree check for the nine proofs."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
def mul(v,w):
 r=[0]*(len(v)+len(w)-1)
 for i,a in enumerate(v):
  for j,b in enumerate(w):r[i+j]+=a*b
 return r
def power(v,m):
 r=[1]
 for _ in range(m):r=mul(r,v)
 return r
e=power([1,1],12);s=mul(power([1,1],4),power([1,-1],8))
r3=power([1,0,0,1],4);r5=mul(power([1,1],2),power([1,0,0,0,0,1],2))
def low(v):return sum((-1)**i*v[i] for i in range(4))
def delta(v):return -2*low(v)-v[4]
E,S=delta(e),delta(s)
# S3 character formulas, D5 uses the two equal nonidentity rotation trace classes.
a,b=delta(r3),delta(r5)
s3=[(E+3*S+2*a)//6,(E-3*S+2*a)//6,(E-a)//3]
d5=[(E+5*S+4*b)//10,(E-5*S+4*b)//10,(E-b)//5]
assert s3==[-12,-39,-57] and d5==[-3,-30,-33]
def f8(a,b):
 v=0
 while b:
  if b&1:v^=a
  b>>=1;a<<=1
  if a&8:a^=11
 return v
theta=2;x=theta^1;y=f8(theta,theta)^theta
assert f8(x,f8(x,x))==f8(y,y)^y==f8(theta,theta)
# Fixed-curve cyclic family uses two trivial and five of each nontrivial character.
tab=[[sum(comb(2,i)*comb(5,j)*comb(5,h) for i in range(3) for j in range(6) for h in range(6) if i+j+h==k and (j-h)%3==m) for m in range(3)] for k in range(5)]
assert tab==[[1,0,0],[2,5,5],[26,20,20],[70,75,75],[165,165,165]]
rem=54-(3+3+3+2);assert rem==43 and all(rem%j for j in range(2,7))
out={'S3_exterior_rank_offsets':s3,'D5_exterior_rank_offsets':d5,'cyclic_mixed_character_table':tab,'F8_P_in_basis_1_theta_theta2':{'x':x,'y':y,'common_value':4},'forced_discriminant_orders':[3,3,3,2],'residual_degree':rem,'residual_degree_justification':'The Hessian is invertible at a general moving node. Its critical-value tangent is evaluation at the point. On the rank-three jet open the evaluation covector has a nonconstant coordinate ratio Xz/X=z. The residual component is nonlinear, so the prime residual total degree 43 equals its reduced degree.'}
Path(__file__).with_name('checks.json').write_text(json.dumps(out,indent=2)+'\n')
