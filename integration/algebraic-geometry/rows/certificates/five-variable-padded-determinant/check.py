"""Test the five-variable linear determinant for arbitrary padded forms."""
from collections import defaultdict
from itertools import product
from math import comb
import json
import numpy as np


def pairs(limit):
    return [(a,k-a) for k in range(limit+1) for a in range(k+1)]


def remove_one(pair):
    i = next(j for j in range(2) if pair[j])
    p=list(pair)
    p[i]-=1
    return tuple(p), i


def determinant(matrix, prime):
    """Gaussian elimination over F_p; matrix entries remain in [0,p)."""
    a=matrix.copy()%prime
    result=1
    for k in range(len(a)):
        nz=np.flatnonzero(a[k:,k])
        if not len(nz):return 0
        i=k+int(nz[0])
        if i!=k:
            a[[i,k],:]=a[[k,i],:]
            result=-result
        pivot=int(a[k,k])
        result=result*pivot%prime
        factors=(a[k+1:,k:k+1]*pow(pivot,-1,prime))%prime
        a[k+1:,k:]=(a[k+1:,k:]-factors*a[k:k+1,k:])%prime
    return result


def check(m, prime, point):
    L,*variables=point
    zero=(0,0)
    prefix={zero:0}
    suffix={zero:0}
    edges=defaultdict(int)
    cursor=1
    # Every node has a unique path to its side of the common root.
    for side,table in enumerate((prefix,suffix)):
        for a in pairs(m-2)[1:]:
            parent,i=remove_one(a)
            table[a]=cursor
            v,w=(table[parent],cursor) if side==0 else (cursor,table[parent])
            edges[v,w]-=variables[2*side+i]
            cursor+=1
    pextra=[]
    sextra=[]
    for side,extra in enumerate((pextra,sextra)):
        for i in range(2):
            extra.append(cursor)
            v,w=(0,cursor) if side==0 else (cursor,0)
            edges[v,w]-=variables[2*(1-side)+i]
            cursor+=1
    size=cursor
    assert size==m*m-m+3
    for i in range(1,size):edges[i,i]+=L
    value=0
    seed=27
    outliers=0
    for a in pairs(m):
        for b in pairs(m-sum(a)):
            seed=(83*seed+67)%1000003
            c=seed%prime
            k=sum(a)+sum(b)
            value=(value+c*pow(L,m-k,prime)*pow(variables[0],a[0],prime)*pow(variables[1],a[1],prime)*pow(variables[2],b[0],prime)*pow(variables[3],b[1],prime))%prime
            if sum(a)>m-2:
                aa,i=remove_one(a)
                w=suffix[b]
                if sum(aa)>m-2:
                    aa,j=remove_one(aa)
                    w=sextra[j]
                v=prefix[aa]
                label=variables[i]
                outliers+=1
            elif sum(b)>m-2:
                bb,i=remove_one(b)
                v=prefix[a]
                if sum(bb)>m-2:
                    bb,j=remove_one(bb)
                    v=pextra[j]
                w=suffix[bb]
                label=variables[2+i]
                outliers+=1
            else:
                v,w,label=prefix[a],suffix[b],L
            edges[v,w]+=c*label
    matrix=np.zeros((size,size),dtype=np.int64)
    for (i,j),w in edges.items():matrix[i,j]=w%prime
    expected=value*pow(L,size-m,prime)%prime
    actual=determinant(matrix,prime)
    assert actual==expected,(m,prime,point,actual,expected)
    return dict(m=m,prime=prime,point=point,size=size,monomials=comb(m+4,4),
                top_degree_cases=outliers,determinant=actual,expected=expected)


if __name__=='__main__':
    cases=[(m,p,point) for m in (3,4,7,17) for p,point in ((101,(5,7,11,13,17)),(103,(11,4,12,8,19)),(107,(0,4,8,15,21)))]
    print(json.dumps({'degree_tests':[check(*v) for v in cases],
                      'source_sizes_at_m17':{c:2*comb(17+c,c)-1 for c in range(2,7)},
                      'powers_at_m17':{c:17**c for c in range(2,7)}},indent=2))
