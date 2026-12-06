"""Finite checks for the dyadic reduction and norm steps; no lattice classification is assumed."""
from itertools import product
import json

def row_rank(vectors):
    pivots={}
    for v in vectors:
        while v:
            h=v.bit_length()-1
            if h not in pivots:
                pivots[h]=v
                break
            v^=pivots[h]
    return len(pivots)

def check_form(matrix):
    n=len(matrix)
    if row_rank(matrix)!=n:
        return 'singular'
    def dot(x,y):
        v=0
        while x:
            bit=x & -x
            v^=matrix[bit.bit_length()-1]
            x^=bit
        return (v&y).bit_count()%2
    basis=[1<<i for i in range(n)]
    odd=[];planes=[]
    while basis:
        u=next((x for x in basis if dot(x,x)),None)
        if u is not None:
            basis.remove(u)
            basis=[x^u if dot(u,x) else x for x in basis]
            odd.append(u)
        else:
            a=basis.pop()
            b=next(x for x in basis if dot(a,x))
            basis.remove(b)
            basis=[x^(a if dot(x,b) else 0)^(b if dot(x,a) else 0) for x in basis]
            planes.append((a,b))
    if not odd:
        assert n==2*len(planes)
        return 'alternating'
    for a,b in planes:
        u=odd.pop()
        odd.extend((u^a,u^b,u^a^b))
    assert row_rank(odd)==n
    assert all(dot(x,y)==int(i==j) for i,x in enumerate(odd) for j,y in enumerate(odd))
    return 'diagonalized'

counts={}
for n in range(1,7):
    # All symmetric matrices up to dimension five; all alternating matrices in dimension six.
    entries=[(i,j) for i in range(n) for j in range(i+(n==6),n)]
    cases={'singular':0,'alternating':0,'diagonalized':0}
    for bits in range(1<<len(entries)):
        m=[0]*n
        for k,(i,j) in enumerate(entries):
            if bits>>k&1:
                m[i]|=1<<j
                m[j]|=1<<i
        cases[check_form(m)]+=1
    counts[n]=cases
units={(a*a+b*b)%256 for a,b in product(range(256),repeat=2) if (a+b)%2}
assert units==set(range(1,256,4))
binary={((2*a)*(2*d)-b*b-c*c)%4 for a,d,b,c in product(range(4),repeat=4) if (b+c)%2}
assert binary=={3}
for p in (3,7,11,19,23):
    assert {(x*x+y*y)%p for x,y in product(range(p),repeat=2)}==set(range(p))
print(json.dumps({'symmetric_form_counts':counts,'dyadic_unit_norms_mod_256':len(units),'even_plane_determinants_mod_4':list(binary),'inert_residue_primes':[3,7,11,19,23]},indent=2))
