#!/usr/bin/env python3
"""Exact finite checks for the explicit height-two formulas and quintics.

These are finite computations, separate from the general proofs. Python's
integer arithmetic is exact. The F4 basis satisfies z^2+z+1=0.
Text and original code: CC0 1.0 Universal.
"""

from itertools import combinations, product
from math import comb, factorial
import json


def odd_marginals(p):
    n, m, modulus = p - 1, p + 1, p * p
    choose = [comb(m, a) for a in range(m + 1)]
    pair = [[0] * (m + 1) for _ in range(m + 1)]
    for a in range(m + 1):
        for b in range(m + 1 - a):
            pair[a][b] = factorial(m) // (
                factorial(a) * factorial(b) * factorial(m - a - b)
            )
    residues = [0] * (p - 1)
    # Enumerate all marginal vectors. No proof-derived case exclusions are used.
    for counts in product(range(m + 1), repeat=n):
        value = 1
        for a in counts:
            value = value * choose[a] % modulus
        for i, k in combinations(range(n), 2):
            value = value * pair[counts[i]][counts[k]] % modulus
        extra = 1
        for j in range(p - 1):
            residues[j] = (residues[j] + value * extra) % modulus
            extra = extra * choose[counts[0]] % modulus
    expected = [((-6 - 2 * j) * p) % modulus for j in range(p - 1)]
    assert residues == expected, (p, residues, expected)
    return {"prime": p, "j": list(range(p - 1)), "residues": residues}


def multiply4(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 4:
            a ^= 7
        b >>= 1
    return result


def power4(a, exponent):
    result = 1
    for _ in range(exponent):
        result = multiply4(result, a)
    return result


def projective_points(q):
    for pivot in range(5):
        for tail in product(range(q), repeat=4 - pivot):
            yield (0,) * pivot + (1,) + tail


def quintic_value(point, variant):
    a, b, c, s, t = point
    cubic = power4(a, 3)
    if variant:
        cubic ^= power4(b, 3) ^ power4(c, 3)
    result = multiply4(multiply4(s, t), cubic)
    for x in (s, a, b, c):
        result ^= power4(x, 5)
    return result ^ multiply4(a, power4(t, 4))


def central_four(variant):
    terms = [
        (3, 0, 0, 1, 1),
        (0, 0, 0, 5, 0),
        (5, 0, 0, 0, 0),
        (0, 5, 0, 0, 0),
        (0, 0, 5, 0, 0),
        (1, 0, 0, 0, 4),
    ]
    if variant:
        terms += [(0, 3, 0, 1, 1), (0, 0, 3, 1, 1)]
    return sum(
        all(sum(exponent[i] for exponent in triple) == 3 for i in range(5))
        for triple in product(terms, repeat=3)
    )


def quintics():
    rows = []
    for variant in (0, 1):
        counts = {
            q: sum(quintic_value(point, variant) == 0 for point in projective_points(q))
            for q in (2, 4)
        }
        coefficient = central_four(variant)
        assert counts == {2: 15, 4: 85 + 4 * variant}
        assert coefficient == 6 * variant
        rows.append({"variant": variant, "counts": counts, "a4": coefficient})
    return rows


def main():
    result = {
        "odd_prime_marginals": [odd_marginals(p) for p in (3, 5, 7)],
        "quintics": quintics(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
