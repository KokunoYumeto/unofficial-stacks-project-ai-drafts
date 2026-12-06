"""Integral normalized bar check of the printed 23 terms in HOPF_MINORS.tex (17188–17249)."""
from collections import Counter
from itertools import product
import json

# Each row is (column index P, left actor r, right actor s, signed coefficient).
terms = [
    (1,(2,0,1),(2,0,0),1), (1,(2,0,1),(2,0,1),-1),
    (1,(3,0,0),(2,0,0),1), (1,(3,0,0),(1,1,0),-1),
    (1,(4,0,1),(3,0,0),1), (1,(4,0,1),(7,1,0),1),
    (1,(4,0,1),(2,1,0),-1), (1,(4,0,2),(7,1,0),-1),
    (1,(7,1,0),(3,0,0),1), (1,(7,1,0),(2,1,0),-1),
    (1,(5,1,0),(2,0,0),1), (1,(5,1,0),(1,1,0),-1),
    (1,(3,3,0),(7,1,0),1), (1,(6,4,3),(2,0,0),1),
    (1,(6,4,3),(2,0,1),-1), (3,(2,0,0),(7,1,0),1),
    (3,(7,1,0),(7,1,0),-1), (3,(1,1,0),(7,1,0),-1),
    (3,(7,2,0),(2,0,0),-1), (3,(7,2,0),(1,1,0),1),
    (5,(3,0,0),(3,0,0),-1), (5,(3,0,0),(2,1,0),1),
    (5,(2,1,0),(7,1,0),-1),
]
unit = (1,0,0)
def multiply(r,s):
    c,a,b = r
    d,x,y = s
    return c*d%8,(a+c*x)%8,(y+d*b)%8

def in_target(r):
    c,_,b = r
    return (c==0 or (c%2==1 and b==0) or (c in (2,6) and b in (0,1,3,5,7)) or (c==4 and b!=4))

def f(r,s):
    return r[2]*s[1]

def df(r,s,t):
    return f(s,t)-f(multiply(r,s),t)+f(r,multiply(s,t))-f(r,s)

def points(chain):
    return {k:v for k,v in chain.items() if v}

def check():
    target = {a for a in product(range(8),repeat=3) if in_target(a)}
    assert len(target)==232
    assert all(multiply(r,s) in target for r,s in product(target,repeat=2))
    small_boundary = Counter()
    ordinary = Counter()
    for P,r,s,coeff in terms:
        assert r in target and s in target
        rs=multiply(r,s)
        for w,actor,v,c in [
            ((r[2]+r[0]*P)%8,s,1,coeff), (r[2],s,1,-coeff),
            (P,rs,1,-coeff), (P,r,(s[1]+s[0])%8,coeff), (P,r,s[1],-coeff)
        ]:
            if w and v and actor[0] and actor!=unit:
                small_boundary[w,actor,v]+=c
        mids=[(r,s,coeff)]
        if rs[0]==0:
            mids.append((rs,(0,0,rs[2]),-coeff))
        for left,right,c in mids:
            for j,lc in [(P,1),(0,-1)]:
                for i,rc in [(1,1),(0,-1)]:
                    ordinary[(0,0,j),left,right,(0,i,0)]+=lc*rc*c
    ordinary=points(ordinary)
    boundary=Counter()
    cup=0
    pontryagin=0
    for w,c in ordinary.items():
        assert unit not in w
        for i,face in enumerate((w[1:], *((*w[:j],multiply(w[j],w[j+1]),*w[j+2:]) for j in range(3)),w[:-1])):
            if unit not in face:boundary[face]+=(-1)**i*c
        r,s,t,u=w
        d1,d2=df(r,s,t),df(s,t,u)
        assert d1%8==0 and d2%8==0
        raw=f(r,s)*f(t,u)
        cup+=c*raw
        pontryagin+=c*(raw+f(multiply(multiply(r,s),t),u)*d1+f(r,multiply(multiply(s,t),u))*d2)
    assert not points(small_boundary) and not points(boundary)
    assert len(ordinary)==96 and cup%8==4 and pontryagin%16==4
    return ordinary,dict(actors=len(target),quotient_words=len(terms),ordinary_words=len(ordinary),
                         integer_quotient_boundary_terms=len(points(small_boundary)),
                         integer_ordinary_boundary_terms=len(points(boundary)),cup_lift_sum=cup,
                         cup_mod_8=cup%8,pontryagin_lift_sum=pontryagin,pontryagin_mod_16=pontryagin%16)

if __name__=='__main__':
    print(json.dumps(check()[1],indent=2))
