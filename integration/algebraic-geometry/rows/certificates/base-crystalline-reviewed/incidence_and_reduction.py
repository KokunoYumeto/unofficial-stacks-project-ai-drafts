"""Direct finite marginal enumeration and independent elliptic point counts."""
from math import comb
from pathlib import Path
from itertools import product,combinations
import json

def marginal_count(p):
    n=p-1;M=p+1;mod=p*p
    one=[comb(M,r) for r in range(M+1)]
    pair=[[a*comb(M-r,s) if r+s<=M else 0 for s in range(M+1)] for r,a in enumerate(one)]
    out=[0]*p
    for rs in product(range(M+1),repeat=n):
        v=1
        for r in rs:v=v*one[r]%mod
        if v:
            for r,s in combinations(rs,2):
                v=v*pair[r][s]%mod
                if not v:break
        for j in range(p):
            out[j]=(out[j]+v)%mod;v=v*one[rs[0]]%mod
    assert all(value==(-6-2*j)*p%mod for j,value in enumerate(out));return out

def points(p,a,b):
    squares=[0]*p
    for y in range(p):squares[y*y%p]+=1
    return 1+sum(squares[(x**3+a*x+b)%p] for x in range(p))

def run():
    primes=[n for n in range(5,200) if all(n%i for i in range(2,int(n**.5)+1))]
    eis=[[p,points(p,0,1)] for p in primes]
    j1728=[[p,points(p,-1,0)] for p in primes]
    for data,q in [(eis,3),(j1728,4)]:
        for p,n in data:assert ((p+1-n)%p==0)==(p%q==q-1)
    return dict(replica_marginals={p:marginal_count(p) for p in [3,5,7]},Eisenstein=eis,j1728=j1728)
if __name__=='__main__':print(json.dumps(run(),indent=2))
