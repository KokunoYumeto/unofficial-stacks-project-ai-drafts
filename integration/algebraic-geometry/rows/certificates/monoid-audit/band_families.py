"""Prepare orbit representatives for rectangular-band monoid enumeration.

Pipe output to band_tables. The command accepts an order between 5 and 10.
"""
from functools import lru_cache
from itertools import product, permutations, combinations_with_replacement
from math import gcd
import sys

def independent(rows):
    basis=[]
    for v in rows:
        row=list(v)
        for i,b in basis:
            if row[i]:
                a,c=b[i],row[i]
                row=[a*x-c*y for x,y in zip(row,b)]
        if any(row):
            x=next(k for k,a in enumerate(row) if a)
            g=gcd(*row)
            row=[a//g for a in row]
            if row[x]<0:row=[-a for a in row]
            basis.append((x,row))
            basis.sort()
    return tuple(tuple(r) for _,r in basis)

def make_scope(n,r,c):
    m=n-r*c-1
    left=list(product(range(r),repeat=r))
    right=list(product(range(c),repeat=c))
    actors=list(product(left,right))
    idx={a:i for i,a in enumerate(actors)}
    perms=list(product(permutations(range(r)),permutations(range(c))))
    def conj(t,p):
        inv=sorted(range(len(p)),key=p.__getitem__)
        return tuple(p[t[i]] for i in inv)
    conjugates=[[idx[conj(t,p),conj(u,q)] for t,u in actors] for p,q in perms]
    def coord(i,k):return int(i==k)
    def relations(t,u):
        # Balance (e_j u-e_0 u) tensor (e_i-e_0) against
        # (e_j-e_0) tensor (t e_i-t e_0) in the augmentation bases.
        return tuple(tuple((coord(u[j],h)-coord(u[0],h))*coord(i,k)
                       -coord(j,h)*(coord(t[i],k)-coord(t[0],k))
                       for h in range(1,c) for k in range(1,r))
                     for j in range(1,c) for i in range(1,r))
    rel=[independent(relations(*a)) for a in actors]
    dim=(r-1)*(c-1)
    @lru_cache(None)
    def combine(current,other):
        return independent(current+other)
    def generate(selected,start,rows):
        if len(selected)==m:
            if any(tuple(sorted(s[k] for k in selected))<selected for s in conjugates):
                return
            word=[v for k in selected for tu in actors[k] for v in tu]
            print(n,r,c,int(len(rows)<dim),*word)
            return
        for i in range(start,len(actors)):
            after=combine(rows,rel[i])
            if n<10 or len(after)<dim:
                generate(selected+(i,),i,after)
    generate((),0,())

if __name__=='__main__':
    n=int(sys.argv[1])
    for r in range(2,n):
        for c in range(2,n):
            if r*c < n:
                make_scope(n,r,c)
