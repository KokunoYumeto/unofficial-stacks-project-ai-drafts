"""Finite checks for the character partition and the extremal theta-family counts."""
import json
from itertools import product, combinations
from pathlib import Path

def fermat(p):
    characters={(i,j) for i in range(1,p) for j in range(1,p) if (i+j)%p}
    forms={(i,j) for i,j in characters if i+j < p}
    assert forms | {((-i)%p,(-j)%p) for i,j in forms} == characters
    blocks=[{(i,a*i%p) for i in range(1,p)} for a in range(1,p-1)]
    assert set.union(*blocks)==characters and sum(map(len,blocks))==len(characters)
    # On a character the sum of all deck transformations of H_a is p if
    # its linear functional vanishes and is 0 otherwise (geometric sum).
    for i,j in characters:
        assert sum(p for a in range(1,p-1) if (j-a*i)%p==0)==p
    return dict(p=p,genus=len(forms),slopes=len(blocks))

def theta(g):
    group=range(1<<g)
    odd={(a,b) for a,b in product(group,repeat=2) if (a&b).bit_count()%2}
    slices=[{(a,b) for a in group if (a&b).bit_count()%2} for b in range(1,1<<g)]
    assert set.union(*slices)==odd and all(len(s)==1<<(g-1) for s in slices)
    if g==2:
        families=[{p} for p in odd]+[set(x) for x in combinations(odd,2)]
        exact=0
        for cover in combinations(families,3):
            union=set.union(*cover)
            missed=len(odd-union)
            assert missed==sum(2-len(a) for a in cover)+sum(sum(pt in a for a in cover)-1 for pt in union)
            if not missed:
                assert sum(len(x) for x in cover)==len(union) and all(len(a)==2 for a in cover)
                exact+=1
        assert exact==15
    return dict(g=g,odd=len(odd),slice_size=len(slices[0]),slices=len(slices))

primes=[p for p in range(3,80,2) if all(p%d for d in range(2,int(p**.5)+1))]
results={'fermat':[fermat(p) for p in primes],'theta':[theta(g) for g in range(1,8)]}
Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
