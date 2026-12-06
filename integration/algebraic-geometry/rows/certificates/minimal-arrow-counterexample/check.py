"""Exhaustion of the three-interior-colour slices possible with at most 15 arrows.
Labels intentionally overapproximate possible finite categories; see proof.
"""
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
C=Counter()


def powers(s,k):return list(combinations(s,k))


@lru_cache(maxsize=None)
def structure(rel):
    N=len(rel);v=tuple(range(N))
    le=lambda a,b:bool(rel[a] & (1<<b))
    lower=tuple(tuple(u for u in v if le(u,a)) for a in v)
    idx={e:i for i,e in enumerate((a,b) for a in v for b in v if a<b and le(a,b))}
    fixed={(a,a) for a in v}
    chains=[(a,b,c) for a,b in idx for c in v if b<c and le(b,c)]
    tri=[(1<<idx[a,b])|(1<<idx[b,c])|(1<<idx[a,c]) for a,b,c in chains]
    intervals={(a,b):tuple(x for x in v if le(a,x) and le(x,b)) for a,b in idx}
    meet={}
    for a in v:
        for b in v:
            low=set(lower[a]) & set(lower[b])
            maxima=[x for x in low if all(le(t,x) for t in low)]
            if not maxima:return None
            meet[a,b]=maxima[0]
    pull={t:{(a,b):(meet[t,a],meet[t,b]) for a,b in idx} for t in v}
    return v,idx,fixed,tri,intervals,meet,pull,lower


def labellings(col,rel):
    v,idx,fixed,tri,_,_,_,_=structure(rel)
    groups={}
    for edge,j in idx.items():
        a,b=edge
        if a==0 and b<v[-1]:key=('frombottom',col[b])
        else:key=('edge',a,b)
        groups[key]=groups.get(key,0)|(1<<j)
    # Uniform weak bottom arrows per source-domain colour. All remaining
    # flags can vary independently, even if an ambient composition would tie them.
    bits=[0]
    for g in groups.values():bits+=[n|g for n in bits]
    for n in bits:
        C['raw_weak_labellings']+=1
        if all((n&t).bit_count()!=2 for t in tri):
            yield fixed|{e for e,j in idx.items() if n&(1<<j)}


def diagram(rel,W,limit=None):
    v,idx,fixed,tri,intervals,meet,pull,lower=structure(rel)
    base=v[-1] if limit is None else limit
    U=lower[base]
    weak={(a,b) for a,b in W if b in U}
    f={t for t in U if all((meet[t,a],meet[t,b]) in weak for a,b in weak)}
    return U,weak,f


def obstruction(rel,U,W,F):
    v,idx,fixed,tri,intervals,meet,pull,lower=structure(rel)
    unseen=set(U)
    while unseen:
        comp={next(iter(unseen))}
        frontier=list(comp)
        while frontier:
            x=frontier.pop()
            y={b for a,b in W if a==x}|{a for a,b in W if b==x}
            frontier.extend(y-comp);comp|=y
        unseen-=comp
        if not comp&F and all(not(set(I)-comp) for (a,b),I in intervals.items() if a in comp and b in comp):return True
    return False


def coaugment(rel,W,F):
    v,idx,*_=structure(rel)
    choices=[[f for f in F if (z,f) in W] for z in v]
    for R in product(*choices):
        if all(rel[R[a]] & (1<<R[b]) for a,b in idx) and all((R[a],R[b]) in W for a,b in W):return True
    return False


def orders():
    for m in product(range(1,5),repeat=3):
        spare=6-sum(m)
        if spare<0:continue
        col=(-2,)+tuple(i for i,a in enumerate(m) for _ in range(a))+(3,)
        N=len(col);D=tuple(tuple(j for j,x in enumerate(col) if x==i) for i in range(3))
        pairs=((0,1),(0,2),(1,2))
        for sizes in product(range(spare+1),repeat=3):
            if sum(sizes)>spare:continue
            choices=[]
            for (i,j),l in zip(pairs,sizes):
                options=list(combinations(D[i],l))
                choices.extend((b,options) for b in D[j])
            for selected in product(*(x[1] for x in choices)):
                edges={(a,b) for (b,_),z in zip(choices,selected) for a in z}
                if any((a,c) not in edges for a,b in edges for x,c in edges if x==b):continue
                rel=tuple(sum(1<<b for b in range(N) if a==0 or b==N-1 or a==b or (a,b) in edges) for a in range(N))
                if structure(rel) is not None:yield col,rel


def main():
    seen=set()
    for col,rel in orders():
        if (col,rel) in seen:continue
        seen.add((col,rel));C['coloured_meet_orders']+=1
        for W in labellings(col,rel):
            C['two_of_three']+=1
            v,w,F=diagram(rel,W)
            if any(obstruction(rel,*diagram(rel,W,z)) for z in v):C['axiom_a_contradicted']+=1;continue
            if coaugment(rel,w,F):C['universal_coaugmentations']+=1;continue
            if any(any((structure(rel)[5][a,t],structure(rel)[5][b,t]) not in w0 for a,b in w0 if a in f and b in f for t in vs) for vs,w0,f in (diagram(rel,W,z) for z in v)):
                C['axiom_b_contradicted']+=1;continue
            C['undecided']+=1
            if C['undecided']<15:print('undecided',col,rel,sorted(w),F,flush=True)
    print(json.dumps(C,indent=2,sort_keys=True),flush=True)

if __name__=='__main__':main()
