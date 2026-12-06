"""Modular tests on the degree-sixteen linearized pentagon.

Use only small integers in float32 dot products: the worst unreduced dot
product is 4080*16**2 < 2**24.  Temporary arrays are not part of the archive.
"""
import argparse
from pathlib import Path
import numpy as np
from weights import words,word_sets,lie_word,echelon,ihara,basis

p=17

def block_rref(data,ncols,need):
    old=np.empty((0,ncols),dtype=np.float32)
    piv=[]
    for a in range(0,len(data),64):
        block=data[a:a+64].astype(np.float32)
        if piv:block=(block-block[:,piv]@old)%p
        new,_,cols=echelon(block,p)
        if not cols:continue
        new=new[:len(cols)].astype(np.float32)
        if piv:old=(old-old[:,cols]@new)%p
        old=np.concatenate((old,new))
        piv.extend(cols)
        if len(piv)==need:break
        if len(piv)>need:raise ValueError('rank exceeds the integral dimension bound')
    if len(piv)!=need:raise ValueError(('rank',len(piv),need))
    free=[i for i in range(ncols) if i not in piv]
    ker=np.zeros((len(free),ncols),dtype=np.float32)
    ker[:,free]=np.eye(len(free))
    ker[:,piv]=-old[:,free].T%p
    return ker

def make16(path):
    n=16; w=words(n); wnum=np.array([int(s,2) for s in w])
    # For n+1 only the test rows are needed; no degree-17 Lie expansions.
    z=np.array([int(s,2) for s in words(n+1)])
    a=np.empty((len(w)+len(z),len(w)),dtype=np.uint8)
    m=(1<<n)-1; head=z>>n;tail=z&1;left=z&m;right=z>>1
    def expand(seq):
        b=[]
        for s in seq:
            k=next(k for k in range(1,n) if s[k:] in word_sets[n-k])
            u,v=lie_word(s[:k]),lie_word(s[k:])
            b.append((np.outer(u,v).ravel()-np.outer(v,u).ravel())%p)
        return np.array(b,dtype=np.int16)
    for j in range(0,len(w),20):
        b=expand(w[j:j+20]);f=b.copy()
        for k in range(n):
            t=f.reshape(len(b),1<<k,2,1<<(n-k-1))
            x=t[:,:,0,:].copy();t[:,:,0,:]=-x;t[:,:,1,:]-=x
            # Intermediates in this tensor transform are kept reduced.
            t%=p
        a[:len(w),j:j+len(b)]=((b[:,wnum]+b[:,m-wnum])%p).T
        a[len(w):,j:j+len(b)]=(((1-head)*b[:,left]-(1-tail)*b[:,right]-f[:,left]+f[:,right])%p).T
    print('checked all defining equation columns',a.shape,flush=True)
    rnd=np.random.default_rng(175);rnd.shuffle(a)
    K=block_rref(a,len(w),len(w)-75)
    for i in range(0,len(a),100):
        assert np.all((a[i:i+100].astype(np.float32)@K.T)%17==0)
    print('75 simultaneous solutions, verified against every equation',flush=True)
    vector=np.zeros((75,1<<n),dtype=np.float32)
    for j in range(0,len(w),40):
        b=expand(w[j:j+40]).astype(np.float32)
        vector=(vector+K[:,j:j+len(b)]@b)%17
    np.savez_compressed(path,words=vector.astype(np.uint8),lyndon=K.astype(np.uint8))
    print('integral word-coordinate reduction saved',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('basisfile',type=Path)
    args=parser.parse_args()
    if not args.basisfile.exists():make16(args.basisfile)
