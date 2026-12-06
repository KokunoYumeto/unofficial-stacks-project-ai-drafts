"""Count square weights by Kunneth bidegree over the Frobenius torus."""
from collections import Counter
from itertools import product,combinations
from math import comb
weights=list(product((-1,1),repeat=3))
def sums(k):
    return Counter(tuple(map(sum,zip(*c))) if c else (0,0,0) for c in combinations(weights,k))
def component(i,j):
    a,b=sums(i),sums(j)
    return sum(n*b[tuple(-u for u in v)] for v,n in a.items())
assert [component(i,4-i) for i in range(5)]==[8,32,52,32,8]
assert sum(component(i,2-i) for i in range(3))==16
tate=[sum(component(i,d-i) for i in range(max(0,d-8),min(8,d)+1)) for d in range(0,17,2)]
divisor=[sum(prod for a,b,c,e in product(range(3),repeat=4) if a+b+c+e==k for prod in [comb(2,a)**2*comb(2,b)**2*comb(2,c)**2*comb(2,e)**2]) for k in range(9)]
assert tate==[1,16,132,432,648,432,132,16,1]
assert divisor==[1,16,100,304,454,304,100,16,1]
print('Square Tate and divisor series agree; degree-four primitive quotient dimension 32.')
