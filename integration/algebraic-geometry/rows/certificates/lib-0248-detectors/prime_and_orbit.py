"""Exact finite checks for the prime cutoff and the two signed Weyl actions."""
from itertools import permutations
from math import factorial, isqrt, prod
import json


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def verify_cutoff():
    primes = [p for p in range(2, 69) if prime(p)]
    tests = []
    for n in range(31, 69):
        for a in (1, 2):
            product = prod(p for p in primes if p <= n and p % 3 == a)
            assert product**4 * 4**(n + 1) > 11**(n + 1)
            tests.append((n, a, product))
    assert 16 * 2072**2 < 69 * 1000**2
    assert 7 * 13 * 19 == prod(p for p in primes if p < 31 and p % 3 == 1)
    # To prove 4 log(1729)<31, use e>27/10 and (27/10)^31>1729^4.
    assert 27**31 > 10**31 * 1729**4
    return {'number_of_tests': len(tests), 'smallest_cutoff': 31,
            'exceptional_product': 1729, 'primes': primes}


def verify_permutation_action(m):
    support = []
    for permutation in permutations(range(m)):
        for sign in (-1, 1):
            moved = sum((sign, permutation[i]) != (1, i) for i in range(m))
            support.append(2*moved)
    order = 2 * factorial(m)
    assert len(support) == order and support.count(0) == 1
    assert min(x for x in support if x) == 4
    exponent = 2**(m*m//4 - 1) * m * order // 2
    expected = {4: 768, 8: 10569646080}[m]
    assert exponent == expected
    return {'dimension': m, 'order': order, 'minimum_moved_letters': 4,
            'discriminant_exponent': exponent}


if __name__ == '__main__':
    print(json.dumps({'cutoff': verify_cutoff(),
                      'signed_actions': [verify_permutation_action(m) for m in (4, 8)]},
                     indent=2))
