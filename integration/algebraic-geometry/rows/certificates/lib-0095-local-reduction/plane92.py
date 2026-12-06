"""Recover all local points, Hessian identities and distinguishing flex counts for the 92 printed plane cubics."""
import argparse
import itertools
import json
import re
from fractions import Fraction
from functools import lru_cache
from math import prod
from pathlib import Path

import numpy as np
from sympy import Matrix, factorint

exponents=[(i,j,3-i-j) for i in range(3,-1,-1) for j in range(3-i,-1,-1)]
sample=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1),(1,1,1)]


def evaluate(coeffs,point,indices=()):
    total=0
    for coeff,term in zip(coeffs,exponents):
        powers=list(term)
        for i in indices:
            coeff*=powers[i]
            if not coeff:break
            powers[i]-=1
        if coeff:total+=coeff*prod(p**v for p,v in zip(point,powers))
    return total


inverse=Matrix([[prod(p**v for p,v in zip(row,term)) for term in exponents] for row in sample]).inv()


def hessian(coeffs):
    a=[]
    for v in sample:
        xx,yy,zz,xy,xz,yz=[evaluate(coeffs,v,pair) for pair in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]]
        det=xx*yy*zz+2*xy*xz*yz-xx*yz*yz-yy*xz*xz-zz*xy*xy
        assert det%2==0
        a.append(-det//2)
    c=inverse*Matrix(a)
    assert all(z.q==1 for z in c)
    return [int(z) for z in c]


def v_p(n,p):
    if n==0:return 100
    k=0
    while n%p==0:n//=p;k+=1
    return k


def hensel(F,p):
    for pivot in (2,0,1):
        var=([0,1] if pivot==2 else [1] if pivot==0 else [])
        for fixed in range(p if len(var)==2 else 1):
            entries=[0,0,0];entries[pivot]=1
            if len(var)==2:entries[1]=fixed
            if var:entries[var[0]]=np.arange(p,dtype=np.int64)
            values=evaluate(F,entries)%p
            sols=np.flatnonzero(values==0) if var else ([0] if values==0 else [])
            for s in sols:
                z=entries.copy()
                if var:z[var[0]]=int(s)
                v=v_p(evaluate(F,z),p)
                k=min(v_p(evaluate(F,z,(i,)),p) for i in range(3))
                if v>2*k:return z
                if p<=19 and k==1:
                    for i,j in itertools.product(range(p),repeat=2):
                        w=z.copy()
                        others=[t for t in range(3) if t!=pivot]
                        w[others[0]]+=p*i;w[others[1]]+=p*j
                        k1=min(v_p(evaluate(F,w,(t,)),p) for t in range(3))
                        if v_p(evaluate(F,w),p)>2*k1:return w
    raise ValueError(('no primitive Hensel vector',p,F))


@lru_cache(None)
def plane(p):
    z=np.arange(p,dtype=np.int64)
    return (np.concatenate((np.tile(z,p),np.ones(p,dtype=int),[0])),
        np.concatenate((np.repeat(z,p),z,[1])),np.concatenate((np.ones(p*p,dtype=int),np.zeros(p+1,dtype=int))))


def split(paper,lab):
    txt=paper.split('label{tab-selmer-plane92-'+lab+'}',1)[1].split(r'\end{longtable}',1)[0]
    return [s.split(r'\\')[0].split('&') for s in txt.splitlines() if re.match(r'^\$[CQ]\$&',s)]


def main(paper):
    refs={(s,int(d)):(list(map(int,p.split(','))),[list(map(int,w[2:-2].split(','))) for w in rest]) for s,d,p,*rest in split(paper,'profiles')}
    records=[]
    for fam,d,idx,*coeff in split(paper,'equations'):
        D,i,F=int(d),int(idx),list(map(int,coeff));H=hessian(F)
        c4,c6=(48*D,0) if fam=='$Q$' else (0,5832*D*D)
        assert hessian(H)==[3*c4*c4*f-2*c6*h for f,h in zip(F,H)]
        for ell in [-1,1]:
            assert hessian([ell*f+h for f,h in zip(F,H)])==[3*(c4*ell**2+2*c6*ell+c4**2)*f+(ell**3-3*c4*ell-2*c6)*h for f,h in zip(F,H)]
        primes,expect=refs[fam,D]
        got=[int(np.sum((evaluate(F,plane(p))%p==0)&(evaluate([h%p for h in H],plane(p))%p==0))) for p in primes]
        assert got==expect[i-1] and 0 in got and len({tuple(w) for w in expect})==4
        local={int(p):hensel(F,int(p)) for p in factorint(abs(6*D))}
        records.append({'family':fam[1],'D':D,'index':i,'profile_primes':primes,'flex_counts':got,'local_vectors':local})
    assert len(records)==92 and sum(len(r['local_vectors']) for r in records)==312
    print(json.dumps(records,separators=(',',':')))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('december_paper',type=Path)
    main(parser.parse_args().december_paper.read_text())
