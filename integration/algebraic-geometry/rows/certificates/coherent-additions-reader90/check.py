"""Small independent exact checks for six coherent-additions proof computations."""
from collections import Counter
from itertools import product
import json


def diagonal(polynomial, prime):
    dimension = len(next(iter(polynomial)))
    target = (prime - 1,) * dimension
    powers = {(0,) * dimension: 1}
    for _ in range(prime - 1):
        nxt = Counter()
        for a, c in powers.items():
            for b, e in polynomial.items():
                index = tuple(x + y for x, y in zip(a, b))
                if max(index) < prime:
                    nxt[index] += c * e
        powers = {a: c % prime for a, c in nxt.items() if c % prime}
    return powers.get(target, 0)


def padded(prime, q, coefficients):
    # G(x,t) is any quadratic tested; pad by x3 ... x_{q-1} and add y,z.
    m = q - 1
    result = {}
    for i, coefficient in enumerate(coefficients):
        result[(i, 2 - i) + (1,) * (m - 2) + (1, 1)] = coefficient
    result[(m,) + (0,) * (m - 1) + (1, 1)] = 1
    for j in range(m + 1):
        index = [0] * (m + 2)
        index[j] = q + 1
        result[tuple(index)] = 1
    result[(1,) + (0,) * m + (q,)] = -1
    return result


results = {}
for p, q in [(2, 4), (3, 6), (5, 5)]:
    checks = 0
    for c in product(range(p), repeat=3):
        g = {(i, 2 - i): coefficient for i, coefficient in enumerate(c)}
        assert diagonal(g, p) == diagonal(padded(p, q, c), p)
        checks += 1
    results[f'stabilization p={p} Q={q}'] = checks

def hilbert(t):
    return 27*t**3 + 27*t**2 - 108*t - 12

assert all((3*t+1)**3 - 13*(9*t+1) == hilbert(t) for t in range(446))
assert hilbert(445) == 2384568978
assert 9 + 25 == 34 and 13*34+3 == 445 and 117+6643 == 6760
results['input sections'] = hilbert(445)
assert max(69+8*k-k+1 for k in range(1,7)) == 112
results['original regularity bound'] = 112
margins = []
for k in range(1,7):
    for i in range(1,8-k):
        left = 12*(103-i-7*(8+k))
        assert left > 0
        margins.append(left**2 - 8*(k+7)**2)
assert len(margins) == 21 and min(margins) == 952
assert min((12*(102-7*(8+k)))**2 - 8*(k+7)**2 for k in range(1,7)) == 952
results['improved regularity, tests, minimum squared margin'] = [103, len(margins), min(margins)]
dimensions = [sum(base+6*i for i in range(length))
              for base, length in [(12,7),(16,6),(20,5)]]
assert dimensions == [210,186,160] and sum(dimensions) == 556
assert 591 + 9*556 + 154846 == 160441
results['Raynaud section sums and differential bound'] = dimensions+[160441]

for p in (2,3,5):
    for d in (2,3):
        tested = []
        for r in range(d+1):
            # Dual coordinate p-planes have p-1 common basis vectors in
            # each differing factor. Use explicit tensor-coordinate sets.
            first = set(product(range(p),repeat=d))
            second = set(product(*[range(1,p+1) if i<r else range(p) for i in range(d)]))
            count = len(first|second)
            assert count == 2*p**d - p**(d-r)*(p-1)**r
            tested.append(count)
        results[f'two-fibre rank p={p} d={d}'] = tested
print(json.dumps(results,indent=2,sort_keys=True))
