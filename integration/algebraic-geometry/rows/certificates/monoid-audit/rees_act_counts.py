"""Enumerate literal acts and relabelling orbits of two specified Rees monoids."""
from itertools import product, permutations
from collections import Counter

def acts(n,b):
    X=tuple(range(n))
    found=set()
    for E in product(X,repeat=n):
        if any(E[E[x]]!=E[x] for x in X):
            continue
        U=tuple(x for x in X if E[x]==x)
        outside=tuple(x for x in X if E[x]!=x)
        for perm in permutations(U):
            sig=dict(zip(U,perm))
            if any(sig[sig[u]]!=u for u in U):
                continue
            H=tuple(sig[v] for v in E)
            target=H if b else E
            for choices in product(*[tuple(x for x in X if E[x]==u) for u in U]):
                section=dict(zip(U,choices))
                B=tuple(section[v] for v in E)
                A=list(range(n))
                for values in product(U,repeat=len(outside)):
                    for x,v in zip(outside,values):
                        A[x]=v
                    if all(A[B[x]]==target[x] for x in X):
                        found.add((E,H,tuple(A),B))
    return found

def orbits(n,records):
    remaining=records.copy()
    hist=Counter()
    while remaining:
        t=next(iter(remaining))
        orbit=set()
        for p in permutations(range(n)):
            inverse=sorted(range(n),key=p.__getitem__)
            moved=tuple(tuple(p[F[i]] for i in inverse) for F in t)
            orbit.add(moved)
        assert orbit<=remaining
        remaining.difference_update(orbit)
        hist[len(set(t[0]))]+=1
    return sorted(hist.items())

if __name__=='__main__':
    for b in (0,1):
        for n in (4,5):
            records=acts(n,b)
            H=orbits(n,records)
            print(b,n,len(records),sum(v for _,v in H),sorted(Counter(len(set(a[0])) for a in records).items()),H)
