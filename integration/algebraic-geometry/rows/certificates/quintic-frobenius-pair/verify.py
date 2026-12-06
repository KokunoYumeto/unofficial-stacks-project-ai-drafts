"""All calculations are over F2. Exhibit three homogeneous Jacobian identities per quintic."""
from itertools import product
from math import lcm
import json

terms={
    28:[(5,0,0),(3,1,1),(1,1,3),(0,4,1),(0,3,2),(0,0,5)],
    31:[(5,0,0),(3,1,1),(1,4,0),(0,3,2),(0,1,4),(0,0,5)]}
def monomials(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def add(u,v):
    return tuple(i+j for i,j in zip(u,v))
def partial(f,i):
    return [tuple(k-int(j==i) for j,k in enumerate(t)) for t in f if t[i]%2]
def smoothness(f):
    # Invert degree-ten multiplication by the three quartic partial derivatives on its image.
    # The returned identities can also be rechecked simply by multiplying their polynomials.
    terms10=monomials(10)
    mon6=monomials(6);cols=[];pivots={}
    for i in range(3):
        for t in mon6:
            pol={add(t,v) for v in partial(f,i)}
            vec=sum(1<<terms10.index(u) for u in pol);wit=1<<len(cols)
            cols.append((i,t,pol))
            while vec:
                h=vec.bit_length()-1
                if h not in pivots:pivots[h]=(vec,wit);break
                z,w=pivots[h];vec^=z;wit^=w
    result=[]
    for i in range(3):
        goal=tuple(10*int(h==i) for h in range(3))
        vec=1<<terms10.index(goal);wit=0
        while vec:
            z,w=pivots[vec.bit_length()-1];vec^=z;wit^=w
        out=[[] for _ in range(3)];value=set()
        for j,(s,m,pol) in enumerate(cols):
            if wit>>j&1:out[s].append(m);value.symmetric_difference_update(pol)
        assert value=={goal}
        result.append(out)
    return result
def certify(order,f):
    basis=[t for t in monomials(5) if min(t)>0]
    rows=[sum((tuple(2*j-i for i,j in zip(u,v)) in f)<<col for col,v in enumerate(basis)) for u in basis]
    tab=[sum(((r&v).bit_count()%2)<<i for i,r in enumerate(rows)) for v in range(64)]
    assert len(set(tab))==64
    seen=set();cycles=[]
    for v in range(64):
        if v in seen:continue
        start=v;n=0
        while v not in seen:seen.add(v);n+=1;v=tab[v]
        assert v==start;cycles.append(n)
    assert lcm(*cycles)==order
    return {'terms':f,'cech_basis':basis,'matrix_row_masks':rows,'orbit_lengths_F2_6':sorted(cycles),'order':order,'multipliers_of_partials_for_X10_Y10_Z10':smoothness(f)}
data={n:certify(n,set(f)) for n,f in terms.items()}
for n in data:data[n]['terms']=terms[n]
print(json.dumps(data,indent=2))
