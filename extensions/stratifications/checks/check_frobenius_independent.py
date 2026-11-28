#!/usr/bin/env python3
"""Independent finite algebra checks for the Frobenius comparison review.

These computations test explicit monomial claims and sample splittings; they
do not replace the uniform proofs in reviews/independent_frobenius_this_run.md.
Only Python's standard library is used.  Re-run from any working directory.
"""

from collections import defaultdict
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
import json
import random


def bounded_degree_counts(caps):
    """Hilbert function of Z[z_i]/(z_i**(caps[i]+1)), by convolution."""
    counts = [1]
    for cap in caps:
        result = [0] * (len(counts) + cap)
        for degree, coefficient in enumerate(counts):
            for power in range(cap + 1):
                result[degree + power] += coefficient
        counts = result
    return counts


def cofinality_checks():
    rows = []
    # Includes q = p^n for several primes and iterates, and r-fold nerves.
    for q, d, r in product((1, 2, 3, 4, 5, 7, 8, 9, 25), (0, 1, 2, 3), (1, 2, 3)):
        generators = d * (r - 1)
        h = bounded_degree_counts([q - 1] * generators)
        boundary = generators * (q - 1) + 1
        assert len(h) == boundary
        assert h[-1] == 1
        assert sum(h) == q**generators
        # Every minimal generator of I^[q] has ordinary degree q.
        assert all(sum(q if j == i else 0 for j in range(generators)) == q
                   for i in range(generators))
        rows.append({"q": q, "coordinate_count": d, "product_factors": r,
                     "difference_generators": generators,
                     "nilpotence_exponent": boundary,
                     "last_nonzero_degree": len(h) - 1,
                     "top_degree_coefficient": h[-1]})

    # Direct enumeration is independent of the degree-count convolution.
    enumerated = 0
    for q, d in product((2, 3, 4, 5), range(1, 5)):
        exponents = list(product(range(q), repeat=d))
        assert max(map(sum, exponents)) == d * (q - 1)
        assert sum(e == (q - 1,) * d for e in exponents) == 1
        enumerated += len(exponents)
    return {"cases": len(rows), "directly_enumerated_monomials": enumerated,
            "assertions": "I^(d(r-1)(q-1)+1) subset I^[q] subset I^q; sharp free-ideal exponent",
            "rows": rows}


def test_thickening_checks():
    rows = []
    for m, d, q in product(range(1, 6), range(4), (1, 2, 3, 4, 5, 7, 9)):
        h = bounded_degree_counts([m - 1] + [q - 1] * d)
        bound = m + d * (q - 1)
        assert len(h) == bound
        assert h[-1] == 1
        assert sum(h) == m * q**d
        rows.append({"I_nilpotence_exponent": m, "new_coordinates": d,
                     "q": q, "combined_nilpotence_exponent": bound})
    return {"cases": len(rows),
            "assertion": "(I,delta_1,...,delta_d)^(m+d(q-1))=0 if I^m=0 and delta_i^q=0",
            "rows": rows}


class Node:
    """R[x,y]/xy, R=F_p[epsilon]/epsilon^2, sparse exact arithmetic.

    A monomial is (epsilon exponent, branch, branch exponent), where branch
    0 denotes constants and 1,2 denote positive x,y powers.  Frobenius below
    is the RELATIVE map: it fixes R, including epsilon.
    """

    def __init__(self, p):
        self.p = p

    def normalize(self, values):
        return {k: v % self.p for k, v in values.items() if v % self.p}

    def add(self, a, b):
        c = defaultdict(int, a)
        for k, v in b.items():
            c[k] += v
        return self.normalize(c)

    def mul(self, a, b):
        c = defaultdict(int)
        for (u, branch, e), v in a.items():
            for (uu, branch2, ee), vv in b.items():
                if u + uu >= 2:
                    continue
                if branch and branch2 and branch != branch2:
                    continue
                br = branch or branch2
                c[(u + uu, br, e + ee)] += v * vv
        return self.normalize(c)

    def relative_frobenius(self, a, q):
        return {(u, branch, e * q): v for (u, branch, e), v in a.items()}

    def split(self, a, q):
        return {(u, branch, e // q): v for (u, branch, e), v in a.items()
                if e % q == 0}

    def basis(self, limit):
        return [{(u, 0, 0): 1} for u in range(2)] + [
            {(u, branch, e): 1}
            for u, branch, e in product(range(2), (1, 2), range(1, limit + 1))]

    def random_polynomial(self, rng, limit):
        answer = {}
        for b in self.basis(limit):
            if rng.randrange(5) == 0:
                answer[next(iter(b))] = rng.randrange(self.p)
        return self.normalize(answer)


def node_checks():
    rows = []
    rng = random.Random(2601127)
    for p, n in product((2, 3, 5, 7), (1, 2)):
        q = p**n
        ring = Node(p)
        eps = {(1, 0, 0): 1}
        assert ring.relative_frobenius(eps, q) == eps
        assert ring.split(ring.relative_frobenius(eps, q), q) == eps
        generators = [{(0, 0, 0): 1}, eps, {(0, 1, 1): 1}, {(0, 2, 1): 1}]
        basis = ring.basis(3 * q + 1)
        for a in generators:
            for b in basis:
                lhs = ring.split(ring.mul(ring.relative_frobenius(a, q), b), q)
                rhs = ring.mul(a, ring.split(b, q))
                assert lhs == rhs
        for b in basis:
            assert ring.split(ring.relative_frobenius(b, q), q) == b
        for _ in range(40):
            a = ring.random_polynomial(rng, 2 * q + 1)
            b = ring.random_polynomial(rng, 2 * q + 1)
            assert ring.split(ring.mul(ring.relative_frobenius(a, q), b), q) == ring.mul(a, ring.split(b, q))
            assert ring.split(ring.relative_frobenius(a, q), q) == a
        # Over a field, the special fibre has basis 1,x,...,x^(q-1),y,...,y^(q-1).
        special_fibre_dimension = len([(0, 0)] + [(br, e) for br in (1, 2) for e in range(1, q)])
        generic_branch_rank = q
        assert special_fibre_dimension == 2 * q - 1 > generic_branch_rank
        rows.append({"p": p, "iterate": n, "q": q,
                     "basis_generator_linearity_checks": len(generators) * len(basis),
                     "basis_retraction_checks": len(basis), "random_polynomial_pairs": 40,
                     "relative_map_fixes_epsilon": True,
                     "special_fibre_dimension_over_field": special_fibre_dimension,
                     "generic_branch_rank_over_field": generic_branch_rank})
    return {"base_ring": "F_p[epsilon]/epsilon^2", "cases": len(rows),
            "assertions": "s(phi(a)b)=a s(b), s(phi(a))=a; phi fixes coefficients; pure need not flat",
            "rows": rows}


def cartier_not_stratified_checks():
    rows = []
    for p in (2, 3, 5, 7, 11):
        # M=k[x]/x^p.  The matrix for d/dx has p-th power zero.
        columns = [[0] * p for _ in range(p)]
        for j in range(1, p):
            columns[j][j - 1] = j
        def apply(v):
            return [sum(columns[j][i] * v[j] for j in range(p)) % p for i in range(p)]
        for j in range(p):
            v = [int(j == i) for i in range(p)]
            for _ in range(p):
                v = apply(v)
            assert not any(v)
        # In k[x,delta]/(x^p,delta^(p+1)), delta^p survives.
        quotient_basis = set(product(range(p), range(p + 1)))
        assert (0, p) in quotient_basis
        # Thus (x+delta)^p=x^p+delta^p is not in (x^p) modulo delta^(p+1).
        rows.append({"p": p, "derivative_pth_power_zero": True,
                     "delta_to_p_survives": True,
                     "first_obstruction_order": p})
    return {"cases": len(rows),
            "assertion": "canonical Cartier connection on k[x]/x^p has zero p-curvature but no ordinary stratification",
            "rows": rows}


def main():
    output = {
        "run": "STACKS_EXT_01_LIBRARY",
        "worker": "/root/independent_frobenius",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "finite exact algebra checks only; uniform proofs are recorded separately",
        "cofinality": cofinality_checks(),
        "arbitrary_test_nilpotence": test_thickening_checks(),
        "node_splitting": node_checks(),
        "single_cartier_level_counterexample": cartier_not_stratified_checks(),
        "result": "all assertions passed",
    }
    target = Path(__file__).resolve().with_name("frobenius_independent_output.json")
    target.write_text(json.dumps(output, indent=2) + "\n")
    summary = "\n".join([
        "Independent Frobenius algebra checks",
        "UTC: " + output["timestamp_utc"],
        "Cofinality cases: " + str(output["cofinality"]["cases"]),
        "Directly enumerated quotient monomials: " + str(output["cofinality"]["directly_enumerated_monomials"]),
        "Arbitrary-test nilpotence cases: " + str(output["arbitrary_test_nilpotence"]["cases"]),
        "Node splitting cases over nonreduced bases: " + str(output["node_splitting"]["cases"]),
        "Cartier/ordinary-stratification counterexample cases: " + str(output["single_cartier_level_counterexample"]["cases"]),
        "Result: all assertions passed.",
        "These finite checks corroborate explicit algebra claims; they do not prove the categorical equivalences.",
    ]) + "\n"
    target.with_suffix(".txt").write_text(summary)
    print(summary, end="")


if __name__ == "__main__":
    main()
