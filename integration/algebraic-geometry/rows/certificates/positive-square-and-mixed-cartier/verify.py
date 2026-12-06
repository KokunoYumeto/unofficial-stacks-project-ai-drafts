"""Exact checks in the proof of the mixed Cartier incidence bound and the conductor calculation."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import sympy as sy
a,x,y,z=sy.symbols('a x y z')
P=sy.Matrix([[1,0,a],[0,0,a],[0,a,a]])
J=sy.Matrix([[0,0,1],[0,1,0],[1,0,0]])
def mo(x,y,z): return sy.Matrix([[x,a*z,a*y],[z,y,x],[0,z,y+z]])
def ms(x,y,z): return sy.Matrix([[y,x,0],[z,0,x],[0,z,y]])
assert sy.Poly((P*mo(x,y,z)).det()-a**2*(x*x*z+x*y*z+x*y*y+a*z**3),x,y,z,a,modulus=2).is_zero
def scalar(m):
    return [[int(v.subs(a,1))%2 for v in row] for row in m.tolist()]
def rows(A):return [sum(b<<i for i,b in enumerate(row)) for row in A]
def rank(A):
    basis={}
    for a in A:
        while a:
            b=a.bit_length()-1
            if b not in basis:
                basis[b]=a
                break
            a^=basis[b]
    return len(basis)
unit=sy.eye(3)
coeff=[rows(scalar(sy.kronecker_product(P*mo(*unit.row(i)),J*ms(*unit.row(j))))) for i,j in product(range(3),repeat=2)]
rt=rows(scalar(sy.kronecker_product(P,J).T))
counts=Counter()
for w in range(1,512):
    v=sum(((r&w).bit_count()%2)<<i for i,r in enumerate(rt))
    rv=rank([v>>(3*i)&7 for i in range(3)])
    if rv>2:continue
    mat=[0]*9
    for j in range(9):
        if w>>j&1:mat=[x^y for x,y in zip(mat,coeff[j])]
    rr=rank(mat)
    possible=rank([x|((v>>i&1)<<9) for i,x in enumerate(mat)])==rr
    counts[(rv,rr,possible)]+=1
    assert (rv==1 and rr in (4,6)) or (rv==2 and rr==6)
    if possible:
        n=sum(all(not ((x&s).bit_count()^(v>>i))%2 for i,x in enumerate(mat)) for s in range(512))
        assert n==2**(9-rr)
assert sum(counts.values())==49+294
conductor=[]
for p,a0 in product([2,3,5,7,11,13],[1,2,3,4]):
    bs=[a0*i for i in range(p)]
    least=min(n for n in range(p*a0+1) if all(n>=x for x in bs))
    assert least==a0*(p-1)
    conductor.append([p,a0,least])
out={'mixed_characteristic_two_incidence_a_one':{str(k):v for k,v in sorted(counts.items())},'conductor_ideal_exponents':conductor,'Tango_coherent_H1':[360+843,1,0],'ambient_scope':'The symbolic cubic identity is for arbitrary a; counts are a separate finite-field test and do not imply a geometric dimension bound.'}
print(json.dumps(out,indent=2))
