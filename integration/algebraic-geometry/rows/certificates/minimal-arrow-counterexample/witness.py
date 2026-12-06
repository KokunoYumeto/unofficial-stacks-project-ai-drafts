"""Faithful finite-set model of the five-object, sixteen-arrow example and all slice tests."""
from itertools import product
import json

sizes={'0':0,'A':1,'B':2,'C':1,'S':2}
morph={}
def add(name,a,b,values):
    assert len(values)==sizes[a] and all(0<=v<sizes[b] for v in values)
    morph[name]=(a,b,tuple(values))
for x,n in sizes.items():add('id'+x,x,x,range(n))
for x in 'ABCS':add('0'+x,'0',x,())
for name,a,b,values in [('alpha','A','B',[0]),('beta','A','B',[1]),('gamma','A','C',[0]),
                         ('b','B','S',[0,1]),('c','C','S',[0]),('x','A','S',[0]),('y','A','S',[1])]:
    add(name,a,b,values)
look={val:name for name,val in morph.items()}
assert len(look)==len(morph)==16
def compose(f,g):
    a,b,F=morph[f];B,c,G=morph[g]
    assert b==B
    return look[a,c,tuple(G[i] for i in F)]

def check():
    W={'id'+x for x in sizes}|{'alpha','beta','gamma'}
    fun={(a,b):compose(a,b) for a,b in product(morph,repeat=2) if morph[a][1]==morph[b][0]}
    assert all(sum(t in W for t in (a,b,c))!=2 for (a,b),c in fun.items())
    assert all(fun[fun[a,b],c]==fun[a,fun[b,c]] for a,b in fun for c in morph if (b,c) in fun)
    cats={}; tested=0;fibrant={};protected=0
    # A slice object is an actual map, and each order arrow remembers its underlying arrow.
    for s in sizes:
        V=[x for x,(a,b,f) in morph.items() if b==s]
        O={}
        for x,y in product(V,repeat=2):
            f=[t for t in morph if fun.get((t,y))==x]
            assert len(f)<=1
            if f:O[x,y]=f[0]
        M={}
        for x,y in product(V,repeat=2):
            U=[v for v in V if (v,x) in O and (v,y) in O]
            p,=[v for v in U if all((u,v) in O for u in U)]
            # Direct check on every cone in the ambient category, including uniqueness.
            p1,p2=O[p,x],O[p,y]
            for (v1,g1),com in fun.items():
                if g1!=x:continue
                for v2 in morph:
                    if fun.get((v2,y))!=com:continue
                    fs=[t for t in morph if fun.get((t,p1))==v1 and fun.get((t,p2))==v2]
                    assert len(fs)==1
            M[x,y]=p;tested+=1
        ws={(x,y) for (x,y),h in O.items() if h in W}
        F={x for x in V if all((M[x,y],M[x,z]) in ws for y,z in ws)}
        for x,y in ws:
            if x in F and y in F:
                for z in V:
                    assert (M[x,z],M[y,z]) in ws
                    protected+=1
        cats[s]=(V,O,ws,F);fibrant[s]=sorted(F)
    assert tested==66
    for s in sizes:
        V,O,ws,F=cats[s];R={v:v for v in V};T=dict(R)
        if s=='B':R.update(alpha='idB',beta='idB')
        if s=='S':
            R.update(x='b',y='b',c='b');T['c']='x'
        assert set(R.values())<=F
        for h in (R,T):
            assert all((h[a],h[b]) in O for a,b in O)
            assert all((h[a],h[b]) in ws for a,b in ws)
        assert all((T[a],a) in ws and (T[a],R[a]) in ws for a in V)
        assert all(R[a]==T[a]==a for a in F)
    V,O,ws,F=cats['S'];H={'0S','b','c','idS'}
    assert set(F)=={'0S','b','idS'} and all(x==y for x,y in ws if x in H and y in H)
    return dict(objects=len(sizes),arrows=len(morph),composable_pairs=len(fun),
                cospans_with_full_universal_property=tested,
                weak_fibrant_base_changes_verified=protected,
                intrinsic_slice_objects=fibrant, failed_intermediate_object='c')
if __name__=='__main__':print(json.dumps(check(),sort_keys=True,indent=2))
