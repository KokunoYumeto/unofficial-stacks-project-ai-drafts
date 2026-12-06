"""Hilbert symbol against the unramified-plane twist and arbitrary complement."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from random import Random
import json

def unit(a,p):
    a=Q(a);u,w=a.numerator,a.denominator;k=0
    while u%p==0:u//=p;k+=1
    while w%p==0:w//=p;k-=1
    m=8 if p==2 else p
    return k,u*pow(w,-1,m)%m
def hilbert(a,b,p):
    i,u=unit(a,p);j,v=unit(b,p)
    if p==2:
        parity=((u-1)//2)*((v-1)//2)+i*((v*v-1)//8)+j*((u*u-1)//8)
    else:
        char=lambda x:int(pow(x,(p-1)//2,p)!=1)
        parity=i*j*((p-1)//2)+j*char(u)+i*char(v)
    return -1 if parity%2 else 1
def hasse(form,p):return prod(hilbert(a,b,p) for a,b in combinations(form,2))
def run():
    count=0;rng=Random(20261206)
    for p in (2,3,5,7,11,13,17,19):
        u=5 if p==2 else next(t for t in range(2,p) if pow(t,(p-1)//2,p)!=1)
        assert hilbert(p,u,p)==-1
        for dim in range(10):
            for _ in range(15):
                rational=lambda:Q(rng.choice([-1,1])*rng.randint(1,95),rng.randint(1,95))*Q(p)**rng.randint(-2,3)
                c=[rational() for _ in range(dim)];a=rational();exponent=rng.randrange(1,6)
                plane=[a,-a*u];other=[Q(p)**exponent*x for x in plane]
                x=hasse(c+plane,p);y=hasse(c+other,p)
                assert prod(c+other)/prod(c+plane)==p**(2*exponent)
                assert x*y==(-1)**exponent;count+=1
    print(json.dumps(dict(exact_hasse_ratios=count,complement_ranks=list(range(10)),primes=[2,3,5,7,11,13,17,19],pole_orders=[1,2,3,4,5]),sort_keys=True,indent=2))
if __name__=='__main__':run()
