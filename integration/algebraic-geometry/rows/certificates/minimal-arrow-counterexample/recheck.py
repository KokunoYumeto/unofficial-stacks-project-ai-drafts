"""Second proof census: build edges first, then filter by the per-colour morphism budget."""
from collections import Counter
from itertools import combinations,product
import json


def candidate_diagrams():
    for m0,m1,m2 in product(range(1,5),repeat=3):
        m=(m0,m1,m2)
        e=6-sum(m)
        if e<0:continue
        triples=tuple(i for i in range(3) for _ in range(m[i]))
        col=dict(enumerate(triples,1)); top=len(col)+1
        pairs=tuple((x,y) for x in col for y in col if col[x]<col[y])
        for k in range(min(len(pairs), e*max(m))+1):
            for edges in map(set,combinations(pairs,k)):
                by_pair={}
                for y,j in col.items():
                    for i in range(j):
                        num=sum(col[x]==i for x,z in edges if z==y)
                        by_pair.setdefault((i,j),set()).add(num)
                if any(len(s)!=1 for s in by_pair.values()) or sum(max(s) for s in by_pair.values())>e:continue
                if any((a,c) not in edges for a,b in edges for x,c in edges if x==b):continue
                vertices=tuple(range(top+1))
                order=edges|{(x,y) for x in vertices for y in vertices if x==y or x==0 or y==top}
                down={x:frozenset(a for a,b in order if b==x) for x in vertices}
                by_down={d:v for v,d in down.items()}
                if any(d&e not in by_down for d in down.values() for e in down.values()):continue
                meet={(a,b):by_down[down[a]&down[b]] for a in vertices for b in vertices}
                yield col,top,vertices,order,down,meet


def test():
    counts=Counter()
    by_order=Counter()
    for col,top,vertices,P,down,meet in candidate_diagrams():
        counts['orders']+=1;by_order[len(vertices)]+=1
        labels={edge:('bottom',col[edge[1]]) if not edge[0] and edge[1]!=top else edge for edge in P if edge[0]!=edge[1]}
        names=sorted(set(labels.values()),key=str)
        chains=[(x,y,z) for x,y in labels for u,z in labels if u==y]
        tab={name:1<<j for j,name in enumerate(names)}
        bs={edge:tab[l] for edge,l in labels.items()}
        for mask in range(1<<len(names)):
            counts['raw']+=1
            if any(sum(bool(mask&bs[e]) for e in ((x,y),(y,z),(x,z)))==2 for x,y,z in chains):continue
            counts['two_of_three']+=1
            W={(x,x) for x in vertices}|{e for e,x in bs.items() if mask&x}
            for base in vertices:
                V=down[base];ws={e for e in W if e[1] in V}
                F={v for v in V if all((meet[v,x],meet[v,y]) in ws for x,y in ws)}
                components={x:{x} for x in V}
                for x,y in ws:
                    c=components[x]|components[y]
                    for a in c:components[a]=c
                blocked=False
                for c in {frozenset(x) for x in components.values()}:
                    if c&F:continue
                    if all(z in c for z in V if any(a in down[z] for a in c) and any(z in down[b] for b in c)):
                        blocked=True;break
                if blocked:break
            if blocked:
                counts['dim_obstructed']+=1;continue
            # The last principal down-set was the entire slice. Every intermediate
            # contains every chosen image R(x), so one map handles them all.
            options=[sorted(y for y in F if (x,y) in W) for x in vertices]
            for R in product(*options):
                if all((R[x],R[y]) in P for x,y in P) and all((R[x],R[y]) in W for x,y in W):break
            else:raise AssertionError((col,P,W,F))
            counts['coaugment']+=1
    assert counts==dict(orders=87,raw=101504,two_of_three=8217,dim_obstructed=6778,coaugment=1439),counts
    print(json.dumps(dict(totals=counts,orders_by_number_of_vertices=by_order),indent=2,sort_keys=True))
if __name__=='__main__':test()
