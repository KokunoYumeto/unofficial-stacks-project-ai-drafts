"""An independent census of all union-closed labelled families on up to 4 points."""
from collections import Counter
from itertools import permutations
from functools import cache
import sympy as sp

x=sp.Symbol('x')
@cache
def flags(profile):
    poly=sp.Poly(sum(a*x**i for i,a in enumerate(profile)),x)
    factors=sp.factor_list(poly)[1]
    disc=all(f.as_expr()==x or f.is_cyclotomic for f,_ in factors)
    return disc,disc and profile[0]!=0
for n in range(1,5):
    size=1<<n
    orbits=set()
    perms=[[sum(1<<p[i] for i in range(n) if a&(1<<i)) for a in range(size)] for p in permutations(range(n))]
    counts=Counter()
    profiles=set()
    for mask in range(1<<(size-1),1<<size):
        if mask.bit_count()<2 or mask in orbits: continue
        members=[a for a in range(size) if mask&(1<<a)]
        if any(not(mask&(1<<(a|b))) for i,a in enumerate(members) for b in members[:i]): continue
        orbits.update(sum(1<<p[a] for a in members) for p in perms)
        coord=[sum(bool(a&(1<<i)) for a in members) for i in range(n)]
        assert 2*max(coord)>=len(members)
        balance=2*sum(coord)-n*len(members)
        profile=tuple(sum(a.bit_count()==j for a in members) for j in range(n+1));profiles.add(profile)
        disc,circle=flags(profile)
        for key,z in [('classes',1),('disc',disc),('circle',circle),('negative',balance<0),('zero',balance==0)]: counts[key]+=z
    print(n,counts['classes'],len(profiles),counts['disc'],counts['circle'],counts['negative'],counts['zero'])
