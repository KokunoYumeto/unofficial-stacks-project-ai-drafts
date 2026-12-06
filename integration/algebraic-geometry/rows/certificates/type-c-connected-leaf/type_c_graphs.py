"""Exhaust the connected three-vertex three-edge leaf types and their type-C actions."""
from itertools import product,permutations
from collections import Counter,defaultdict

def connected(edges):
    reach={0}
    for _ in range(3):
        for v,w in edges:
            if v in reach or w in reach:reach.update((v,w))
    return len(reach)==3

def canon(edges):
    return min(tuple(sorted((perm[v],perm[w]) for v,w in edges)) for perm in permutations(range(3)))

def endomorphisms(edges):
    for v in product(range(3),repeat=3):
        core=tuple(2*v[k]+label for k in range(3) for label in range(2))
        targets=[]
        for u,w in edges:
            i,j=v[u],v[w]
            states=[k+6 for k,p in enumerate(edges) if p==(i,j)]
            if i==j:states.extend((2*i,2*i+1))
            targets.append(states)
        for e in product(*targets): yield core+e

def comp(f,g):return tuple(f[i] for i in g)

def verify():
    graphs={canon(es) for es in product(list(product(range(3),repeat=2)),repeat=3) if connected(es)}
    counts=Counter()
    for es in sorted(graphs):
        counts['graph isomorphism types']+=1
        end=list(endomorphisms(es));counts['endomorphisms']+=len(end)
        idem=[f for f in end if comp(f,f)==f]
        for a in idem:
            V=set(a);r=len(V & set(range(6)))//2
            if len(V)-2*r!=r-1:continue
            counts['tree retractions']+=1
            small=[p for p in idem if comp(a,p)==comp(p,a)==p]
            pins=defaultdict(list)
            for p in small:pins[frozenset(p)].append(p)
            for b in end:
                if comp(a,b)!=b:continue
                p0=comp(b,a)
                if comp(b,b)!=p0 or p0 not in small:continue
                for p1 in pins[frozenset(p0)]:
                    if p0==p1:continue
                    if not all(comp(p,b)==p0 and comp(b,p)==p for p in (p0,p1)):continue
                    counts[f'valid actions with distinct minimal maps, r={r}']+=1
                    assert b==p0 and comp(a,b)==comp(b,a)
    return dict(counts)
if __name__=='__main__':print(verify())
