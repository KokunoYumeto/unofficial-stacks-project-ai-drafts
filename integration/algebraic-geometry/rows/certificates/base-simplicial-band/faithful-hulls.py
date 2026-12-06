"""Deterministic reconstruction of all 101 ordinary actor-image classes of size at most 11."""
from itertools import combinations, permutations,product
from collections import Counter
import json
from pathlib import Path
r=range(3); s=range(2)
maps=list(product(product(r,repeat=3),product(s,repeat=2)))
def compose(f,g):
    return tuple(f[i] for i in g)
mul=[[maps.index((compose(f,h),compose(k,g))) for h,k in maps] for f,g in maps]
def inverse(f):return tuple(f.index(i) for i in range(len(f)))
conjugations=[]
for a,b in product(permutations(r),permutations(s)):
    conjugations.append([maps.index((compose(a,compose(f,inverse(a))),compose(b,compose(g,inverse(b))))) for f,g in maps])
def canon(z):return min(tuple(sorted(table[i] for i in z)) for table in conjugations)
base={i for i,(f,g) in enumerate(maps) if len(set(f))==len(set(g))==1}
base.add(maps.index((tuple(r),tuple(s))))
t=(0,0,1)
admissible={i for i,(f,g) in enumerate(maps) if all(t[f[j]]-t[f[0]]==(g[1]-g[0])*t[j] for j in r)}
assert len(base)==7 and len(admissible)==24 and base<=admissible
claimed=[1,5,16,29,50]; counters=[];allclasses=[]
for j in range(5):
    classes=set();closed=0;tested=0
    for extra in combinations(sorted(admissible-base),j):
        z=base|set(extra);tested+=1
        if any(mul[h][k] not in z for h,k in product(z,repeat=2)):continue
        closed+=1;classes.add(canon(z))
    if j==1:
        z=base|{maps.index(((2,1,0),(1,0)))}
        assert all(mul[h][k] in z for h,k in product(z,repeat=2))
        classes.add(canon(z))
    assert len(classes)==claimed[j]
    counters.append(dict(order=7+j,subsets=tested,closed=closed,total_ordinary_classes=len(classes)))
    for z in sorted(classes):
        allclasses.append(dict(actors=[maps[h] for h in z],multiplication=[[z.index(mul[h][k]) for k in z] for h in z]))
assert [q['closed'] for q in counters]==[1,11,47,105,165]
out=dict(meaning='Faithful actor-image monoids with positive H2 and 3 by 2 rectangular minimal band. Source monoids need not act faithfully. Tables use simultaneous row/column permutations; anti-isomorphism is not imposed.',counts=counters,classes=allclasses)
Path(__file__).with_name('faithful-hulls.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
print(counters)
