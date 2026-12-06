"""Recompute the finite models from the v2 manuscript. Requires Python and NumPy."""
from collections import Counter
from itertools import product
import json

import numpy as np


def finite_monoid():
    idx = range(3)
    jdx = range(5)
    actors = dict(zip("abcdefg", zip("002 002 010 202 202 202 212".split(),
                                    "02200 41144 04034 03300 12211 40044 00334".split())))
    actors["1"] = ("012", "01234")
    const = lambda i, j: f"x{i}{j}"
    actors.update({const(i, j): (str(i)*3, str(j)*5) for i in idx for j in jdx})
    lookup = {v:k for k,v in actors.items()}
    mult = {}
    for m, (s, t) in actors.items():
        for n, (a, b) in actors.items():
            mult[m,n] = lookup["".join(s[int(i)] for i in a), "".join(b[int(j)] for j in t)]
    lam = {(1,1):1, (1,2):1, (2,2):1, (4,1):1, (3,1):-1}
    def cup(m,n):
        return lam.get((int(actors[m][1][0]), int(actors[n][0][0])),0)
    for m,n,l in product(actors, repeat=3):
        assert mult[m,mult[n,l]]==mult[mult[m,n],l]
        assert cup(n,l)-cup(mult[m,n],l)+cup(m,mult[n,l])-cup(m,n)==0
    assert all(mult[m,mult[m,m]]==mult[m,m] for m in actors)

    # An R-linear combination acts on the free left bar resolution by its leading label.
    def action(coeff, chain):
        out=Counter()
        for m,v in coeff.items():
            for (label,word), w in chain.items():
                out[mult[m,label],word] += v*w
        return out

    def combine(*terms):
        out=Counter()
        for term in terms:out.update(term)
        return {k:v for k,v in out.items() if v}

    def poly(*terms):
        out=Counter()
        for name in terms:out[name.lstrip("-")] += -1 if name.startswith("-") else 1
        return out

    def lift(idempotent, *previous):
        terms=combine(*(action(coeff, chain) for coeff, chain in previous))
        suspended={("1",(label,)+word):v for (label,word),v in terms.items() if label!="1"}
        return combine(action(idempotent,suspended))

    def augment(chain):
        out=Counter()
        for (label,word),v in chain.items():out[word]+=v
        return {w:v for w,v in out.items() if v}

    def boundary(chain):
        ans=Counter()
        for w,v in chain.items():
            faces=[w[1:]]+[w[:j]+(mult[w[j],w[j+1]],)+w[j+2:] for j in range(len(w)-1)]+[w[:-1]]
            for j,face in enumerate(faces):
                if '1' not in face:ans[face]+=(-1)**j*v
        return {w:v for w,v in ans.items() if v}

    p,q,r,t = poly("x00"),poly("c","-x00"),poly("1","-c"),poly("a","-x00")
    for e in (p,q,r,t):
        square=Counter()
        for m,n in product(e,repeat=2):square[mult[m,n]]+=e[m]*e[n]
        assert square==e
    level0={("x00",()):1}
    level1=lift(q,(poly("x10","-x00"),level0))
    level2a=lift(p,(poly("x03","-x00"),level1))
    level2b=lift(r,(poly("c","d","-g","-x00"),level1))
    level3a=lift(t,(poly("x00","-x20"),level2a),(poly("b","e","-f","-x01"),level2b))
    level3b=lift(t,(poly("a","-x00"),level2b))
    level4=lift(p,(poly("x02","-x00"),level3a),(poly("x00","-x02"),level3b))
    z2,z4=augment(level2a),augment(level4)
    assert not boundary(z2) and not boundary(z4)
    values=[sum(v*cup(*w) for w,v in z2.items()),sum(v*cup(*w[:2])*cup(*w[2:]) for w,v in z4.items())]
    assert len(z4)==108 and values==[-1,1]

    # List every legal composite in the two-object category by its actual type.
    old=[m for m in actors if not m.startswith("x1")]
    arrows={m:(0,0) for m in old}
    arrows.update({str(i)+"s":(0,1) for i in idx});arrows["b-id"]=(1,1)
    def then(a,b):
        if b=="b-id":return a
        if b.endswith("s"):return actors[a][0][int(b[0])]+"s"
        return mult[a,b]   # b after a in the opposite monoid
    count=0
    for a,b,c in product(arrows,repeat=3):
        if arrows[a][1]==arrows[b][0] and arrows[b][1]==arrows[c][0]:
            assert then(then(a,b),c)==then(a,then(b,c));count+=1
    assert count==6862
    return dict(monoid_order=len(actors), associativity_and_cocycle_triples=len(actors)**3,
                bar_cycle_terms=[len(z2),len(z4)], pairings=values, collage_arrows=len(arrows),
                collage_associativity_triples=count)


def acyclic():
    hom={(0,1):[5,6],(0,2):[7,8,9],(0,3):[10,11],(0,4):[12],(1,2):[13,14,15,16],
         (1,3):[17,18,19,20],(1,4):[21,22],(2,3):[23,24,25,26],(2,4):[27,28,29],(3,4):[30,31]}
    rows={(0,1,2):[[7,7,8,8],[8,9,7,9]],(0,1,3):[[10,10,11,10],[10,11,10,10]],
          (0,2,3):[[10,10,10,11],[10,10,11,10],[10,11,10,10]],
          (1,2,3):[[17,17,18,19],[17,18,20,19],[20,20,19,18],[17,18,19,17]],
          (1,2,4):[[21,21,22],[21,22,22],[22,22,21],[21,22,21]],
          (1,3,4):[[21,21],[21,22],[22,21],[22,22]],(2,3,4):[[27,27],[27,28],[28,29],[29,27]]}
    ends={a:ij for ij,group in hom.items() for a in group}
    comp={}
    for (i,j),first in hom.items():
        for (k,l),second in hom.items():
            if j==k:
                for p,a in enumerate(first):
                    for q,b in enumerate(second):
                        comp[a,b]=12 if i==0 and l==4 else rows[i,j,l][p][q]
    levels=[[(i,) for i in range(4,-1,-1)],sorted(((a,) for a in ends),reverse=True)]
    while len(levels)<5:
        levels.append(sorted((w+(b,) for w in levels[-1] for b in ends if (w[-1],b) in comp), reverse=True))
    for a,b,c in levels[3]:assert comp[comp[a,b],c]==comp[a,comp[b,c]]
    ranks=list(map(len,levels))
    mats=[None]
    for d in range(1,5):
        M=np.zeros((ranks[d-1],ranks[d]),dtype=object)
        ix={w:i for i,w in enumerate(levels[d-1])}
        for j,w in enumerate(levels[d]):
            if d==1:
                source,target=ends[w[0]]; faces=[(target,),(source,)]
            else:
                faces=[w[1:]]+[w[:s]+(comp[w[s],w[s+1]],)+w[s+2:] for s in range(d-1)]+[w[:-1]]
            for s,face in enumerate(faces): M[ix[face],j]+=(-1)**s
        mats.append(M)
    for d in range(2,5):assert not (mats[d-1]@mats[d]).any()
    alpha=Counter()
    for left,right,v in [([5],[15,16,17,19,21],1),([7,15],[23,26,27],1),([8,13],[24,28],-1),([11,18,24],[30],-1)]:
        alpha.update({pair:v for pair in product(left,right)})
    r=dict(zip(hom[1,2],[1,-2,-1,2]));s=dict(zip(hom[2,3],[3,-1,-1,-1]))
    y=np.array([r.get(b,0)*((a==5)-(a==6)) for a,b in levels[2]],dtype=object)
    z=np.array([r.get(b,0)*s.get(c,0)*((a==5)-(a==6))*((d==30)-(d==31)) for a,b,c,d in levels[4]],dtype=object)
    cocycle=np.array([alpha[w] for w in levels[2]],dtype=object)
    square=np.array([alpha[w[:2]]*alpha[w[2:]] for w in levels[4]],dtype=object)
    assert not (mats[2]@y).any() and not (mats[4]@z).any() and not (cocycle@mats[3]).any()
    assert cocycle@y==1 and square@z==1
    cancelled=[]
    for d in range(1,5):
        M=mats[d]; removed=0
        while True:
            units=np.argwhere(np.abs(M)==1)
            if not len(units):break
            i,j=units[0]
            M=M-np.outer(M[:,j],M[i,:])*M[i,j]
            M=np.delete(np.delete(M,i,axis=0),j,axis=1)
            if d>1:mats[d-1]=np.delete(mats[d-1],i,axis=1)
            if d<4:mats[d+1]=np.delete(mats[d+1],j,axis=0)
            removed+=1
        assert not M.any();mats[d]=M;cancelled.append(removed)
    assert cancelled==[4,23,65,63]
    return dict(nerve_ranks=ranks, integral_unit_pivots=cancelled, cocycle_and_cup_pairings=[1,1],
                normalized_associativity_triples=len(levels[3]))

if __name__=="__main__":
    print(json.dumps(dict(monoid_and_collage=finite_monoid(),acyclic_model=acyclic()),indent=2))
