"""Exact lattice stabilizer test via the canonical projector of a vector set.

For X with columns V, H=X^t(XX^t)^-1 X. Signed permutations preserving H
are exactly the real linear symmetries of V. Integral membership is checked
on the induced map of the actual ambient Z-basis, so no glue is discarded.
"""
import itertools as it
import sympy as sp
from gale_orbits import parity

def graph_permutations(H):
    s=H.rows;E=[[abs(H[i,j]) for j in range(s)] for i in range(s)]
    labels=[H[i,i] for i in range(s)]
    def encode(L):
        table={};out=[]
        for x in L:
            if x not in table:table[x]=len(table)
            out.append(table[x])
        return out
    colors=encode(labels)
    while True:
        new=encode([(colors[i],tuple(sorted((colors[j],E[i][j]) for j in range(s)))) for i in range(s)])
        if new==colors:break
        colors=new
    groups={c:[i for i in range(s) if colors[i]==c] for c in colors}
    p=[None]*s;used=set();assigned=[]
    def visit():
        if len(assigned)==s:
            yield p[:];return
        best=None;opts=None
        for i in range(s):
            if p[i] is not None:continue
            can=[j for j in groups[colors[i]] if j not in used and all(E[i][k]==E[j][p[k]] for k in assigned)]
            if opts is None or len(can)<len(opts):best,opts=i,can
            if not can:return
        for j in opts:
            p[best]=j;used.add(j);assigned.append(best)
            yield from visit()
            assigned.pop();used.remove(j);p[best]=None
    yield from visit()

def odd_automorphism(V):
    X=sp.Matrix(V).T;n,s=X.shape
    if X.rank()<n:return {'boundary_rank':int(X.rank())}
    H=X.T*(X*X.T).inv()*X
    neighbors={i:[j for j in range(s) if j!=i and H[i,j]] for i in range(s)}
    comps=[];seen=set()
    for i in range(s):
        if i in seen:continue
        comp={i};queue=[i];seen.add(i)
        while queue:
            k=queue.pop()
            for j in neighbors[k]:
                if j not in seen:seen.add(j);comp.add(j);queue.append(j)
        comps.append(comp)
    basis=list(X.rref()[1]);F=X[:,basis];Finv=F.inv()
    permutations=0;odd_candidates=0;sign_candidates=0
    for p in graph_permutations(H):
        permutations+=1
        if parity(p)>0:continue
        odd_candidates+=1;eps=[None]*s;consistent=True
        for comp in comps:
            root=min(comp);eps[root]=1;queue=[root]
            while queue and consistent:
                i=queue.pop()
                for j in neighbors[i]:
                    ratio=H[i,j]/H[p[i],p[j]]
                    assert ratio in (-1,1)
                    val=eps[i]*int(ratio)
                    if eps[j] is None:eps[j]=val;queue.append(j)
                    elif eps[j]!=val:consistent=False;break
            if not consistent:break
        if not consistent:continue
        for choices in it.product((-1,1),repeat=max(0,len(comps)-1)):
            signs=eps[:]
            for comp,sg in zip(comps[1:],choices):
                for i in comp:signs[i]*=sg
            Y=sp.Matrix.hstack(*(X[:,p[i]]*signs[i] for i in basis))
            M=Y*Finv;sign_candidates+=1
            if not all(x.q==1 for x in M):continue
            if abs(M.det())!=1:continue
            assert M*X==sp.Matrix.hstack(*(X[:,p[i]]*signs[i] for i in range(s)))
            return {'matrix':[list(map(int,M.row(i))) for i in range(n)],'permutation':p,'signs':signs,'orientation':-1,'graph_permutations_examined':permutations,'odd_candidates':odd_candidates,'sign_candidates':sign_candidates}
    return {'orientation_preserving':True,'graph_automorphisms':permutations,'odd_candidates':odd_candidates,'sign_candidates':sign_candidates}

def facet_checks(V):
    return [odd_automorphism(V[:i]+V[i+1:]) for i in range(len(V))]
