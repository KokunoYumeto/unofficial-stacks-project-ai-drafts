"""Classify every relative poset of cardinality at most four, with independent labels."""
from collections import Counter
from itertools import combinations,permutations,product
import json
def all_posets(k):
    pairs=list(combinations(range(k),2))
    for flags in product([0,1],repeat=len(pairs)):
        e={p for p,f in zip(pairs,flags) if f}
        if all((a,d) in e for a,b in e for c,d in e if b==c):
            yield e

def method(obj,edges,weak):
    if not any(b==c for a,b in edges for c,d in edges):
        return 'graph'
    covers={(a,b) for a,b in edges if not any((a,z) in edges and (z,b) in edges for z in obj)}
    for a,b in covers & weak:
        down={u for u,v in covers if v==b}
        up={v for u,v in covers if u==a}
        assert len(down)==1 or len(up)==1
        x=b if len(down)==1 else a
        smaller={v for v in obj if v!=x}
        method(smaller,{e for e in edges if x not in e},{e for e in weak if x not in e})
        return 'weak beat point'
    if len(weak)<2:return 'zero or one marking'
    height4=any(b==c and d==e for a,b in edges for c,d in edges for e,f in edges)
    if height4:
        chain=sorted(obj,key=lambda x:sum((i,x) in edges for i in obj))
        assert weak=={(chain[0],chain[2]),(chain[1],chain[3])}
        return 'overlapping marked composites in a chain'
    assert len(obj)==4 and len(weak)==2
    starts={a for a,b in weak};ends={b for a,b in weak}
    assert len(starts)==1 or len(ends)==1
    # There is just one remaining point, strictly between each pair of marked endpoints.
    other,=obj-starts-ends
    assert all((a,other) in covers and (other,b) in covers for a,b in weak)
    return 'fork with both composites marked'

def canonical(k,edges,weak):
    return min(tuple(sorted((s[a],s[b],int((a,b) in weak)) for a,b in edges)) for s in permutations(range(k)))

def main():
    tally=Counter();labelled=Counter();by_size=Counter();seen=set()
    for k in range(1,5):
        for e in all_posets(k):
            es=sorted(e)
            for bits in product([0,1],repeat=len(es)):
                w={p for p,f in zip(es,bits) if f}
                if any(sum(z in w for z in [(a,b),(c,d),(a,d)])==2 for a,b in e for c,d in e if b==c):
                    continue
                branch=method(set(range(k)),e,w)
                labelled[branch]+=1
                key=(k,canonical(k,e,w))
                if key not in seen:
                    seen.add(key);tally[branch]+=1;by_size[k]+=1
    return {'labelled':dict(labelled),'isomorphism_types':dict(tally),'types_by_number_of_objects':dict(by_size)}
if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
