"""Small independent spectra in the calculations D-BI-21a and D-SPW-02."""
from collections import Counter
from itertools import permutations, product
from math import lcm

def lengths(p):
    seen=set()
    ans=[]
    for x in range(len(p)):
        if x in seen:
            continue
        y=x
        k=0
        while y not in seen:
            k+=1
            seen.add(y)
            y=p[y]
        ans.append(k)
    return ans

def deleted_support(p):
    cycles=lengths(p)
    order=lcm(*cycles)
    multiplicities=Counter()
    for k in cycles:
        multiplicities.update((j*order//k for j in range(k)))
    multiplicities[0]-=1
    return len(p)-1-max(multiplicities.values())

def a6():
    distributions={0:Counter(),1:Counter()}
    for p in permutations(range(6)):
        if p==tuple(range(6)):
            continue
        sign=(6-len(lengths(p)))%2
        distributions[sign][deleted_support(p)]+=1
    assert min(distributions[0])==2 and min(distributions[1])==1
    assert distributions[1][1]==15
    return distributions

def sp4():
    # In the Schrödinger model the Siegel Levi acts by a determinant
    # scalar times a permutation of F_3^2; ignore the common scalar.
    points=list(product(range(3),repeat=2))
    def representative(v):
        return min(v,tuple((-a)%3 for a in v))
    basis=sorted({representative(v) for v in points})
    perm=[basis.index(representative(((-a)%3,b))) for a,b in basis]
    parts=sorted(lengths(perm))
    assert parts==[1,1,1,2]
    return parts

if __name__=='__main__':
    print('A6 and odd coset, deleted degree five:',a6())
    print('Sp4(3) Levi involution on five even Weil basis vectors:',sp4())
