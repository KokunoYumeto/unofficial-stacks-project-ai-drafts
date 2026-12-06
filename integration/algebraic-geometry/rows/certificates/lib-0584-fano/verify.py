"""Check deposited Fano measures with integer arithmetic and compute mass ideals."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import reduce
from math import gcd
from operator import xor
from pathlib import Path
import json
here=Path(__file__).resolve().parent
def bezout(a,b):
    if b==0:return (a,1,0) if a>=0 else (-a,-1,0)
    g,s,t=bezout(b,a%b)
    return g,t,s-(a//b)*t
def linear(c,x):return reduce(xor,(v for i,v in enumerate(c) if (x>>i)&1),0)
def dot(i,j):return (i&j).bit_count()%2
def support(weights):return {k:v for k,v in weights.items() if v}
first=list(permutations(range(1,8)))
group=[tuple(linear(b,x) for x in range(1,8)) for b in permutations(range(1,8),3) if b[0]^b[1]!=b[2]]
assert len(set(group))==168
second=list(dict.fromkeys(v for c in product(range(8),repeat=4) if len(set(v:=tuple(t for x in range(1,16) if (t:=linear(c,x)))))==7))
assert len(second)==2520 and all(Counter(v)==dict.fromkeys(range(1,8),2) for v in second)
allseen=set(); counts=Counter();summary=[]
for source in sorted((here/'witnesses').glob('*.json')):
    record=json.loads(source.read_text());o=tuple(record['order'])
    orbit={tuple(g[v-1] for v in o) for g in group}
    assert len(orbit)==168 and not (allseen&orbit) and min(orbit)==o
    allseen.update(orbit)
    pl=sorted(q for q in combinations(o,3) if q[0]^q[1]==q[2]);assert len(pl)==7
    permutations3=list(permutations(range(3)))
    columns=[]
    for order in group:
        induced=[permutations3.index(tuple(sorted(range(3),key=lambda j:order.index(q[j])))) for q in pl]
        columns.append([int(induced[i]==v)-int(induced[0]==v) for i in range(1,7) for v in range(6)]+[1])
    k=0
    for r in range(36):
        j=next((j for j in range(k,len(columns)) if columns[j][r]),None)
        if j is None:continue
        columns[k],columns[j]=columns[j],columns[k]
        for j in range(k+1,len(columns)):
            u,v=columns[k],columns[j];x,y=u[r],v[r]
            if not y:continue
            g,s,t=bezout(x,y)
            columns[k]=[s*a+t*b for a,b in zip(u,v)]
            columns[j]=[(-y//g)*a+(x//g)*b for a,b in zip(u,v)]
        k+=1
    assert all(not any(c[:-1]) for c in columns[k:])
    minimum=reduce(gcd,(c[-1] for c in columns[k:]),0)
    assert k==30 and minimum in (1,2);counts[minimum]+=1
    checked={}
    for label,rule in record.items():
        if label=='order':continue
        use_first=label=='one' or label=='extra' and int(source.stem)==9
        codes=first if use_first else second
        weights={codes[int(j)]:c for j,c in rule['weights'].items()}
        assert sum(weights.values())==rule['mass']
        pats=[]
        for a,b,c in pl:
            lut={v:dot(v,a)+2*dot(v,b) for v in range(1,8)}
            marg=Counter()
            for w,z in weights.items():
                image=tuple(lut[v] for v in w if lut[v])
                marg[image]+=z
            pats.append(support(marg))
        assert all(z==pats[0] for z in pats)
        checked[label]=weights
    w={}; mass=0
    for label,vec in checked.items():
        n=record[label]['mass']
        g,s,t=bezout(mass,n)
        w=support({k:s*w.get(k,0)+t*vec.get(k,0) for k in w.keys()|vec.keys()});mass=g
    assert 16%mass==0
    summary.append(dict(order=''.join(map(str,o)),natural_minimum=minimum,code_masses=[record[t]['mass'] for t in checked],gcd=mass,mass16_support=len(w)))
assert allseen==set(first) and counts=={1:8,2:22}
assert len(summary)==30
result={'natural_types_by_minimum':dict(counts),'orbits':summary,'mass16_support_range':[min(z['mass16_support'] for z in summary),max(z['mass16_support'] for z in summary)]}
print(json.dumps(result,indent=2))
