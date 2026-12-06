"""Enumerate the two Fourier flag orders and the simultaneous affine normalizer."""
from collections import Counter
from itertools import permutations, product

labels = range(4)
perms = list(permutations(labels))
affine = list(product((1, 3), labels, labels))
def act(pair, g):
    row, col = pair
    a, b, d = g
    return (tuple((a*i+b)%4 for i in row), tuple((pow(a,-1,4)*i+d)%4 for i in col))
def dual(pair):
    row, col = pair
    return row[::-1], tuple((-j)%4 for j in col[::-1])
def opposite(pair):
    row, col = pair
    # The 1- and 3-minors of F_4 and its inverse are nonzero.
    # The only remaining determinant is a nonzero unit times (1-i^e).
    return (row[3]-row[2])*(col[1]-col[0])%4 != 0

remaining = set(product(perms, repeat=2))
totals = Counter()
while remaining:
    x = min(remaining)
    orbit = {act(x, g) for g in affine}
    assert len(orbit) == 32
    remaining.difference_update(orbit)
    assert all(opposite(y) == opposite(x) for y in orbit)
    self_dual = [g for g in affine if act(x, g) == dual(x)]
    assert len(self_dual) <= 1
    # The inverse transpose inverts the principal element.  Its lift fixes it
    # pointwise precisely if the affine multiplier is also -1.
    totals['all'] += 1
    totals['opposite'] += opposite(x)
    totals['outer-fixed'] += bool(self_dual)
    if self_dual:
        assert opposite(x)
        totals['symplectic'] += self_dual[0][0] == 3
assert dict(totals) == {'all':18, 'opposite':16, 'outer-fixed':8, 'symplectic':4}
print(dict(totals))
