"""Check the affine recursion using only integer arithmetic."""
import json
from pathlib import Path


def valuation_factorial(n, prime):
    valuation = 0
    while n:
        n //= prime
        valuation += n
    return valuation


def floor_sum(n, prime, height):
    total = 0
    power_index = 0
    while n:
        n //= prime
        power_index += 1
        if power_index % height:
            total += n
    return total


def check(prime, height, last):
    q = prime**height
    step = valuation_factorial(q, prime) - 1
    values = []
    first_strict = None
    for n in range(last + 1):
        if n < q:
            value = valuation_factorial(n, prime)
        else:
            value = step + min(values[n - q + 1], 1 + values[n - q])
        values.append(value)
        affine = max(0, (step*n + q - 2)//(q - 1) - (height - 1))
        bound = max(affine, floor_sum(n, prime, height))
        if height == 2:
            assert value == affine == bound, (prime, height, n)
        if value > bound and first_strict is None:
            first_strict = [n, value, bound]
    return dict(prime=prime, height=height, orders_tested=last+1,
                endpoint=values[-1], first_strict_improvement=first_strict)


if __name__ == '__main__':
    results = [check(p, 2, 50000) for p in (2, 3, 5, 7, 11)]
    results += [check(2, 3, 50000)]
    assert results[-1]['first_strict_improvement'] == [9, 7, 6]
    Path(__file__).with_name('results.json').write_text(json.dumps(results, indent=2)+'\n')
