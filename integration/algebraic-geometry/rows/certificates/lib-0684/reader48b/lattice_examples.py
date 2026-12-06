"""Exhaustive small matching and cocycle checks used in the split-support repairs."""
from itertools import permutations, product
from fractions import Fraction

def matching_levels(M):
    levels=[]
    for perm in permutations(range(len(M))):
        level=3
        for i,j in enumerate(perm):
            level &= M[i][j]
        levels.append(level)
    return levels

matrix=((1,2),(2,1))
assert matching_levels(matrix)==[1,2]
assert 1 | 2 == 3 and 3 not in matching_levels(matrix)
for xs in product(range(4),repeat=4):
    M=(xs[:2],xs[2:])
    lv=matching_levels(M)
    for level in range(4):
        survives=any(all(M[i][j]&level==level for i,j in enumerate(p)) for p in permutations(range(2)))
        assert survives==any(x&level==level for x in lv)

def f(x,y): return 2 if (x,y)==(1,1) else 1
def phi(x,y,z):
    return Fraction(f(x,y)*f((x+y)%3,z),f(y,z)*f(x,(y+z)%3))
assert phi(1,1,2)==2
for x,y,z,w in product(range(3),repeat=4):
    assert phi(y,z,w)*phi(x,(y+z)%3,w)*phi(x,y,z)==phi((x+y)%3,z,w)*phi(x,y,(z+w)%3)
for a,b,c in product(range(4),repeat=3):
    assert ((a&b)&c)==(a&(b&c))
assert (2*3)%6==0 and 2%6 and 3%6
print('Checked all 256 two-by-two support matrices at all four levels, both counterexamples, and all 81 normalized cocycle pentagons.')
