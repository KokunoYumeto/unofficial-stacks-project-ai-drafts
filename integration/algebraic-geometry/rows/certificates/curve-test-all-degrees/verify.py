from itertools import combinations,product
from math import factorial
import json

def wedge(m,n):
    if m&n:return 0,0
    sign=1
    for j in range(n.bit_length()):
        if n>>j&1:sign*=(-1)**((m>>(j+1)).bit_count())
    return m|n,sign

def product_class(pairs):
    ans=0
    for i in pairs:ans|=3<<(2*i)
    return ans

def intersect(dim,a,b,power):
    mask,s=wedge(a,b)
    if not s:return 0
    total=0
    for chosen in combinations(range(dim),power):
        v,t=wedge(mask,product_class(chosen))
        if v==(1<<(2*dim))-1:total+=s*t*factorial(power)
    # Even cohomological degree: the two cross-terms agree and pure squares vanish.
    return 2*total

def mixed_curve_pair(b,d,k):
    dim=b+d
    aa=1;bb=2
    for i in range(k):aa|=1<<(2*(b+i));bb|=1<<(2*(b+i)+1)
    return aa,bb

cases=0
for b in range(1,6):
    for d in range(1,9):
        for r in range(1,(d+1)//2+1):
            k=2*r-1;m=b-1+d-k
            a,c=mixed_curve_pair(b,d,k);x,y=mixed_curve_pair(1,d,k)
            # An (m+1)-fold hyperplane product cannot survive on either mixed summand.
            for j in combinations(range(b+d),m+1):
                mask=product_class(j)
                assert not wedge(a,mask)[1] and not wedge(c,mask)[1]
            numerator=intersect(b+d,a,c,m)
            denominator=intersect(1+d,x,y,d-k)
            assert denominator!=0 and numerator==factorial(m)//factorial(d-k)*denominator
            cases+=1
print(json.dumps({'exact_mixed_exterior_products':cases,'base_genera':[1,5],'ambient_dimensions':[1,8]},indent=2))
