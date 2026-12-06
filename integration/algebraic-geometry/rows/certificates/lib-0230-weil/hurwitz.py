"""Compute all characteristic-two full-matrix graph periods in degree <=14."""
from collections import Counter
from itertools import product
import numpy as np

def family(sqnorm):
    return np.array([x for x in product(range(-2,3),repeat=4)
                     if len({i%2 for i in x})==1 and sum(i*i for i in x)==sqnorm])

def conjprod(a,b):
    aa=np.asarray(a);bb=np.asarray(b)
    return np.column_stack((np.sum(aa*bb,axis=-1),aa[...,0,None]*bb[...,1:]
           -bb[...,0,None]*aa[...,1:]-np.cross(aa[...,1:],bb[...,1:])))

def projected(q):
    return np.stack([3*q[...,0],q[...,1:].sum(axis=-1)],axis=-1)

def prod(p,q):
    return np.stack([p[...,0]*q[...,0]-3*p[...,1]*q[...,1],
                     p[...,0]*q[...,1]+p[...,1]*q[...,0]],axis=-1)

def census(first):
    unit=family(4)
    b,c,d=[unit[t] for t in np.array(list(product(range(24),repeat=3))).T]
    cd=conjprod(c,d)
    bc=prod(projected(b),projected(c))
    count=Counter()
    best=0
    for a in first:
        n=int(a@a)
        # Reduced quaternionic determinant (Schur complement), times 16.
        det=4*n+16-2*np.sum(cd*conjprod(a,b),axis=-1)
        for degree in (1,2):
            if 2*(1+degree+n//4+3)>14:continue
            mask=det==16*degree
            count[degree]+=int(mask.sum())
            delta=(prod(projected(a),projected(d))-bc)[mask]
            if len(delta):best=max(best,int(np.max(delta[:,0]**2+3*delta[:,1]**2)))
    return (count[1],count[2],best)

for n,expected in [(4,(110592,82944,2304)),(8,(82944,0,2736))]:
    assert len(family(n))==24
    ans=census(family(n))
    print(n,ans)
    assert ans==expected
