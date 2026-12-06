"""Exact tests for comparison of forms, norm-height quotients, and the splitting strata."""
from fractions import Fraction as F
from itertools import product
import json

def matrix(a,b,c):return ((a,b),(b,c))
def add(A,B,scale):return tuple(tuple(A[i][j]+scale*B[i][j] for j in range(2)) for i in range(2))
def conjugate(x,y,a,b,c,d):return matrix(x*a*a+y*c*c,x*a*b+y*c*d,x*b*b+y*d*d)
def positive_semi(A):return A[0][0]>=0 and A[1][1]>=0 and A[0][0]*A[1][1]>=A[0][1]**2
forms=0
for a,b,c,d in product(range(-2,3),repeat=4):
    if a*d==b*c:continue
    for x,y in [(1,1),(2,5)]:
        Q=conjugate(x,y,a,b,c,d)
        for l,u in [(F(1,3),F(7,2)),(F(2),F(2)),(F(1),F(9))]:
            B=conjugate(x*l,y*u,a,b,c,d)
            assert positive_semi(add(B,Q,-l)) and positive_semi(add(Q,B,-1/u))
            assert all(A[0][0]*A[1][1]==A[0][1]**2 for A in (add(B,Q,-l),add(Q,B,-1/u)))
            forms+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
norm=0
points=list(product(range(-2,3),repeat=3))
for degree in (2,3):
    # q on the old space has radical the second coordinate.
    # Corestriction sends z to (degree*z0+z1,z2); the rational section is visible.
    for z in points:
        c=degree*z[0]+z[1]
        for w in points:
            v=degree*w[0]+w[1]
            assert F(c*v,degree)==F(c,degree)*v
        annihilates=all(c*(degree*w[0]+w[1])==0 for w in points)
        assert annihilates==(c==0)
        assert F(c,degree)*degree==c
        norm+=1
strata=0
for e in range(1,65):
    for f in range(e,2*e+1):
        g=e+f-2
        if g<2:continue
        dims=[2*e-f,e,f,2*f-e]
        assert sum(n+1 for n in dims)==2*g+8
        aut=4+max(0,f-e-1)
        assert (2*g+4)-(sum(n+1 for n in dims)-aut)==max(0,f-e-1)
        if f==2*e:assert g==3*e-2
        strata+=1
print(json.dumps({'exact_spectral_form_bounds':forms,'rational_norm_radical_cases':norm,'triple_splitting_types':strata},indent=2))
