"""Independent finite checks for two relative modular-group constructions."""
from collections import Counter
from itertools import combinations, permutations, product
import json


def then(g, h):
    return tuple(g[i] for i in h)


def alternating(p):
    return sum(a>b for a,b in combinations(p,2)) % 2 == 0


def canonical(matrix):
    return min(tuple(x % 12 for x in matrix), tuple(-x % 12 for x in matrix))


def multiply(left, right):
    a,b,c,d = left
    e,f,g,h = right
    return canonical((a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))


def modular():
    unit = canonical((1,0,0,1))
    B = canonical((9,4,8,9))
    S = canonical((0,-1,1,0))
    T = canonical((1,1,0,1))
    elements = {canonical((a,b,c,d)) for a,b,c,d in product(range(12), repeat=4)
                if (a*d-b*c)%12 == 1}
    pure = {g for g in elements if tuple(x%2 for x in g)==(1,0,0,1)}
    orbit = {unit}
    current = T
    while current not in orbit:
        orbit.add(current)
        current = multiply(T,current)
    B2 = multiply(B,B)
    # The order-two sign at 3 and the identity at 4 use the actual matrix
    # before quotienting by the simultaneous global sign.
    raw = (9,4,8,9)
    assert tuple(x%4 for x in raw) == (1,0,0,1)
    assert tuple(x%3 for x in raw) == (0,1,2,0)
    assert B2 == canonical((5,0,0,5)) != unit
    assert multiply(B2,B2) == unit and multiply(B,S) == multiply(S,B)
    assert (len(elements),len(pure),len(orbit)) == (576,96,12)
    return dict(group=len(elements),pure=len(pure),cusp_orbit=len(elements)//len(orbit),
                B_square=B2,B_order=4)


def tripods():
    A5 = {g for g in permutations(range(5)) if alternating(g)}
    ident=tuple(range(5))
    gen=(1,2,3,4,0)
    subs={ident}
    t=gen
    while t not in subs:
        subs.add(t)
        t=then(gen,t)
    cosets={frozenset(then(g,s) for s in subs) for g in A5}
    normalizer={g for g in A5 if {then(g,s) for s in subs} == {then(s,g) for s in subs}}
    second=normalizer-subs
    base=[subs,second]
    pairs=Counter(frozenset(frozenset(then(g,s) for s in c) for c in base) for g in A5)
    assert len(cosets)==12 and len(normalizer)==10 and len(pairs)==6 and set(pairs.values())=={10}
    shadows=Counter(sum(m for pair,m in pairs.items() if pair<=frozenset(t))%7
                    for t in combinations(cosets,3))
    eps=1
    for j in range(1,7):
        eps=eps*pow(1-pow(16,j,29),j*j,29)%29
    assert eps==21 and pow(eps,4,29)==7
    # Coordinates of (D(X), D(Y)) on the independent free Lie basis
    # [X,[X,[X,Y]]], [Y,[X,[X,Y]]], [Y,[Y,[X,Y]]], in F_7.
    inner={tuple(t%7 for t in (-a,-b,0,0,-a,-b)) for a,b in product(range(7),repeat=2)}
    seed=(0,-1,0,0,1,0)
    d13=(-1,-1,0,0,0,0)
    d23=(0,0,0,0,1,1)
    difference=lambda v,w:tuple((a-b)%7 for a,b in zip(v,w))
    assert difference(seed,(0,)*6) not in inner
    assert all(difference(s,seed) in inner for s in (d13,d23))
    assert dict(shadows)=={0:160,3:60}
    return dict(cusps=len(cosets),pair_multiplicities=sorted(pairs.values()),tripod_trace=dict(shadows),
                kummer_residue=eps,kummer_residue_fourth=pow(eps,4,29),degree_three_inner_space=len(inner))

print(json.dumps(dict(level_twelve=modular(),icosahedral=tripods()),sort_keys=True,indent=2))
