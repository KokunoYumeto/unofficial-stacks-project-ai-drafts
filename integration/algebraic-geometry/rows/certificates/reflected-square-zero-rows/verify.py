"""Check row closure and integral resolution functionals for odd, even and mixed moduli."""
import json
from collections import Counter
from itertools import combinations
from math import comb

def check(q, E):
    S=set(E)|{(1-x)%q for x in E}
    assert len(S)==2*len(E) and all(x*y%q==0 for x in E for y in E)
    affine={(1,0),(q-1,1)}|{(0,x) for x in S}
    for x in E:
        for y in E:
            if x!=y:
                affine.update([((y-x)%q,x),((x-y)%q,(1-x)%q)])
    assert len(affine)==2+2*len(E)**2
    for s,a in affine:
        for t,b in affine:assert (s*t%q,(a+s*b)%q) in affine
    def col(b):return -int(b%q!=0)
    def refl(b):
        n=b%q
        return n*n-q*n+int(n!=0)
    stats=Counter(row_compositions=len(affine)**2)
    for b in range(q):
        # The column-coordinate and reflection components of the mixed relation.
        c=sum(col(j) for j in range(1,q-1))-col(b)-sum(col(-b+j) for j in range(q-1))
        assert c+refl(b+1)-refl(b)-refl(1)==2*b
        assert refl(b)==refl(-b)
        assert sum(col(b+j) for j in range(q))-sum(col(j) for j in range(1,q))==0
        stats['integer_column_checks']+=3
    for x,y in combinations(E[1:],2):
        v=y-x
        def ceiling(n):return -(-n//q)
        def triangle(b):
            return ceiling(b*x)+ceiling(b*v)-ceiling(b*y)
        def prefix(n):return sum(col(i) for i in range(1,n))
        c=prefix(x)+prefix(v)-prefix(y)
        assert -c+triangle(1)==0
        for b in range(q):
            c0=c-sum(col(x*b+j) for j in range(x))-sum(col(v*b+j) for j in range(v))+sum(col(y*b+j) for j in range(y))
            assert c0+triangle(b+1)-triangle(b)-triangle(1)==0
            assert triangle(b)==triangle(b+q)
            for s,t in combinations(E,2):
                assert triangle(((t-s)*b)%q)==0
                assert triangle(((s-t)*b)%q)==0
            stats['triangle_and_nil_checks']+=2+2*comb(len(E),2)
    return stats

summary=Counter()
for q in [*range(2,74),81,100,121,125,144]:
    J=[x for x in range(q) if x*x%q==0]
    examples={(0,),tuple(J[:4]),tuple([0,*J[-3:]]) if len(J)>3 else tuple(J)}
    for E in sorted(examples):
        summary.update(check(q,E))
        summary['families']+=1
assert (4*2)%16==8 and all(4*x%16==0 for x in (0,4))
print(json.dumps(dict(sorted(summary.items())),indent=2))
