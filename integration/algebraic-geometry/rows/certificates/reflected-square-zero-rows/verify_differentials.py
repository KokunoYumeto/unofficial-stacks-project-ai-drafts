"""Multiply every displayed projective column in the integral monoid ring."""
import json
from collections import Counter
from itertools import combinations

def verify(q,E):
    one=(1,0,0);p=(0,0,0);g=(q-1,1,0);t=(1,0,1)
    def add(*summands):
        c=Counter()
        for scale,v in summands:
            for k,b in v.items():c[k]+=scale*b
        return {k:b for k,b in c.items() if b}
    def prod(r,s):
        h,a,b=r;i,c,d=s
        return (h*i%q,(a+h*c)%q,(d+i*b)%q)
    def mul(u,v):
        c=Counter()
        for r,a in u.items():
            for s,b in v.items():c[prod(r,s)]+=a*b
        return {r:b for r,b in c.items() if b}
    def atom(x):return {x:1}
    def const(x):return atom((0,x,0))
    def edge(x,y):return atom(((y-x)%q,x,0))
    P=atom(p);D=add((1,atom(one)),(-1,P))
    def N(s):return {(1,0,j):1 for j in range(s)}
    def K(s):return {(0,0,j):1 for j in range(1,s)}
    k=atom((0,0,1));u=add((1,atom(t)),(-1,atom(one)),(-1,k))
    labels=['P','c','g']+list(combinations(E[1:],2))
    relation={'P':k,'c':u,'g':add((1,atom(one)),(1,atom(g)))}
    C={};F={};U={}
    C['g']=K(q-1);F['g']=add((q-1,P),(1-q,const(1)))
    U['g']=add((1,C['g']),(-1,atom(one)),(-1,mul(atom(g),N(q-1))))
    for x,y in labels[3:]:
        key=x,y;v=y-x
        relation[key]=add((1,edge(0,x)),(1,edge(x,y)),(-1,edge(0,y)))
        C[key]=add((1,K(x)),(1,K(v)),(-1,K(y)))
        F[key]=add((v,P),(-v,const(x)))
        U[key]=add((1,C[key]),(-1,mul(edge(0,x),N(x))),(-1,mul(edge(x,y),N(v))),(1,mul(edge(0,y),N(y))))
    proj=lambda lab: P if lab=='P' else D
    d2={a:mul(z,D) for a,z in relation.items()}
    d1=add((1,const(1)),(-1,P))
    for a,z in d2.items():assert mul(proj(a),z)==z and mul(z,d1)=={}
    columns=[(P,{'P':add((q,P)),'c':K(q)}),(D,{'c':add((1,N(q)),(-1,K(q)))})]
    for label in labels[2:]:
        columns.append((P,{'P':add((-q,P)) if label=='g' else {},'c':add((-1,C[label])),label:k}))
        columns.append((D,{'P':F[label],'c':U[label],label:u}))
        if label=='g':columns.append((D,{label:add((1,atom(one)),(-1,atom(g)))}))
        else:
            columns.extend((D,{label:edge(v,w)}) for v in E for w in E if v!=w)
    for src,col in columns:
        imgs=[]
        for lab,v in col.items():
            v=mul(v,proj(lab))
            assert mul(src,v)==v
            imgs.append((1,mul(v,d2[lab])))
        assert not add(*imgs)
    return (len(d2),len(columns))

stats=Counter()
for q in [*range(2,74),81,100,121,125,144]:
    J=[x for x in range(q) if x*x%q==0]
    for E in {(0,),tuple(J[:4]),tuple([0,*J[-3:]]) if len(J)>3 else tuple(J)}:
        n2,n3=verify(q,E)
        stats['degree_two_columns']+=n2;stats['degree_three_columns']+=n3;stats['families']+=1
print(json.dumps(dict(stats),indent=2))
