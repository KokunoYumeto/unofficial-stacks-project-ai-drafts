"""Enumerate the ordinary effectivity triples and Fermat-24 four-slot characters."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import gcd

def translate(mask,t):
    return sum(((mask>>(x^t))&1)<<x for x in range(8))
factors={'B':[translate(23,t) for t in range(8)],'1':[240,15],'2':[204,51]}
counts=Counter()
for subset in combinations([(f,v) for f,vs in factors.items() for v in vs],3):
    key=''.join(sorted(f for f,v in subset))
    u,v,w=(v for f,v in subset)
    eff=(u&v&w)==0 and (u|v|w)==255
    bal=255 in (u^v,v^w,w^u)
    counts[key,0]+=1
    counts[key,1]+=int(bal)
    counts[key,2]+=int(eff and not bal)
expected={'BBB':(56,24,0),'1BB':(56,8,12),'2BB':(56,8,12),
          '11B':(8,8,0),'22B':(8,8,0),'12B':(32,0,8),'112':(2,2,0),'122':(2,2,0)}
assert all(tuple(counts[key,j] for j in range(3))==value for key,value in expected.items())
def character(row):
    out=0
    for j in range(1,24):
        if gcd(j,24)!=1:continue
        x=4*(j%4==3)+2*(j%8 in (5,7))+(j%3==2)
        if sum((j*b)%24 for b in row)==48:out|=1<<x
    return out
masks={character([a,b,(-a-b)%24]) for a in range(1,24) for b in range(1,24) if (a+b)%24}
assert masks=={15,23,43,51,77,85,105,113,142,150,170,178,204,212,232,240}
tuples={q for q in combinations_with_replacement(sorted(masks),4)
        if all(sum((v>>x)&1 for v in q)==2 for x in range(8))}
extra={q for q in tuples if not any(a^b==255 for a,b in combinations(q,2))}
assert (len(tuples),len(extra))==(60,24)
rows=[(23,18,3),(23,20,21),(23,23,21),(23,23,20),(23,19,2),(22,15,18)]
orbits=[]
for a,b,c in rows:
    edge_rows=[(a,b,-a-b),(-a,c,a-c),(-b,-c,b+c),(a+b,c-a,-b-c)]
    assert all(all(e%24 for e in r) and sum(r)%24==0 for r in edge_rows)
    q=[character(r) for r in edge_rows]
    orb={tuple(sorted(translate(v,t) for v in q)) for t in range(8)}
    assert len(orb)==4
    orbits.append(orb)
assert set.union(*orbits)==extra
print('8 triple profiles, 16 masks, 60 balanced four-slot types, 6 flow-orbits for the 24 exceptional types.')
