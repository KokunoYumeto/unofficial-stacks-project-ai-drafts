"""Unrestricted identity-fixed monoid words, ordinary and opposition classes."""
from itertools import product, permutations
import hashlib
import json
import sys
from pathlib import Path

def enumerate_words(n):
    raw=tuple(range(n))
    law=[-1] * (n*n)
    for i in raw:
        law[i]=law[i*n]=i
    triples=list(product(raw[1:], repeat=3))
    def recurse(T):
        while True:
            changed=False
            for a,b,c in triples:
                ab,bc=T[a*n+b],T[b*n+c]
                if ab < 0 or bc < 0:
                    continue
                i,j=ab*n+c,a*n+bc
                v,w=T[i],T[j]
                if v==w:
                    continue
                if min(v,w)>=0:
                    return
                T[i]=T[j]=max(v,w)
                changed=True
            if not changed:
                break
        if -1 not in T:
            yield tuple(T)
            return
        idx=T.index(-1)
        for v in raw:
            U=T.copy()
            U[idx]=v
            yield from recurse(U)
    labelled=set(recurse(law))
    perms=[(0,)+p for p in permutations(raw[1:])]
    inverses=[tuple(sorted(raw,key=p.__getitem__)) for p in perms]
    maps=[(p,tuple(x*n+y for x,y in product(inv,repeat=2))) for p,inv in zip(perms,inverses)]
    def orbit(T):
        return {tuple(p[T[k]] for k in indices) for p,indices in maps}
    rest=labelled.copy()
    classes=set()
    while rest:
        T=next(iter(rest))
        eq=orbit(T)
        assert eq<=rest
        classes.add(min(eq))
        rest-=eq
    opposition=set()
    for T in classes:
        TT=tuple(T[y*n+x] for x,y in product(raw,repeat=2))
        opposition.add(min(T,min(orbit(TT))))
    words=sorted(''.join(map(str,T)) for T in classes)
    data=''.join(w+'\n' for w in words).encode('ascii')
    return len(labelled),len(classes),len(opposition),hashlib.sha256(data).hexdigest()

if __name__=='__main__':
    for n in range(1,int(sys.argv[1])+1):
        print(n,*enumerate_words(n),flush=True)
