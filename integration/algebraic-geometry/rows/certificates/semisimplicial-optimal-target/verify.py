"""Construct sharp augmentation-one equalizers in low dimensions and check every face."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb
from sympy import Poly, symbols
import json

@lru_cache(None)
def gap_polynomial(n):
    z=symbols('z:'+str(n+2))
    if not n:return Poly(1,*z)
    x=symbols('x:'+str(n+2));u=x[-1]
    # Coordinates z_j = u + x_j + ... + x_n; deleting i sets x_i=0.
    extended={}
    prev=gap_polynomial(n-1)
    for i in range(n+1):
        y=[u+sum(x[k] for k in range(j,n+1) if k!=i) for j in range(n+2) if j!=i+1]
        # Q(y^2) implements doubling of the gap scale.
        yp=[Poly(t,*x) for t in y]
        full=Poly(0,*x)
        for powers,coeff in prev.terms():
            term=Poly(coeff,*x)
            for k,a in enumerate(powers):term*=yp[k]**(2*a+int(k!=i))
            full+=term
        for m,c in full.terms():
            if m in extended:assert c==extended[m]
            extended[m]=c
    # The common face values were pasted in the difference coordinates.
    y=[Poly(z[k]-z[k+1],*z) for k in range(n+1)]+[Poly(z[-1],*z)]
    ans=Poly(0,*z)
    for m,c in extended.items():
        term=Poly(c,*z)
        for k,a in enumerate(m):term*=y[k]**a
        ans+=term
    return ans

def check(n):
    p=gap_polynomial(n);M=(1<<(n+1))-2
    chain={}
    for gaps,c in p.terms():
        v=tuple(i+sum(gaps[:i+1]) for i in range(n+1))
        assert len(set(v))==len(v) and 0<=v[0]<=v[-1]<=M and sum(gaps)==M-n
        chain[v]=int(c)
    assert sum(chain.values())==1
    counts={}
    for m in range(n+1):
        current=None
        for subset in combinations(range(n+1),m+1):
            projected=Counter()
            for v,c in chain.items():projected[tuple(v[i] for i in subset)]+=c
            projected={k:v for k,v in projected.items() if v}
            if current is not None:assert current==projected
            current=projected
        h=(1<<(n-m))-1
        for v in current:
            gaps=[v[0],*[b-a-1 for a,b in zip(v,v[1:])],M-v[-1]]
            assert min(gaps)>=h
        counts[m]=len(current)
        if m==0:assert current=={((1<<n)-1,):1}
    return dict(n=n,least_target=M,restriction_supports=counts,integer_coefficients=list(sorted(set(chain.values()))))
print(json.dumps([check(n) for n in range(4)],indent=2))
