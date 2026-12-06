"""Mixed-characteristic quartic Hopf model and all terms of binomial differences."""
from itertools import product
import json
from math import comb

# O = Z[u]/(u^6-2u^3+2); the polynomial is Eisenstein at 2.
# Values here are integral exact arithmetic before 2-adic completion.
def normal(a):
    a=list(a)
    while len(a)>6:
        c=a.pop()
        a[-3]+=2*c
        a[-6]-=2*c
    return tuple(a+[0]*(6-len(a)))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def neg(a):
    return tuple(-x for x in a)
def mul(a,b):
    terms=[0]*11
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            terms[i+j]+=x*y
    return normal(terms)
def power(a,n):
    r=one
    for _ in range(n):
        r=mul(r,a)
    return r
def vp(n,p):
    if n == 0:
        return float('inf')
    exponent=0
    while n%p==0:
        exponent+=1
        n//=p
    return exponent
def val(a):
    return min(6*vp(c,2)+i for i,c in enumerate(a))
zero,one,u=normal([]),normal([1]),normal([0,1])
i=add(one,neg(power(u,3)))
assert mul(i,i)==neg(one)
assert mul(i,power(u,6))==normal([2])
d=power(u,2)
# f(z)=sum_{j=1}^4 c_j z^j = ((1+dz)^4-1)/d^4.
c=[zero,neg(power(u,6)),mul(normal([3]),mul(i,power(u,2))),neg(power(u,10)),one]
for j in range(1,5):
    assert mul(c[j],power(d,4-j))==normal([comb(4,j)])
def law(a,b):
    return add(add(a,b),mul(d,mul(a,b)))
def f(a):
    r=zero
    for j in range(1,5):
        r=add(r,mul(c[j],power(a,j)))
    return r
P=neg(u)
T=neg(mul(i,power(u,4)))
PT=law(P,T)
assert [add(one,mul(d,a)) for a in (P,T,PT)]==[i,neg(one),neg(i)]
assert all(f(a)==zero for a in (zero,P,T,PT))
assert [val(a) for a in (P,T,add(PT,neg(P)))]==[1,4,4]
principal_global,principal_translation=16,16
global_orders=[val(c[j])+4*j for j in range(1,5)]
translation_orders=[val(c[j])+j+3*(2**vp(j,2)) for j in range(1,5)]
increments=[mul(c[j],add(power(PT,j),neg(power(P,j)))) for j in range(1,5)]
total=zero
for a in increments:
    total=add(total,a)
assert global_orders==[10,10,22,16]
assert translation_orders==[10,10,16,16]
assert total==zero and [val(a) for a in increments[:2]]==[10,10]
assert min(map(val,increments[2:]))>10 and val(add(*increments[:2]))>10
# The invariant unit 1+u^2z fails to equal 1 modulo u^3 in the monic basis.
# The derivative of the defining quartic is identically zero at this precision.
assert val(d)==2 and min(val(mul(normal([j]),c[j])) for j in range(1,5))>=6
divisible=units=0
for p,(tx,ty,dx,dy),(i_exp,j_exp) in product(
    (2,3,5),((1,1,1,1),(1,2,3,1),(4,2,1,4),(3,1,1,5)),product(range(8),repeat=2)):
    if not (i_exp or j_exp):
        continue
    base=i_exp*tx+j_exp*ty
    relevant=[p**vp(k,p)*delta for k,delta in ((i_exp,dx),(j_exp,dy)) if k]
    predicted=base+min(relevant)
    tau_min=min(tx+dx,ty+dy)
    for a,b in product(range(i_exp+1),range(j_exp+1)):
        if not (a or b): continue
        coeff=comb(i_exp,a)*comb(j_exp,b)
        value=base+a*dx+b*dy
        if coeff%p==0:
            assert value>tau_min
            divisible+=1
        else:
            assert value>=predicted
            units+=1
print(json.dumps(dict(ordinary_mod_u_power=2,ramification=6,
    global_orders=global_orders,translation_orders=translation_orders,
    actual_increment_valuations=[v if v!=float("inf") else "infinity" for v in map(val,increments)],
    directional_cutoff=6,binomial_terms_with_p_factor=divisible,
    binomial_terms_with_unit_coefficient=units),indent=2))
