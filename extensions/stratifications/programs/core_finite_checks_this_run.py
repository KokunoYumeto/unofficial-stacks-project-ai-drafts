#!/usr/bin/env python3
"""Finite exact checks for the graph Cech contraction and nilpotence.

Written independently for STACKS_EXT_01_LIBRARY on 2026-11-27.
No prior computation program was consulted. All arithmetic is exact.
This script is a finite regression check, not a theorem proof.
"""

from __future__ import annotations

import datetime
import hashlib
import itertools
import json
from pathlib import Path


# In cochain degree q, a monomial tuple is (a, b_0, ..., b_q),
# representing c^a x_0^b_0 ... x_q^b_q in Z[c, x_0, ..., x_q].
# Degree -1 is the augmentation Z[c]. Sparse polynomials use integers.
Polynomial = dict[tuple[int, ...], int]


def add(*polynomials: Polynomial) -> Polynomial:
    answer: Polynomial = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            answer[monomial] = answer.get(monomial, 0) + coefficient
    return {monomial: value for monomial, value in answer.items() if value}


def scale(polynomial: Polynomial, scalar: int) -> Polynomial:
    return {key: scalar * value for key, value in polynomial.items()
            if scalar * value}


def coface(polynomial: Polynomial, index: int) -> Polynomial:
    # Inserting the unit at tensor position index inserts exponent zero.
    return {key[:index + 1] + (0,) + key[index + 1:]: value
            for key, value in polynomial.items()}


def differential(polynomial: Polynomial, degree: int) -> Polynomial:
    return add(*(scale(coface(polynomial, index), (-1) ** index)
                 for index in range(degree + 2)))


def homotopy(polynomial: Polynomial) -> Polynomial:
    # Evaluate x_0 at c, then renumber the remaining tensor positions.
    answer: Polynomial = {}
    for key, value in polynomial.items():
        target = (key[0] + key[1],) + key[2:]
        answer[target] = answer.get(target, 0) + value
    return {key: value for key, value in answer.items() if value}


def monomials(variable_count: int, degree_bound: int):
    for powers in itertools.product(range(degree_bound + 1),
                                    repeat=variable_count):
        if sum(powers) <= degree_bound:
            yield powers


def graph_generator(degree: int, position: int) -> Polynomial:
    # x_position - c generates the graph ideal of x_i -> c.
    exponent_x = [0] * (degree + 2)
    exponent_x[position + 1] = 1
    exponent_c = [0] * (degree + 2)
    exponent_c[0] = 1
    return {tuple(exponent_x): 1, tuple(exponent_c): -1}


def check_cech() -> dict:
    counts = {
        "monomials": 0,
        "d_squared_zero": 0,
        "contraction_identity": 0,
        "extra_codegeneracy_identities": 0,
        "graph_generator_continuity": 0,
    }
    degrees = []
    for degree in range(-1, 5):
        count = 0
        for powers in monomials(degree + 2, 3):
            polynomial = {powers: 1}
            assert differential(differential(polynomial, degree),
                                degree + 1) == {}
            counts["d_squared_zero"] += 1
            hd = homotopy(differential(polynomial, degree))
            dh = (differential(homotopy(polynomial), degree - 1)
                  if degree >= 0 else {})
            assert add(hd, dh) == polynomial
            counts["contraction_identity"] += 1
            assert homotopy(coface(polynomial, 0)) == polynomial
            counts["extra_codegeneracy_identities"] += 1
            if degree >= 0:
                for index in range(1, degree + 2):
                    assert homotopy(coface(polynomial, index)) == (
                        coface(homotopy(polynomial), index - 1))
                    counts["extra_codegeneracy_identities"] += 1
            count += 1
        counts["monomials"] += count
        degrees.append({"cochain_degree": degree, "monomials": count})

    # These algebra maps preserve the graph ideal. The identities below
    # check each generator directly in degrees 0,...,4, not just modulo
    # a quotient. Preservation of powers is a mathematical consequence.
    for degree in range(5):
        for position in range(degree + 1):
            generator = graph_generator(degree, position)
            expected = ({} if position == 0 else
                        graph_generator(degree - 1, position - 1))
            assert homotopy(generator) == expected
            counts["graph_generator_continuity"] += 1
            for index in range(degree + 2):
                target_position = position + (index <= position)
                assert coface(generator, index) == graph_generator(
                    degree + 1, target_position)
                counts["graph_generator_continuity"] += 1
    return {
        "status": "pass",
        "ring": "Z[c,x_0,...,x_q]; graph map x_i -> c",
        "cochain_degrees": [-1, 4],
        "monomial_total_degree_bound": 3,
        "identities": ["d^2=0", "h d + d h = id",
                       "h d_0=id", "h d_i=d_(i-1) h for i>0"],
        "per_degree": degrees,
        "counts": counts,
        "scope": (
            "Exact finite polynomial checks only. They do not by "
            "themselves prove contraction for all algebras, continuity "
            "on completions, flatness, or nilpotent-filtration exactness."
        ),
    }


def check_square_zero_exponent() -> dict:
    rows = []
    product_count = 0
    # R' = F_2[t,u]/(t^n,u^2), J=(t,u). A word represents the
    # product of its n or n+1 chosen generators; all surviving
    # monomials are basis elements and therefore are nonzero.
    for n in range(1, 9):
        nonzero_by_length = {}
        for length in (n, n + 1):
            nonzero = set()
            for word in itertools.product(("t", "u"), repeat=length):
                t_degree = word.count("t")
                u_degree = word.count("u")
                if t_degree < n and u_degree < 2:
                    nonzero.add((t_degree, u_degree))
                product_count += 1
            nonzero_by_length[length] = nonzero
        assert nonzero_by_length[n] == {(n - 1, 1)}
        assert nonzero_by_length[n + 1] == set()
        rows.append({
            "n": n,
            "ring": f"F_2[t,u]/(t^{n},u^2)",
            "J_power_n_witness": [n - 1, 1],
            "J_power_n_plus_one_zero": True,
        })
    return {
        "status": "pass",
        "n_range": [1, 8],
        "generator_products_checked": product_count,
        "rows": rows,
        "scope": (
            "Finite checks in this square-zero-extension family. "
            "They witness failure of exponent n and support exponent "
            "n+1, but do not replace the general finite-filtration proof."
        ),
    }


def main() -> None:
    script = Path(__file__).resolve()
    result = {
        "recorded_at": datetime.datetime.now(
            datetime.timezone.utc).isoformat(),
        "worker": "/root/independent_core",
        "model": "GPT-6 Astra Pro; effort not exposed",
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "prior_programs_consulted": False,
        "arithmetic": "Exact integer sparse polynomials and finite words",
        "cech": check_cech(),
        "square_zero_nilpotence": check_square_zero_exponent(),
    }
    destination = (script.parent.parent / "certificates" /
                   "core_finite_checks_this_run.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "status": "pass",
        "cech_counts": result["cech"]["counts"],
        "nilpotence_products": result["square_zero_nilpotence"][
            "generator_products_checked"],
        "certificate": str(destination),
    }, indent=2))


if __name__ == "__main__":
    main()
