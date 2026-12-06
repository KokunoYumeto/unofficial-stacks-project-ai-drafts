"""Pointwise checks in all topologically labelled posets through five vertices."""
from collections import Counter
from itertools import combinations,product
import json
stats=Counter()
def posets(k):
    edges=list(combinations(range(k),2));identity={(x,x) for x in range(k)}
    for flags in product([False,True],repeat=len(edges)):
        le=identity|{e for e,flag in zip(edges,flags) if flag}
        if all((x,z) in le for x,y in le for t,z in le if t==y):
            yield le

def paths(k,le,u,v,a,n):
    paths=[(a,)]
    for _ in range(n):
        paths=[p+(back,next_) for p in paths for back in ([p[-1],u] if p[-1]==v else [p[-1]])
               for next_ in range(k) if (back,next_) in le]
    groups=[[] for _ in range(k)]
    for p in paths:groups[p[-1]].append(p)
    return groups

def test(k,le,u,v,a,b,n,paths):
    def ple(p,q):return all(xy in le for xy in zip(p,q))
    permitted={(p,q) for p in paths for q in paths if ple(p,q)}
    direct=(a,b) in le
    detour=(a,v) in le and (u,b) in le
    merges=(a,u) in le or (v,b) in le
    expected=int(direct)+int(detour)-int(direct and detour and merges)
    components=[]
    rest=set(paths)
    while rest:
        p=rest.pop();component={p};front=[p]
        while front:
            q=front.pop()
            neighbors={r for r in rest if (q,r) in permitted or (r,q) in permitted}
            component.update(neighbors);front.extend(neighbors);rest.difference_update(neighbors)
        components.append(component)
    assert len(components)==expected,(le,u,v,a,b,n,len(components),expected)
    for c in components:
        # Find a cone vertex directly where possible.
        if any(all((p,q) in permitted for q in c) or all((q,p) in permitted for q in c) for p in c):
            stats['extremal_cones']+=1;continue
        r={}
        for p in c:
            resets=[i for i in range(1,2*n,2) if p[i-1]==v and p[i]==u]
            assert resets and resets[0]>=3
            j=resets[0]
            r[p]=p[:2]+(v,)*(j-2)+p[j:]
            assert r[p] in c and ple(p,r[p])
        assert all(ple(r[p],r[q]) for p in c for q in c if (p,q) in permitted)
        image=set(r.values())
        assert all(r[p]==p for p in image)
        assert any(all((least,q) in permitted for q in image) for least in image)
        stats['closure_cones']+=1
    stats['fixed_endpoint_posets']+=1
    stats['paths']+=len(paths);stats['pointwise_comparisons']+=len(permitted)
    stats['cases_with_two_components']+=(expected==2)

if __name__=='__main__':
    for k in range(2,6):
        for le in posets(k):
            stats['posets']+=1
            for u,v in le:
                if u==v:continue
                stats['marked_posets']+=1
                for n in ([2,3] if k<=4 else [2]):
                    for a in range(k):
                        chains=paths(k,le,u,v,a,n)
                        for b,group in enumerate(chains):test(k,le,u,v,a,b,n,group)
    print(json.dumps(stats,indent=2,sort_keys=True))
