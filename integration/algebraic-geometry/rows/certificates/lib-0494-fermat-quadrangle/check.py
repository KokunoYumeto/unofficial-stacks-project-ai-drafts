"""Independent exact enumeration of the labelled cohomology support in degree 24."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import gcd
import json

def bits(j):
    return 4 * (j % 4 == 3) + 2 * (j % 8 in (5,7)) + (j % 3 == 2)
units=sorted((j for j in range(24) if gcd(j,24)==1),key=bits)
assert list(map(bits,units))==list(range(8))

def mask(t):
    assert all(t) and sum(t)%24==0
    return sum(1<<i for i,j in enumerate(units) if sum(j*a%24 for a in t)==48)

def flip(v,h):
    return sum(((v>>(i^h))&1)<<i for i in range(8))

def fourflow(x,y,z):
    return tuple(tuple(a%24 for a in v) for v in [(x,y,-x-y),(-x,z,x-z),(-y,-z,y+z),(x+y,-x+z,-y-z)])

def quartet(f):
    return tuple(sorted(mask(t) for t in f))

def balanced(t):
    return all(sum((v>>i)&1 for v in t)==2 for i in range(8))

masks=Counter(mask((a,b,(-a-b)%24)) for a,b in product(range(1,24),repeat=2) if (a+b)%24)
assert sum(masks.values())==506 and len(masks)==16
theory=set(t for t in combinations_with_replacement(sorted(masks),4) if balanced(t))
paired={t for t in theory if any(255-v in t for v in t)}
assert (len(theory),len(paired))==(60,36)
by_type=Counter()
for x,y,z in product(range(1,24),repeat=3):
    f=fourflow(x,y,z)
    if all(all(t) for t in f):
        by_type[quartet(f)]+=1
assert sum(by_type.values())==23*22*21
assert set(by_type)<=theory and theory-paired<=set(by_type)
exceptional=theory-paired
groups={}
for q in sorted(exceptional):
    orb=sorted({tuple(sorted(flip(m,h) for m in q)) for h in range(8)})
    assert len(orb)==4 and set(orb)<=exceptional
    groups[str(orb[0])]=sorted((list(t),by_type[t]) for t in orb)
assert len(groups)==6
witness=[((15,51,212,232),(23,18,3)),((23,105,170,212),(23,23,20)),((15,85,178,232),(23,20,21)),((23,105,178,204),(23,19,2)),((15,105,178,212),(23,23,21)),((23,113,170,204),(22,15,18))]
assert all(quartet(fourflow(*v))==t for t,v in witness)
assert len({min(tuple(sorted(flip(m,h) for m in t)) for h in range(8)) for t,_ in witness})==6
# For arbitrary m, field arithmetic is unnecessary: each exclusion is equality of residues.
m_counts={}
for m in range(3,41):
    c=sum(1 for x,y,z in product(range(1,m),repeat=3) if (x+y)%m and (z+y)%m and x!=z)
    assert c==(m-1)*(m-2)*(m-3)
    m_counts[m]=c
# Each of the eight decomposition groups has an independent averaged-mask lifting test in four slots.
avg_results={}
for h in range(8):
    def average(m): return tuple(((m>>i)&1)+((m>>(i^h))&1) for i in range(8))
    images=sorted({average(m) for m in masks})
    all_bal={t for t in combinations_with_replacement(images,4) if all(sum(c)==4 for c in zip(*t))}
    projected={tuple(sorted(average(m) for m in t)) for t in theory}
    assert projected==all_bal
    avg_results[units[h]]=[len(images),len(all_bal)]
out={'character_lines_per_curve':sum(masks.values()),'support':sum(by_type.values()),
     'full_H1_fourfold_dimension':506**4,'represented_quartets':len(by_type),
     'exceptional_flow_count':sum(by_type[q] for q in exceptional),'algebraically_paired_quartets_represented':len(set(by_type)&paired),
     'exceptional_orbits_and_flow_multiplicities':groups,'averaged_quartets_by_prime_class':avg_results,'all_moduli_3_to_40':m_counts}
print(json.dumps(out,indent=2,sort_keys=True))
