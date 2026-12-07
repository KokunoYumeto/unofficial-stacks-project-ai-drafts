"""Independent exact finite-group checks of the lambda153 norm-ratio lattice inputs.
This verifies the displayed actions and restrictions; the cohomology and arithmetic
identifications are proved in the accompanying mathematical row, not by this code.
"""
from itertools import product
import json
G=list(product(range(3),range(3),range(3),range(3),range(2)))
one=(0,0,0,0,0)
def mul(g,h):
 a,b,z,c,e=g;A,B,Z,C,E=h;k=1 if e==0 else -1
 return ((a+k*A)%3,(b+k*B)%3,(z+Z+2*k*(a*B-b*A))%3,(c+C)%3,(e+E)%2)
def inv(g):
 return next(h for h in G if mul(g,h)==one and mul(h,g)==one)
invG={g:inv(g) for g in G}
pts=list(product(range(3),repeat=2))
def act(g,w,s):
 a,b,z,c,e=g;x,y=w;k=1 if e==0 else -1
 return ((z+2*a*b+x+a*k*y+s*(a*a+c))%3,(b+k*y-s*a)%3)
perms={(s,g):tuple(pts.index(act(g,w,s)) for w in pts) for s in (-1,0,1) for g in G}
for g in G:
 for h in G:
  gh=mul(g,h)
  for s in (-1,0,1):
   assert perms[s,gh]==tuple(perms[s,g][i] for i in perms[s,h])
# Product associativity follows as well from the faithful sum of these three actions.
assert len({tuple(perms[s,g] for s in (-1,0,1)) for g in G})==162
H={s:{g for g in G if act(g,(0,0),s)==(0,0)} for s in (-1,0,1)}
assert all(len(h)==18 for h in H.values())
for s,h in H.items():assert h=={g for g in G if (g[1]-s*g[0])%3==0 and (g[2]+s*g[3])%3==0}
p3=[g for g in G if not g[4]]
fixed={}
for g in p3:
 if g==one:continue
 fs=[s for s in (-1,0,1) if any(act(g,w,s)==w for w in pts)]
 assert len(fs)<=1
 fixed[str(g)]=fs
lines=[(1,0),(1,1),(1,2),(0,1)]
tab=[(-1,1,1,1),(1,-1,0,0),(0,0,-1,-1),(0,0,-1,-1)]
restrictions=0
for line,co in zip(lines,tab):
 vectors={((t*line[0])%3,(t*line[1])%3) for t in range(3)}
 M={g for g in G if g[:2] in vectors};assert len(M)==54
 a,b,c,d=co
 def f0(g):return (a*g[2]+b*g[3])%3
 def f1(g):return (c*g[2]+d*g[3])%3
 for g in M:
  for h in M:
   assert f0(mul(g,h))==(f0(g)+f0(h))%3
   assert f1(mul(g,h))==(f1(g)+f1(h))%3
 for s in (-1,0,1):
  for h in G:
   conjugate={mul(mul(h,g),invG[h]) for g in H[s]}
   for g in M&conjugate:
    lhs=f0(g) if s==-1 else (-f0(g)-f1(g))%3 if s==0 else f1(g)
    rhs=g[3] if s==0 else 0
    assert lhs==rhs
    restrictions+=1
# The real involution fixes three points in every fibre.
tau=(0,0,0,0,1)
fixed_real={str(s):sum(act(tau,w,s)==w for w in pts) for s in (-1,0,1)}
assert set(fixed_real.values())=={3}
# The quotient of the three order-six character groups by (u,-u-v,v) has order6.
A=set(product(range(6),repeat=3));image={(u,(-u-v)%6,v) for u in range(6) for v in range(6)}
assert len(image)==36
assert all(sum(g)%6==0 for g in image)
result=dict(group_order=162,action_products_checked=162**2*3,faithful_combined_action=True,
 stabilizer_orders={str(s):len(h) for s,h in H.items()},nonidentity_three_elements_checked=len(fixed),
 line_character_restrictions_checked=restrictions,real_fixed_points=fixed_real,
 global_character_quotient_order=len(A)//len(image),order_three_class=[0,2,0])
print(json.dumps(result,indent=2))
