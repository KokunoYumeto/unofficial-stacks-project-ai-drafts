"""Check lib-0768's non-idempotent canonical coefficient ideal, with integer top fibre.

An ideal of the three-element fork is a bitmask; meet is intersection. A
linear functional on the free rank-two Q-module is fixed by its two values
on the basis vectors. The incidence ring block is Z when source <= target
and zero otherwise. The canonical subblock is Z precisely when an admissible
functional takes value top on the target, since all lower coefficients vanish.
"""
from itertools import product

Q = (0, 1, 3, 5, 7)
top = 7
points = tuple(product(Q, repeat=2))


def leq(x, y):
    return (x & y) == x


def evaluate(d, x):
    return (d[0] & x[0]) | (d[1] & x[1])


def admissible(d, source):
    for x in points:
        value = evaluate(d, x)
        if not all(leq(value & u, v) for u, v in zip(source, x)):
            return False
    return True


functionals = {
    source: tuple(d for d in points if admissible(d, source))
    for source in points
}
ideal = {
    (source, target)
    for source, choices in functionals.items()
    for target in points
    if any(evaluate(d, target) == top for d in choices)
}
assert all(all(leq(x, y) for x, y in zip(source, target)) for source, target in ideal)
square = {(a, c) for a, b in ideal for b2, c in ideal if b == b2}
assert square <= ideal
o, k = (0, 0), (3, 5)
assert (o, k) in ideal and (o, k) not in square
assert {source for source, target in ideal if target == k} == {o}
assert (o, o) not in ideal
print(f'{len(points)} supports, {len(points)} functionals, {len(points)**2} source/target pairs')
print(f'{len(ideal)} integral blocks in J and {len(square)} in J squared')
print(f'J({o},{k}) = Z; its square block is zero')
