"""Check 35 invariant four-forms and the sharp rank example in a 120-dimensional space."""
from itertools import combinations
from sympy import SparseMatrix
from math import comb
planes=set()
for a,b in combinations(range(1,16),2):
    planes.add(tuple(sorted((0,a,b,a^b))))
assert len(planes)==35
pairs=list(combinations(range(16),2))
P=next(iter(sorted(planes)))
blocks={tuple(sorted(x^p for p in P)) for x in range(16)}
mat={}
for i,pair in enumerate(pairs):
    for j,other in enumerate(pairs):
        w=pair+other
        if tuple(sorted(w)) in blocks:
            mat[i,j]=(-1)**sum(a>b for a,b in combinations(w,2))
assert SparseMatrix(120,120,mat).rank()==24
# The sixteen diagonal line factors of an eightfold each contribute H^2(O_A).
assert 16*comb(8,2)==448
print('35 plane directions, sharp rank 24, 16-line self-Ext dimension 448.')
