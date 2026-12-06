"""Independent checks of the binary triangular witness and the tetrahedral permutation image."""
from itertools import permutations, product
from collections import Counter
from sympy.combinatorics import Permutation, PermutationGroup

def matrix(entries):
    a,b,c,d,e,f,g,h=entries
    return (1+2*a+4*c+8*d+16*e,2+4*a+8*f+16*g,4+8*b+16*h,8+16*b,16)

def multiply(x,y):
    result = []
    for row in x:
        value=0
        for j,v in enumerate(y):
            if row & (1<<j): value ^= v
        result.append(value)
    return tuple(result)

def binary():
    group = [matrix(v) for v in product(range(2),repeat=8)]
    index = {g:i for i,g in enumerate(group)}
    tab = [[index[multiply(a,b)] for b in group] for a in group]
    inv = [r.index(0) for r in tab]
    def comm(a,b):
        return tab[tab[tab[a][b]][inv[a]]][inv[b]]
    def iota(g):
        x=group[g]
        assert x[1]&8
        return (x[0]>>4)^(((x[0]>>3)&1)*(x[1]>>4))
    def generate(a,b):
        seen={0}; todo=[0]
        while todo:
            s=todo.pop()
            for v in (a,b):
                t=tab[s][v]
                if t not in seen: seen.add(t);todo.append(t)
        return seen
    x=index[matrix((1,0,0,0,0,0,0,0))]
    for t in (0,1):
        y=index[matrix((0,1,0,0,0,0,t,0))]
        assert len(generate(x,y))==256 and iota(comm(x,y))==t
    counts=Counter()
    for a,b in product(range(256),repeat=2):
        va,vb=group[a],group[b]
        # Nonzero determinant of Frattini quotient coordinates, computed as binary bits.
        if (((va[0]>>1)&1)*((vb[2]>>3)&1))^(((vb[0]>>1)&1)*((va[2]>>3)&1)):
            counts[iota(comm(a,b))]+=1
    assert counts=={0:12288,1:12288}
    print('H order 256; both seed pairs generate all elements. Two invariant fibres on 24576 generating pairs:',dict(sorted(counts.items())))

def tetra():
    def mul(a,b):return tuple(a[b[i]] for i in range(4))
    e=(0,1,2,3)
    group=[g for g in permutations(e) if sum(g[i]>g[j] for i in range(4) for j in range(i+1,4))%2==0]
    inv={p:tuple(p.index(i) for i in range(4)) for p in group}
    pairs=[(a,b) for a,b in product(group,repeat=2) if mul(a,b)!=mul(b,a)]
    assert len(pairs)==96
    def order(g):
        h=e
        for n in range(1,13):
            h=mul(h,g)
            if h==e:return n
    counts=Counter((order(a),order(b),order(mul(a,b))) for a,b in pairs)
    assert sorted(counts.values())==[24]*4
    def actions(a,b):return [(inv[a],b),(inv[b],inv[a]),(b,mul(inv[b],inv[a]))]
    gens=[Permutation([pairs.index(actions(a,b)[j]) for a,b in pairs]) for j in range(3)]
    h=PermutationGroup(gens).order()
    assert h==110592
    print('A4: 96 generating pairs, type counts',dict(sorted(counts.items())), '; elementary permutation-image order',h)

if __name__=='__main__':
    binary()
    tetra()
