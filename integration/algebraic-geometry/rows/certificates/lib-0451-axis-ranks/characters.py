"""Recover the residual-rank constants on the three- and four-centre axes."""
from itertools import combinations
from math import comb


def ambient_character(order, degree):
    characters = [1] * 6 + [order - 1] * 6
    result = [0] * order
    for selection in combinations(characters, degree):
        result[sum(selection) % order] += 1
    return result


def residual_constant(order):
    # The Euler representation has leading 3600*c/order in every character.
    # At order three both nonidentity fixed loci consist of 729 points.
    fixed_term = [486, -243, -243] if order == 3 else [0] * 4
    # The marked orbit is one regular representation.
    result = [value - 1 for value in fixed_term]
    for degree in range(5):
        sign = (-1)**degree * (1 if degree == 4 else 2)
        result = [a - sign*b for a, b in zip(result, ambient_character(order, degree))]
    return result


if __name__ == '__main__':
    assert [residual_constant(order) for order in (3, 4)] == [
        [266, -217, -217], [-330, 231, -301, 231]]
    assert comb(6, 3)**2 - comb(6, 2)**2 == 175
    assert comb(12, 6) - comb(12, 4) == 429
    for order in (3, 4):
        print(order, residual_constant(order))
    print('primitive middle ranks', 175, 429)
