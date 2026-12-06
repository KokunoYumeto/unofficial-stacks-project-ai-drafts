"""Reconstruct results-library 775.1–2 by exact subset enumeration."""
from fractions import Fraction
from itertools import combinations
from math import prod


def minimal_nonempty(rows):
    return sorted(r for r in rows if r and not any(
        s and s != r and (r & s) == s for s in rows))


def defect(lower, roots):
    a = len(lower)
    avoiding = [{x for x in lower if (x & r) != r} for r in roots]
    if not avoiding:
        return (Fraction(0), Fraction(0), Fraction(0))
    probabilities = [Fraction(len(d), a) for d in avoiding]
    delta = a * prod(probabilities) - 1
    prefix = avoiding[0]
    error = Fraction(0)
    slack = Fraction(0)
    for j, others in enumerate(avoiding[1:], 1):
        next_prefix = prefix & others
        missing = {x & y for x in prefix for y in others} - lower
        sigma = a * (len(next_prefix) + len(missing)) - len(prefix)*len(others)
        assert sigma >= 0
        suffix = prod(probabilities[j+1:])
        error += len(missing)*suffix
        slack += Fraction(sigma,a)*suffix
        prefix = next_prefix
    assert prefix == {0} and delta == error-slack
    return delta, error, slack


assert defect({0,3,7,12,13,15},(3,12)) == (Fraction(1,2),3,Fraction(5,2))
assert defect({0,5,6,7,11,15},(5,6,11))[:2] == (0,5)
assert defect({0,5,6,7,11,15},(5,11,6))[:2] == (0,4)
upper = {3,7,13,15}
five = {0,3,7,12,13,15} | {16+x for x in upper}
assert all((x|y) in five for x in five for y in five)
assert [sum(bool(x & (1<<i)) for x in five) for i in range(5)] == [8,6,7,5,4]
print('Five-coordinate degrees 8,6,7,5,4. First defect 1/2, error 3, slack 5/2. Second error 5 or 4.')

families = pivots = nontrivial = products = nonempty_roots_twice = 0
for flags in range(1<<14):
    family = {0,15} | {i+1 for i in range(14) if flags & (1<<i)}
    if not all((x|y) in family for x in family for y in family):
        continue
    families += 1
    bits = [1,2,4,8]
    degrees = {bit:sum(bool(r&bit) for r in family) for bit in bits}
    for bit, b in degrees.items():
        if b != max(degrees.values()):
            continue
        pivots += 1
        lower = {r for r in family if not r&bit}
        roots = minimal_nonempty(lower)
        if roots:
            nontrivial += 1
            forward = defect(lower, roots)
            reverse = defect(lower, list(reversed(roots)))
            assert forward[0] == reverse[0]
            nonempty_roots_twice += 2
        members = sorted(lower - {0})
        for size in range(1, len(members)+1):
            for actions in combinations(members, size):
                if any(a & c for a,c in combinations(actions,2)):
                    continue
                bound = []
                for r in actions:
                    m = max(sum(bool(x&s) for x in lower) for s in bits if s&r)
                    assert m < b
                    bound.append(b-m)
                assert prod(bound) >= b**(size-1)
                products += 1
print('families, maximizing pivots, nontrivial lower-fibre/pivot cases, distinct action tests:',families,pivots,nontrivial,products)
assert (families,pivots,nontrivial,products) == (2271,3416,3056,6312)
print(f'Both root orders tested in each of {nontrivial} cases ({nonempty_roots_twice} evaluations, with repetitions for short lists).')
