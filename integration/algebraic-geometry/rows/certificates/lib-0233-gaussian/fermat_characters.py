"""Trace the integral Fermat-surface divisor squares over exact number fields."""
from collections import Counter
from functools import reduce
from itertools import combinations_with_replacement
from math import gcd
import sympy as s

x=s.symbols("x")
units12=(1,5,7,11)
counts=Counter()
paired=0
for a in combinations_with_replacement(range(1,12),4):
    if any(sum(t*v%12 for v in a)!=24 for t in units12):continue
    if a[0]+a[-1]==a[1]+a[2]==12:
        paired+=1
        continue
    common=reduce(gcd,(*a,12))
    m=12//common
    f=s.Poly(s.cyclotomic_poly(m,x),x,domain=s.QQ)
    ring=lambda z:s.Poly(z,x,domain=s.QQ).rem(f)
    z=ring(1)
    for v in a:z=(z*ring(1-x**(v//common))).rem(f)
    derivative=f.diff()
    conjugate=ring(sum(c*x**((-j[0])%m) for j,c in derivative.terms()))
    inverse=s.invert((z*derivative*conjugate).rem(f),f)
    trace=sum((ring(sum(c*x**((j[0]*t)%m) for j,c in inverse.terms()))
               for t in range(m) if gcd(t,m)==1),ring(0))
    assert trace.degree()==0
    counts[m,m**3*trace.TC()]+=1
print(paired,sorted(counts.items()))
assert paired==21 and counts=={(6,24):2,(12,144):4,(12,192):2,(12,288):8}
