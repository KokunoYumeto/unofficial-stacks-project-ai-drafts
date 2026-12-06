"""Exact field arithmetic for 114 word columns in the rank-four Hecke tensor algebra."""
from itertools import permutations
import json
from pathlib import Path
import numpy as np

p=1000003
perms=list(permutations(range(4)))
pi={g:i for i,g in enumerate(perms)}
def right_matrix(v,s):
    h=np.zeros((24,24),dtype=np.int64)
    for i,w in enumerate(perms):
        g=list(w);g[s],g[s+1]=g[s+1],g[s]
        h[i,pi[tuple(g)]]=1
        if w[s]>w[s+1]:h[i,i]=(v-pow(v,-1,p))%p
    return h
def generators(v):
    eye=np.eye(24,dtype=np.int64)
    return [(h,(h+pow(v,-1,p)*eye)%p,(h-v*eye)%p) for h in (right_matrix(v,s) for s in range(3))]
def times(c,mats):
    _,a,b=mats
    return ((a.T@c%p)@a+(b.T@c%p)@b)%p
def choose(v):
    g=generators(v);one=np.zeros((24,24),dtype=np.int64);one[0,0]=1
    queue=[('',one)];basis={};words=[];indices=[]
    for word,vec in queue:
        u=vec.reshape(-1).copy()
        for j,x in basis.items():
            if u[j]:u=(u-int(u[j])*x)%p
        piv=np.flatnonzero(u)
        if not len(piv):continue
        j=int(piv[0]);indices.append(j);u=u*pow(int(u[j]),-1,p)%p
        basis[j]=u
        words.append(word)
        for s,h in enumerate(g):queue.append((word+str(s+1),times(vec,h)))
    assert len(words)==114
    return words,indices
def minor(v,words,indices):
    g=generators(v);one=np.zeros((24,24),dtype=np.int64);one[0,0]=1
    cache={'':one}
    for w in words:
        if w: cache[w]=times(cache[w[:-1]],g[int(w[-1])-1])
    matrix=np.array([cache[w].reshape(-1)[indices] for w in words]).T.copy()
    det=1
    for i in range(len(words)):
        j=next((j for j in range(i,len(words)) if matrix[j,i]),None)
        if j is None:return 0
        if j!=i:
            matrix[[i,j]]=matrix[[j,i]];det=-det
        x=int(matrix[i,i]);det=det*x%p
        mult=matrix[i+1:,i:i+1]*pow(x,-1,p)%p
        matrix[i+1:]=(matrix[i+1:]-mult*matrix[i])%p
    return det
if __name__=='__main__':
    assert all(p%d for d in range(2,1001))
    words,indices=choose(2)
    values=[minor(v,words,indices) for v in [2,p-2,pow(2,-1,p),(-pow(2,-1,p))%p]]
    norm=1
    for x in values:norm=norm*x%p
    assert norm!=0
    print(values,norm)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(prime=p,words=words,rows=indices,conjugate_minors=values,norm=norm),indent=2)+'\n')
