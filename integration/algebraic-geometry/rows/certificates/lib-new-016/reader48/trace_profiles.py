"""Exact checks for the Newton fivefold and six-form boundary calculations."""
from collections import Counter
from fractions import Fraction
from itertools import combinations,product
from math import prod
def profiles(m):
    dims=(m,3,4-2*m,3,m)
    blocks=[]
    weights=[]
    for w,n in zip((-3,-1,0,1,3),dims):
        blocks.append(tuple(range(len(weights),len(weights)+n)))
        weights.extend([w]*n)
    allowed=[set(s) for s in combinations(range(10),4) if sum(weights[i] for i in s)==0]
    dist=Counter()
    for r in product(*(range(n+1) for n in dims)):
        if sum(r)!=5:continue
        plane=set(i for block,a in zip(blocks,r) for i in block[:a])
        equations=sum(len(s&plane)>=3 for s in allowed)
        dimension=sum(a*(n-a) for a,n in zip(r,dims))
        if m==1 and r[2]==1:dimension-=1
        dist[equations-dimension]+=1
    return len(allowed),dict(sorted(dist.items()))
expected=[(64,{5:2,7:2,9:2,10:3,12:1,14:2,17:2}),(30,{1:4,2:2,3:5,5:7,6:8,8:8,10:4}),(50,{2:4,6:2,8:6,9:6,11:8,12:2})]
for m,e in enumerate(expected):
    assert profiles(m)==e,(m,profiles(m),e)
def intersection(weights):
    n=len(weights);m=n-4;delta=4*m-m*(m-1)//2
    total=Fraction(0)
    for I in combinations(range(n),4):
        rest=[j for j in range(n) if j not in I]
        h=-sum(weights[i] for i in I)
        numerator=h**delta*prod(h-weights[j]-weights[k] for j,k in combinations(rest,2))
        denominator=prod(weights[j]-weights[i] for i in I for j in rest)
        total+=Fraction(numerator,denominator)
    return total
for n,a in ((10,785148),(12,1408575168)):
    for w in [tuple(range(1,n+1)),tuple(i*i+7 for i in range(1,n+1))]:
        assert intersection(w)==a
print('All three complete Newton profile counts and four exact Grassmannian localization evaluations agree.')
