"""Independent finite certificate for Claim C; no project imports.

For k ordered replicas, a_i counts ones among the clause assignments for
variable i. The variable factor Q_i^k contributes binom(k,a_i), and each
clause contributes the number of its ordered k-tuples with those marginals.
The required tautological unary relation is included for unused variables.
"""

from collections import Counter
from itertools import product
from math import comb
import json


VARIABLES = (0, 1, 2)
PHI0 = (((1, True),), ((2, True),))
PHI1 = (
    ((0, False), (1, False), (2, True)),
    ((0, True), (1, False), (2, True)),
    ((0, False), (2, True)),
    ((1, True),),
)


def is_satisfied(clause, values):
    return any(bool(values[i]) == positive for i, positive in clause)


def relations(clauses):
    result = []
    used = set()
    for clause in clauses:
        scope = tuple(sorted({i for i, _ in clause}))
        used.update(scope)
        allowed = []
        for bits in product((0, 1), repeat=len(scope)):
            if is_satisfied(clause, dict(zip(scope, bits))):
                allowed.append(bits)
        result.append((scope, tuple(allowed)))
    for i in VARIABLES:
        if i not in used:
            result.append(((i,), ((0,), (1,))))
    return result


def coefficient(clauses, k):
    tables = []
    for scope, allowed in relations(clauses):
        counts = Counter()
        for replicas in product(allowed, repeat=k):
            marginals = tuple(sum(row[j] for row in replicas)
                              for j in range(len(scope)))
            counts[marginals] += 1
        tables.append((scope, counts))
    total = 0
    nonzero_contributions = []
    for marginals in product(range(k + 1), repeat=len(VARIABLES)):
        weight = 1
        for a in marginals:
            weight *= comb(k, a)
        for scope, table in tables:
            weight *= table[tuple(marginals[i] for i in scope)]
        total += weight
        if weight:
            nonzero_contributions.append(
                {"ones_counts": marginals, "contribution": weight}
            )
    return total, nonzero_contributions


def satisfying_assignments(clauses):
    return [
        bits for bits in product((0, 1), repeat=len(VARIABLES))
        if all(is_satisfied(clause, dict(zip(VARIABLES, bits)))
               for clause in clauses)
    ]


if __name__ == "__main__":
    assignments0 = satisfying_assignments(PHI0)
    assignments1 = satisfying_assignments(PHI1)
    assert assignments0 == assignments1
    results = {}
    for name, clauses in (("phi0", PHI0), ("phi1", PHI1)):
        a1, _ = coefficient(clauses, 1)
        a2, table = coefficient(clauses, 3)
        results[name] = {
            "S": len(satisfying_assignments(clauses)),
            "A1": a1,
            "A2": a2,
            "nontrivial_C2_orbit_count": (a2 - a1 * a1) // 2,
            "nonzero_marginal_contributions": table,
        }
    assert results["phi0"]["A2"] == 20
    assert results["phi1"]["A2"] == 1622
    print(json.dumps({"satisfying_assignments": assignments0,
                      "results": results}, indent=2))
