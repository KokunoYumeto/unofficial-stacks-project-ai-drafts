"""Recompute free-Lie dimensions and Ihara bracket ranks by modular elimination.

Binary associative words are ordered as integers, with x=0, y=1 and
the length supplied separately. Requires Python and NumPy.
"""
from functools import lru_cache
from itertools import combinations, product
import numpy as np

@lru_cache(None)
def words(n):
    return [w for w in map(''.join,product('01',repeat=n))
            if all(w < w[j:] for j in range(1,n))]

@lru_cache(None)
def lie_word(w):
    if len(w)==1:
        return np.array([w=='0',w=='1'],dtype=np.int32)
    k=next(k for k in range(1,len(w)) if w[k:] in word_sets[len(w)-k])
    u,v=lie_word(w[:k]),lie_word(w[k:])
    return np.outer(u,v).ravel()-np.outer(v,u).ravel()

def echelon(matrix,p):
    a=matrix.astype(np.int16)%p
    pivot_rows=[];pivot_cols=[];labels=list(range(a.shape[0]))
    for j in range(a.shape[1]):
        rank=len(pivot_cols)
        hits=np.flatnonzero(a[rank:,j])
        if len(hits)==0:continue
        k=rank+int(hits[0])
        labels[k],labels[rank]=labels[rank],labels[k]
        a[[k,rank]]=a[[rank,k]]
        a[rank]=(a[rank]*pow(int(a[rank,j]),-1,p))%p
        rows=np.flatnonzero(a[:,j]);rows=rows[rows!=rank]
        a[rows,j:]=(a[rows,j:]-a[rows,j,None]*a[rank,j:])%p
        pivot_rows.append(labels[rank]);pivot_cols.append(j)
    return a,pivot_rows,pivot_cols

def basis(n,p):
    b=np.array([lie_word(w) for w in words(n)],dtype=np.int32)%p
    L=np.array([int(w,2) for w in words(n)])
    Lt=np.array([int(w,2) for w in words(n+1)])
    anti=b[:,L]+b[:,(1<<n)-1-L]
    # Replacing source x by -x-y and source y by y in each slot.
    f=b.copy()
    for i in range(n):
        t=f.reshape(len(b),1<<i,2,1<<(n-i-1))
        x=t[:,:,0,:].copy();t[:,:,0,:]=-x;t[:,:,1,:]-=x
    m=(1<<n)-1;head=Lt>>n;tail=Lt&1
    left=Lt&m;right=Lt>>1
    special=(1-head)*b[:,left]-(1-tail)*b[:,right]-f[:,left]+f[:,right]
    equations=np.concatenate((anti,special),axis=1).T%p
    red,_,piv=echelon(equations,p)
    free=[i for i in range(len(b)) if i not in piv]
    coeff=np.zeros((len(free),len(b)),dtype=np.int32)
    for j,i in enumerate(free):
        coeff[j,i]=1;coeff[j,piv]=-red[:len(piv),i].astype(np.int32)%p
    assert not np.any((equations@coeff.T)%p)
    return (coeff@b)%p

def deriv(q,v,p):
    nq,nv=q.size.bit_length()-1,v.size.bit_length()-1
    y=np.array([0,1],dtype=np.int32)
    delta=np.outer(y,q).ravel()-np.outer(q,y).ravel()
    out=np.zeros(1<<(nq+nv),dtype=np.int32)
    for j in range(nv):
        pulled=v.reshape(1<<j,2,1<<(nv-j-1))[:,1,:]
        out+= (pulled[:,None,:]*delta[None,:,None]).ravel()
    return out%p

def ihara(q,v,p):
    return (np.outer(q,v).ravel()-np.outer(v,q).ravel()+deriv(q,v,p)-deriv(v,q,p))%p

word_sets={n:set(words(n)) for n in range(1,17)}
if __name__=='__main__':
    for p,degree in [(13,12),(17,16)]:
        B={n:basis(n,p) for n in range(2,degree-2)}
        dims=[len(B[n]) for n in B]
        assert dims==[0,1,0,1,0,2,1,4,2,9,7,21][:len(dims)],dims
        W=[int(w,2) for w in words(degree)]
        columns=[]
        for n in range(3,degree//2+1):
            k=degree-n
            pairs=combinations(B[n],2) if k==n else product(B[n],B[k])
            columns.extend(ihara(a,b,p)[W] for a,b in pairs)
        rows=np.array(columns).T
        _,pivrows,pivcols=echelon(rows,p)
        print(f'weight {degree} modulo {p}: {len(columns)} brackets, rank {len(pivcols)}')
        assert len(pivcols)=={12:6,16:37}[degree]
        print('independent column indices (from zero):',pivcols)
        print('independent binary word indices (in decimal):',[W[j] for j in pivrows])
