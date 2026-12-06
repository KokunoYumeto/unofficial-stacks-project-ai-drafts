from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial, isqrt
import json

def multiply(f,g):
    h={}
    for i,a in f.items():
        for j,b in g.items():
            if i&j==0:h[i|j]=h.get(i|j,0)+a*b
    return {i:a for i,a in h.items() if a}

def determinant(a):
    a=[list(row) for row in a];v=Q(1)
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:return Q(0)
        if j!=i:a[i],a[j]=a[j],a[i];v=-v
        pivot=a[i][i];v*=pivot
        for j in range(i+1,len(a)):
            t=a[j][i]/pivot
            for k in range(i+1,len(a)):a[j][k]-=t*a[i][k]
    return v

def check():
    n_checked=0
    for a in range(1,18):
        h={1<<i:Q(a) for i in range(6)}
        alpha={ (1<<i)|(1<<j):Q((3,-1,1)[sum(v>=2 for v in (i,j))],12*a*a) for i,j in combinations(range(6),2)}
        assert multiply(multiply(h,h),alpha)=={60:1}
        assert multiply(alpha,{60:1})=={63:Q(1,4*a*a)}
        for n in (0,3,6,9,12,15,18,21,24):
            diagonal=6*a*a;correction=Q(1,4*a*a)
            determinant_direct=determinant([[Q(diagonal)*(i==j)-correction for j in range(n)] for i in range(n)])
            assert determinant_direct==diagonal**n*(1-Q(n,24*a**4))
            if n==6:
                assert determinant_direct==Q(diagonal**6,4*a**4)*(4*a**4-1)
                assert isqrt(4*a**4-1)**2!=4*a**4-1
            n_checked+=1
    dims=[]
    for j in range(5):
        counts=[0]*3
        for s in range(j+1):
            counts[(2*s-j)%3]+=comb(6,s)*comb(6,j-s)
        dims.append(counts)
    corrections=[-2*sum((-1)**j*dims[j][a] for j in range(4))-dims[4][a] for a in range(3)]
    assert corrections==[-219,27,27]
    assert 5*factorial(6)==3600
    return dict(exact_determinants=n_checked,exterior_characters=dims,primitive_rank_offsets=corrections,example_n6_square_class='4 a^4 - 1',boundary_n24_a1=0)

if __name__=='__main__':print(json.dumps(check(),sort_keys=True,indent=2))
