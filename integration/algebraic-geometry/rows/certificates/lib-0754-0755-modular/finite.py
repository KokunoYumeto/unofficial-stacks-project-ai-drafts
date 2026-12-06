"""Finite matrix factors in the Frobenius presentations at 3 and 4."""
from itertools import product
import json
def mul(A,B,p):
    a,b,c,d=A
    e,f,g,h=B
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def det(A,p):
    a,b,c,d=A
    return (a*d-b*c)%p
I=(1,0,0,1)
A={m for m in product(range(3),repeat=4) if det(m,3)==1}
q8={m for m in A if m in [I,(2,0,0,2)] or mul(m,m,3)==(2,0,0,2)}
c=(1,1,0,1)
assert len(A)==24 and len(q8)==8 and all(mul(a,b,3) in q8 for a,b in product(q8,repeat=2))
assert {m for m in q8 if mul(c,m,3)==mul(m,c,3)}=={I,(2,0,0,2)}
def code(m):
    return sum(value*4**i for i,value in enumerate(m))
def pcode(m):
    return min(code(m),code(tuple((-x)%4 for x in m)))
H={pcode(m):m for m in product(range(4),repeat=4) if det(m,4)==1}
cusp={pcode((1,j,0,1)) for j in range(4)}
u=(1,2,0,1)
fixed=sorted(j for j,m in H.items() if j not in cusp and pcode(mul(u,mul(m,u,4),4))==j)
assert fixed==[97,103,105,111]
# τ(a+b x)−(a+b x)=−b−2b x.
params=[a+4*b for b in range(1,4) for a in range(4) if (2*b)%4==0]
assert params==[8,9,10,11] and len(H)==24
print(json.dumps(dict(SL2_3_order=len(A),normal_quaternion_order=len(q8),fixed_quaternion_orders=[8,2,2],Z4_fixed_bridges=fixed,Z4_additive_parameters=params,Z4_length_three_fixed=len(params)**2*len(fixed)),indent=2))
