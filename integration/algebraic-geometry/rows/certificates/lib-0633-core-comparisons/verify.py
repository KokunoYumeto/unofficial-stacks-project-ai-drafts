"""Exact boundary ranks of two small three-object nerve comparisons.
Python standard library only. Arrows are listed in their order of traversal.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json

class Chain:
    def __init__(self, column_count, partitions, incoming):
        self.columns = [f'p{i}' for i in range(column_count)]
        self.incoming = [f's{i}' for i in range(incoming)]
        self.outgoing = [(i,j) for i, part in enumerate(partitions) for j in sorted(set(part))]
        self.partitions = partitions
        self.endpoints = {**dict.fromkeys(self.columns,(1,1)),
                          **dict.fromkeys(self.incoming,(0,1)),
                          **dict.fromkeys(self.outgoing,(1,2)), 'u':(0,2)}
        self.simplices = [[(i,) for i in range(3)], [(a,) for a in self.endpoints]]
        for degree in range(2,5):
            self.simplices.append([s+(a,) for s in self.simplices[-1] for a in self.endpoints
                                   if self.endpoints[s[-1]][1] == self.endpoints[a][0]])

    def composite(self, a, b):
        if a in self.columns and b in self.columns:
            return a  # path a then b is the algebra product b*a=a
        if a in self.incoming and b in self.columns:
            return 's0'
        if a in self.columns and b in self.outgoing:
            return (b[0], self.partitions[b[0]][self.columns.index(a)])
        if a in self.incoming and b in self.outgoing:
            return 'u'
        raise ValueError((a,b))

    def boundary(self, simplex):
        if len(simplex)==1:
            i,j=self.endpoints[simplex[0]]
            return {(k,):int(k==j)-int(k==i) for k in {i,j}}
        faces=[simplex[1:]]
        for i in range(len(simplex)-1):
            faces.append(simplex[:i]+(self.composite(*simplex[i:i+2]),)+simplex[i+2:])
        faces.append(simplex[:-1])
        values=Counter()
        for i,s in enumerate(faces):
            values[s]+=(-1)**i
        return {s:n for s,n in values.items() if n}


def difference(a,b):
    v=Counter(a)
    v.subtract(b)
    return {k:x for k,x in v.items() if x}


def rank(columns):
    pivots={}
    for raw in columns:
        v={k:Fraction(c) for k,c in raw.items() if c}
        while v:
            k=min(v,key=repr)
            if k not in pivots:
                d=v[k]
                pivots[k]={s:x/d for s,x in v.items()}
                break
            d=v[k]
            for s,x in pivots[k].items():
                v[s]=v.get(s,0)-d*x
                if v[s]==0:
                    del v[s]
    return len(pivots)


def inspect(source,target,arrow_map):
    def mapped(s):
        return tuple(arrow_map.get(a,a) for a in s)
    sizes={"source":[],"target":[],"kernel":[]}
    ranks={k:[0] for k in sizes}
    for degree in range(5):
        domain=source.simplices[degree]
        codomain=target.simplices[degree]
        groups=defaultdict(list)
        for s in domain:
            groups[mapped(s)].append(s)
        assert set(groups)==set(codomain)
        sizes["source"].append(len(domain))
        sizes["target"].append(len(codomain))
        sizes["kernel"].append(len(domain)-len(codomain))
        if not degree:
            continue
        images={s:source.boundary(s) for s in domain}
        for s in domain:  # check the literal nerve boundary and the functor
            push=Counter()
            for k,v in images[s].items():
                push[mapped(k)]+=v
            assert not difference(push,target.boundary(mapped(s)))
            if degree>1:
                composed=Counter()
                for k,v in images[s].items():
                    for j,w in source.boundary(k).items():
                        composed[j]+=v*w
                assert not any(composed.values())
        kernel=(difference(images[s],images[v[0]]) for v in groups.values() for s in v[1:])
        ranks["source"].append(rank(images.values()))
        ranks["target"].append(rank(target.boundary(s) for s in codomain))
        ranks["kernel"].append(rank(kernel))
    betti={k:[n-ranks[k][i]-ranks[k][i+1] for i,n in enumerate(v[:4])] for k,v in sizes.items()}
    assert betti["kernel"][:3]==[0,0,0]
    return {"chain_dimensions_0_to_4":sizes,"boundary_ranks_1_to_4":{k:v[1:] for k,v in ranks.items()},"betti_0_to_3":betti}


def core_congruences():
    K=list(product(range(2),range(2)))
    def mul(a,b):
        return ((a[0]+b[0])%2,b[1])
    def restricted_partitions(labels):
        if len(labels)==4:
            yield labels
            return
        for label in range(max(labels,default=-1)+2):
            yield from restricted_partitions(labels+[label])
    counts=Counter()
    for labels in restricted_partitions([]):
        quotient=dict(zip(K,labels))
        if all(quotient[a]!=quotient[b] or all(quotient[mul(a,c)]==quotient[mul(b,c)] for c in K) for a in K for b in K):
            counts[len(set(labels))]+=1
    assert counts==Counter({1:1,2:2,3:2,4:1})
    return dict(sorted(counts.items()))


if __name__=="__main__":
    general=inspect(Chain(3,[[0,0,1],[0,0,1]],2),Chain(2,[[0,1],[0,1]],2),{'p1':'p0','p2':'p1'})
    incoming=inspect(Chain(3,[[0,0,1],[0,1,1]],2),Chain(3,[[0,0,1],[0,1,1]],1),{'s1':'s0'})
    assert general["betti_0_to_3"] == {"source":[1,0,1,1],"target":[1,0,1,0],"kernel":[0,0,0,1]}
    assert incoming["betti_0_to_3"]["source"] == incoming["betti_0_to_3"]["target"] == [1,0,0,0]
    print(json.dumps({"right_zero_column_quotient":general,"different_binary_partitions":incoming,"local_C2_right_congruences_by_size":core_congruences()},indent=2))
