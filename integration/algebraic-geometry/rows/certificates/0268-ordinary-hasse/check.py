"""Verify the unique assignment witnesses for the seven ordinary Hasse cases."""
import json
from math import gcd
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment

def equivalent_supports(prime, differences):
    return {frozenset((unit * d) % prime for d in differences)
            for unit in range(1, prime) if gcd(unit, prime) == 1}

def minimum_cost(cost):
    rows, columns = linear_sum_assignment(cost)
    return int(cost[rows, columns].sum())

witnesses = json.loads(Path(__file__).with_name('witnesses.json').read_text())
seen_keys = set()
for prime, count in [(5, 2), (7, 3), (11, 7), (13, 13), (17, 35), (19, 59), (23, 187)]:
    covered = set()
    for key, (weights, assignment, bound) in witnesses.items():
        degree, mask = map(int, key.split('/'))
        if degree != prime:
            continue
        seen_keys.add(key)
        reps = [d for d in range(1, (prime + 1) // 2) if mask & (1 << (d - 1))]
        support = {0, *reps, *((-d) % prime for d in reps)}
        assert len(support) > 1 and mask < 1 << ((prime - 1) // 2)
        orbit = equivalent_supports(prime, support)
        assert covered.isdisjoint(orbit)
        covered.update(orbit)
        assert len(weights) == prime and set(assignment) == set(range(prime))
        assert all((j - i) % prime in support for i, j in enumerate(assignment))
        assert bound == sum(weights[(2*i-j) % prime] for i, j in enumerate(assignment))
        assert min(weights) >= 0 and bound < sum(weights)
        forbidden = prime * max(weights) + 1
        matrix = np.array([[weights[(2*i-j) % prime] if (j-i) % prime in support else forbidden
                            for j in range(prime)] for i in range(prime)], dtype=np.int64)
        assert minimum_cost(matrix) == bound
        for i, j in enumerate(assignment):
            old = matrix[i, j]
            matrix[i, j] = forbidden
            assert minimum_cost(matrix) > bound
            matrix[i, j] = old
    assert len(covered) == (1 << ((prime-1)//2)) - 1
    assert sum(key.startswith(str(prime) + '/') for key in witnesses) == count
    print(f'{prime}: {count} orbits, {len(covered)} supports')
assert seen_keys == witnesses.keys()
