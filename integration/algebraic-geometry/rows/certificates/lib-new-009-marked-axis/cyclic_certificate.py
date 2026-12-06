"""Exact arithmetic for the single-centre cyclic family on E^6."""
import json
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial,comb
from collections import Counter
weights=(0,0)+(1,)*5+(2,)*5
exterior=[[sum(sum(b)%3==j for b in combinations(weights,k)) for j in range(3)] for k in range(5)]
assert exterior==[[1,0,0],[2,5,5],[26,20,20],[70,75,75],[165,165,165]]
lo=[sum((-1)**k*exterior[k][j] for k in range(4)) for j in range(3)]
assert lo==[-45,-60,-60]
offset=[-2*lo[j]-exterior[4][j] for j in range(3)]
assert offset==[-75,-45,-45]
# In the square-zero algebra, η_I η_J vanishes unless I,J disjoint.
def times(a,b):
 c=Counter()
 for i,v in a.items():
  for j,w in b.items():
   if not (i&j):c[i|j]+=v*w
 return {i:v for i,v in c.items() if v}
def check(a):
 h={1<<i:F(a) for i in range(6)}
 h2=times(h,h)
 alpha={}
 for i,j in combinations(range(6),2):
  n=sum(z in (0,5) for z in (i,j))
  alpha[(1<<i)|(1<<j)]=F({0:1,1:-1,2:3}[n],12*a*a)
 s=(1<<1)|(1<<2)|(1<<3)|(1<<4)
 assert times(h2,alpha)=={s:F(1)}
 Sh2=times({s:F(1)},h2)[63];Sal=times({s:F(1)},alpha)[63]
 assert 3*Sh2-Sal==6*a*a-F(1,4*a*a)
 h6=times(times(h2,h2),h2)[63]
 assert h6==720*a**6 and h6*5==3600*a**6
 return str(3*Sh2-Sal)
# Enumerate all centred Bernoulli outcomes with cubic phases; exact Q(ζ).
def zadd(x,y):return x[0]+y[0],x[1]+y[1]
def abs_fourth(x):
 a,b=x
 return (a*a-a*b+b*b)**2
phases=[(1,0),(0,1),(-1,-1)]
A=[]
for exps,q in [([0,1,2,0,1],3),([0,1,1,2],2)]:
 v=F(1,q*q);M=len(exps);sigma2=v*(1-v);mu4=v*(1-v)**4+(1-v)*v**4
 pop=Counter(exps); sa=sum(phases[(2*e)%3][0] for e in exps);sb=sum(phases[(2*e)%3][1] for e in exps)
 a2=sa*sa-sa*sb+sb*sb
 moments=[F(0),F(0)]
 for bit in product([0,1],repeat=M):
  h=sum(bit);w=v**h*(1-v)**(M-h); z=(0,0)
  for e,b in zip(exps,bit):z=zadd(z,tuple(k*(b-v) for k in phases[e]))
  moments[0]+=w*(h-M*v)**4;moments[1]+=w*abs_fourth(z)
 expected=[3*M*(M-1)*sigma2**2+M*mu4,(2*M*M+a2)*sigma2**2+M*(mu4-3*sigma2**2)]
 assert expected==moments
 A.append({'weights':exps,'Q':q,'moments':list(map(str,moments))})
out={'H1_exterior_characters':exterior,'lower_alternating':lo,'V_offsets':offset,'marked_square':{str(a):check(a) for a in [1,9,18,27]},'moments':A,'lefschetz_node_count_per_a6':7*factorial(6)}
print(json.dumps(out,indent=2))
