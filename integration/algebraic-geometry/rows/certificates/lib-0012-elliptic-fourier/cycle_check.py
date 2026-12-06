"""Recompute the Fourier-kernel defect on E^3 by pushforward of integer maps.
Run with Python 3. Multiplication by m on an elliptic curve has degree m^2.
"""
from collections import Counter
from functools import reduce
from itertools import combinations,product
from math import gcd
import json
A,B,C=(1,0,0),(0,1,0),(0,0,1)
def add(u,v):return tuple(a+b for a,b in zip(u,v))
def cross(u,v):return(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def prim(v):
 g=reduce(gcd,v,0)
 if g==0:return None,0
 s=1 if next(x for x in v if x)!=0 and next(x for x in v if x)>0 else -1
 return tuple(s*x//g for x in v),g*g
def push(cols):
 n=len(cols)
 if n==0:return (0,()),1
 if n==1:q,m=prim(cols[0]);return (1,q),m
 if n==2:q,m=prim(cross(*cols));return (2,q),m
 if n==3:return (3,()),dot(cross(*cols[:2]),cols[2])**2
 return (4,()),0
# epsilon = point + first axis + second axis - diagonal - full surface.
eps=[(1,()),(1,((1,0),)),(1,((0,1),)),(-1,((1,1),)),(-1,((1,0),(0,1)))]
out=Counter()
def acc(cols,k):
 atom,m=push(cols)
 if m:out[atom]+=k*m
for a,I in eps:
 for b,J in eps:
  acc([(x,y,0) for x,y in I]+[(0,x,y) for x,y in J],a*b)
 acc([(x,y,x) for x,y in I],-a)
nonzero={k:v for k,v in out.items() if v}
assert all(k[0] in [1,2] for k in nonzero)
lines={q:c for (d,q),c in nonzero.items() if d==1}
assert lines=={(1,1,1):1,A:1,B:1,C:1,add(A,B):-1,add(A,C):-1,add(B,C):-1}
surfaces={q:c for (d,q),c in nonzero.items() if d==2}
assert surfaces=={(1,-1,1):1,(1,-1,0):-1,(0,1,-1):-1,(1,0,-1):1,B:1,A:-1,C:-1}
# Cube at x,-y,z minus the square relation at x,z; K_(-u)=K_u.
# coefficients for K_(x+z) cancel and yield the reported surface relation.
cube=Counter({(1,-1,1):1,(1,-1,0):-1,(0,1,-1):-1,(1,0,1):-1,A:1,B:1,C:1})
square=Counter({(1,0,1):1,(1,0,-1):1,A:-2,C:-2})
cube.update(square); assert {k:v for k,v in cube.items() if v}==surfaces
# Seven graph intersections: (origin, nonzero point P), in signed diagonal order.
restrictions=[(1,1),(2,0),(1,0),(1,0),(1,0),(1,0),(0,0)]
assert tuple(sum(s*r[i] for s,r in zip([1,-1,-1,-1,1,1,1],restrictions)) for i in (0,1))==(-1,1)
assert dot(cross(A,B),C)==1
print(json.dumps({'epsilon_product_terms':25,'diagonal_pushforwards':5,'dimension_one':{str(k):v for k,v in lines.items()},'divisor_cube_plus_square':{str(k):v for k,v in surfaces.items()},'surviving_zero_or_three_dimensional_terms':0,'graph_restriction_coefficients_o_P':[-1,1]},indent=2))
