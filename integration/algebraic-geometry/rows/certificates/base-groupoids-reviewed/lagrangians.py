"""Enumerate maximal isotropic planes of finite symplectic four-space and the Hesse residue classes."""
from itertools import combinations,permutations,product
from collections import Counter
from math import isqrt
import json


def planes(q):
    def pair(x,y):return (x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1])%q
    def line(x):
        scale=pow(next(y for y in x if y),-1,q)
        return tuple(v*scale%q for v in x)
    incidences=Counter();count=0
    for i,j in combinations(range(4),2):
        slots=[(r,k) for r,pivot in enumerate([i,j]) for k in range(pivot+1,4) if k!=j]
        for data in product(range(q),repeat=len(slots)):
            basis=[[int(k==h) for k in range(4)] for h in [i,j]]
            for idx,(r,k) in enumerate(slots):basis[r][k]=data[idx]
            v,w=basis
            if pair(v,w):continue
            count+=1;incidences[line(w)]+=1
            for a in range(q):incidences[line(tuple((v[k]+a*w[k])%q for k in range(4)))]+=1
    assert count==(q+1)*(q*q+1)==len(incidences) and set(incidences.values())=={q+1}
    T=(1+isqrt(8*q**4-7))//2
    return {'prime':q,'planes':count,'planes_through_each_line':q+1,'theta_avoidance_lower_bound':(q+1)*(q*q+1-T//2)}

def orbit(x):return set(tuple((s*v)%3 for v in w) for w in permutations(x) for s in [-1,1])
patterns={'A':[-1,-1,-1],'B':[0,0,0],'C':[1,1,1],'D':[2,1,1],'E':[3,1,1]}
s2=orbit(patterns['B'])|orbit(patterns['D']);s4=orbit(patterns['A'])|orbit(patterns['C'])|orbit(patterns['E']);assert not (s2&s4)
if __name__=='__main__':print(json.dumps({'symplectic_four_spaces':[planes(p) for p in [3,5,7,11]],'order_two_residue_orbit':sorted(s2),'order_four_residue_orbit':sorted(s4)},indent=2))
