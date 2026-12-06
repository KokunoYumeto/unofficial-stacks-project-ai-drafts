"""Recompute the small Bernoulli exceptions and the two CM local examples.

Requires Python 3 and SymPy. The only role of factorint is to suggest factors.
The verifier recursively proves every alleged prime via the full Lucas criterion.
"""
from fractions import Fraction
from functools import cache
from math import comb, gcd, prod
from sympy import cyclotomic_poly, factorint, resultant, symbols


@cache
def certify_prime(q):
    if q == 2:
        return
    assert q >= 3 and q % 2
    factors = {int(r): int(k) for r, k in factorint(q - 1).items()}
    assert prod(r**k for r, k in factors.items()) == q - 1
    for r in factors:
        certify_prime(r)
        for a in range(2, q):
            if pow(a, q - 1, q) == 1 and gcd(pow(a, (q - 1)//r, q) - 1, q) == 1:
                break
        else:
            raise ValueError((q, r))


def bernoullis(n):
    values = [Fraction(1)]
    for j in range(1, n + 1):
        values.append(-sum(comb(j + 1, k) * b for k, b in enumerate(values)) / (j + 1))
    return values


def check_reflection():
    expected = {
        16: [151628697551], 17: [26315271553053477373], 18: [154210205991661],
        19: [1897170067619], 20: [1520097643918070802691], 22: [67568238839737],
        23: [153289748932447906241], 24: [47464429777438199], 25: [4534045619429],
        26: [1120412849144121779], 27: [19088082706840550550313],
        28: [6235242049, 37349583369104129], 29: [109317926249509865753025015237911],
        30: [28765594733083851481],
    }
    values = bernoullis(62)
    for m in range(1, 31):
        numerator = abs(values[2 + 2*m].numerator)
        factors = {int(q): int(k) for q, k in factorint(numerator).items()}
        assert prod(q**k for q, k in factors.items()) == numerator
        for q in factors:
            certify_prime(q)
        assert sorted(q for q in factors if q >= 2**31) == expected.get(m, [])
    print("All 30 Bernoulli rows and 15 exceptional primes verified.")


def check_ray_primes():
    assert pow(9, 4, 25) == 11 and pow(33, 6, 49) == 8
    x = symbols("x")
    assert resultant(cyclotomic_poly(21, x), 1 + x - x**3, x) == 43
    assert resultant(cyclotomic_poly(7, x), x + x**2 + x**4, x)**2 == 64
    for p, a, b, trace in [(5, -1, 0, -2), (7, 0, 1, -4)]:
        points = 1 + sum((y*y - x*x*x - a*x - b) % p == 0
                         for x in range(p) for y in range(p))
        assert p + 1 - points == trace
    print("Both inertia powers, principal ideal norms and Frobenius traces verified.")


if __name__ == "__main__":
    check_reflection()
    check_ray_primes()
