"""Replay the F_7 Cartier example using sparse polynomials and the defining residue rule."""
from collections import defaultdict
from itertools import product
from math import factorial

p = 7
def add(a,b):
    q = defaultdict(int,a)
    for e,c in b.items(): q[e] += c
    return {e:c%p for e,c in q.items() if c%p}
def mul(a,b):
    q = defaultdict(int)
    for (i,j,k),c in a.items():
        for (u,v,w),d in b.items(): q[i+u,j+v,k+w] += c*d
    return {e:c%p for e,c in q.items() if c%p}
def power(a,n):
    t={(0,0,0):1}
    while n:
        if n%2: t=mul(t,a)
        n//=2
        if n: a=mul(a,a)
    return t
def cartier_product(a,b):
    q=defaultdict(int)
    grouped=defaultdict(list)
    for e,c in a.items(): grouped[tuple(i%p for i in e)].append((e,c))
    for (i,j,k),c in b.items():
        for (u,v,w),d in grouped[(6-i)%p,(6-j)%p,(6-k)%p]:
            q[(i+u-6)//p,(j+v-6)//p,(k+w-6)//p] += c*d
    return {e:c%p for e,c in q.items() if c%p}
def digit_power(form,r):
    d=power(form,6)
    t={(0,0,0):1}
    for j in range(r):
        m=p**j
        t=mul(t,{(i*m,k*m,l*m):c for (i,k,l),c in d.items()})
    return t
for r in (1,2,3):
    P=p**r;b=3*(P-1)
    g={(3,0,0):1,(0,3,0):1,(0,0,3):1};A={**g,(3,0,0):2}
    f=add(mul(g,{(b,0,0):1}),{tuple(i*P for i in e):v for e,v in g.items()})
    sixth=power(f,6);h=add(digit_power(g,r),{(b,0,0):1});q={(P-1,P-1,P-1):1}
    for _ in range(r): q=cartier_product(sixth,q)
    assert q==digit_power(A,r) and len(q)==28**r
    assert cartier_product(sixth,h)=={e:6*c%7 for e,c in h.items()}
    print(f'r={r}, P={P}, cofactor support={len(h)}, final support={len(q)}, eigenvalue=6')
