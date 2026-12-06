"""Exact p-adic weighted-minor bounds and attainment in the linear system."""
from fractions import Fraction
from itertools import combinations,permutations,product
import json
from random import Random

def det(A):
    d=len(A)
    result=0
    for pi in permutations(range(d)):
        value=(-1)**sum(pi[i]>pi[j] for i,j in combinations(range(d),2))
        for i,j in enumerate(pi):
            value*=A[i][j]
        result+=value
    return result
def valuation(x,p):
    if not x:return float('inf')
    x=Fraction(x)
    def vp(i):
        v=0
        while i%p==0:
            i//=p;v+=1
        return v
    return vp(x.numerator)-vp(x.denominator)
def inverse(matrix):
    d=len(matrix);D=det(matrix)
    return [[Fraction((-1)**(i+j)*det([r[:i]+r[i+1:] for k,r in enumerate(matrix) if k!=j]),D)
                for j in range(d)] for i in range(d)]
def evaluate(matrix,vector):
    return [sum(a*b for a,b in zip(row,vector)) for row in matrix]

rng=Random(713211)
systems=witnesses=rank3=0
for p,d in product((3,5,7),(2,3)):
    for trial in range(130):
        size=d+1+trial%2
        heights=[rng.randrange(0,2) for _ in range(d)]
        M=[[ (p**rng.randrange(1,5)*rng.randrange(1,p))**(p**a) for a in heights] for _ in range(size)]
        h=[rng.randrange(1,15) for _ in range(size)]
        allbases=[]
        for J in combinations(range(size),d):
            sub=[M[j] for j in J]
            D=det(sub)
            if not D:continue
            inv=inverse(sub)
            bounds=[min(h[j]+valuation(c,p) for j,c in zip(J,row)) for row in inv]
            allbases.append((valuation(D,p)-sum(h[j] for j in J),J,inv,bounds))
        if not allbases:continue
        score,J,inv,bounds=min(allbases,key=lambda x:x[0])
        assert all(bounds[i]==max(base[3][i] for base in allbases) for i in range(d))
        for i in range(d):
            col=min(range(d),key=lambda k:h[J[k]]+valuation(inv[i][k],p))
            v=[row[col]*p**h[J[col]] for row in inv]
            assert valuation(v[i],p)==bounds[i]
            assert all(valuation(z,p)>=hr for z,hr in zip(evaluate(M,v),h))
            witnesses+=1
        systems+=1;rank3+=d==3
# Equal entry valuations need not determine the determinant valuation.
p=5
assert valuation(det([[p,p],[p,p+p**2]]),p)==3
assert valuation(det([[p,p],[p,2*p]]),p)==2
assert det([[p,p],[p,p]])==0
asymmetric=0
for p,a in product((5,7),range(1,4)):
    n=p**a
    for B,A,U,W in combinations(range(1,10),4):
        for K in (3,12,70,400):
            V=K+7
            Hm=min(p*A,p*n*B,K+B,V+B)
            Hp=min(p*U,p*n*W,K+U,V+U)
            delta=U+n*B
            assert A+n*W>delta
            bound_z=min(Hm+U,Hp+A)-delta
            assert bound_z==min(p*A-n*B,(p-1)*n*B,K-(n-1)*B)
            assert min(Hm+n*W,Hp+n*B)-delta>=min((p-1)*U,K)
            asymmetric+=1
print(json.dumps(dict(weighted_full_rank_systems=systems,dimension_three_systems=rank3,
        attaining_gradient_vectors=witnesses,asymmetric_power_comparisons=asymmetric,
        equal_slope_determinants=[3,2,"infinity"]),indent=2))
