"""Schreier–Sims computation directly on all generating pairs of A4."""
from collections import Counter
from itertools import permutations
from sympy.combinatorics import Permutation, PermutationGroup

perms=list(permutations(range(4)))
identity=tuple(range(4))
def compose(g,h):
    return tuple(g[i] for i in h)
def inverse(g):
    return tuple(g.index(i) for i in range(4))
def conjugate(g,h):
    return compose(compose(g,h),inverse(g))
def group_of(g,h):
    seen={identity}
    pending=[identity]
    while pending:
        t=pending.pop()
        for u in (g,h):
            v=compose(t,u)
            if v not in seen:
                pending.append(v)
                seen.add(v)
    return seen
def order(g):
    t=g
    for n in range(1,13):
        if t==identity: return n
        t=compose(t,g)
even=[g for g in perms if not sum(g[i]>g[j] for i in range(4) for j in range(i+1,4))%2]
epimorphisms=[(a,b) for a in even for b in even if len(group_of(a,b))==12]
counts=Counter((order(a),order(b),order(compose(a,b))) for a,b in epimorphisms)
assert counts=={(3,3,2):24,(3,2,3):24,(2,3,3):24,(3,3,3):24}
for actors,expected in [([identity],110592),(even,48),(perms,24)]:
    def canonical(a,b):
        return min((conjugate(g,a),conjugate(g,b)) for g in actors)
    domain=sorted({canonical(a,b) for a,b in epimorphisms})
    ix={p:i for i,p in enumerate(domain)}
    ops=[lambda a,b:(inverse(a),b),lambda a,b:(inverse(b),inverse(a)),lambda a,b:(b,compose(inverse(b),inverse(a)))]
    generators=[Permutation([ix[canonical(*op(a,b))] for a,b in domain]) for op in ops]
    actual=PermutationGroup(generators).order()
    assert actual==expected
    print(len(domain),actual)
