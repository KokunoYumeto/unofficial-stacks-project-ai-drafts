#!/usr/bin/env python3
"""Fresh exact finite checks, written from this worker's reconstruction.

No originating program, worker output, or source seed proof is imported.
Universal conclusions are proved in RECONSTRUCTION_DRAFT.md.
"""
from datetime import datetime, timezone
from math import factorial
from pathlib import Path
import json


def seed(p, h):
    n = p ** h - 1
    nu = [1] * (2 * p - 1)
    for k in range(1, h - 1):
        nu += [p ** k] * (2 * p - 2)
    nu += [p ** (h - 1)] * (p - 2)
    w = nu[1:]
    prefixes = [0]
    for a in w:
        prefixes.append(prefixes[-1] + a)
    anchors = {t: j for j, t in enumerate(prefixes)}
    vectors = []
    residuals = []
    for t in range(n):
        if t in anchors:
            j = anchors[t]
            u = [1] * j + [0] * (len(w) - j)
            residual = t - sum(a * b for a, b in zip(w, u))
        else:
            u = [0] * len(w)
            residual = t
            for j in range(len(w) - 1, -1, -1):
                if w[j] <= residual:
                    u[j] = 1
                    residual -= w[j]
        vectors.append(u)
        residuals.append(residual)
    monomials = [(n,) + (0,) * (n - 1)]
    for j in range(len(w)):
        monomials.append((0,) + tuple(
            1 + vectors[r][j] - vectors[r - 1][j]
            for r in range(1, n)))
    return n, nu, w, prefixes, vectors, residuals, monomials


def vp(value, p):
    assert value != 0
    result = 0
    while value % p == 0:
        result += 1
        value //= p
    return result


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, length - 1):
            yield (first,) + rest


def diagonal_by_counts(terms, power):
    """Enumerate every multinomial count vector; no seed shortcut used."""
    dim = len(terms[0][1])
    total = 0
    matching_counts = []
    examined = 0
    facts = [factorial(i) for i in range(power + 1)]
    for counts in compositions(power, len(terms)):
        examined += 1
        exponent = tuple(sum(k * monomial[i]
                             for k, (_, monomial) in zip(counts, terms))
                         for i in range(dim))
        if exponent != (power,) * dim:
            continue
        matching_counts.append(counts)
        coefficient = facts[power]
        for count in counts:
            coefficient //= facts[count]
        for count, (scalar, _) in zip(counts, terms):
            coefficient *= scalar ** count
        total += coefficient
    return total, matching_counts, examined


def stabilize(seed_monomials, q):
    u = len(seed_monomials[0])
    m = q - 1
    d = q + 1
    terms = []
    for monomial in seed_monomials:
        terms.append((1, tuple(monomial) + (1,) * (m - u) + (1, 1)))
    terms.append((1, (m,) + (0,) * (m - 1) + (1, 1)))
    y_power = [0] * d
    y_power[m] = d
    terms.append((1, tuple(y_power)))
    for i in range(m):
        pure = [0] * d
        pure[i] = d
        terms.append((1, tuple(pure)))
    last = [0] * d
    last[0] = 1
    last[-1] = q
    terms.append((-1, tuple(last)))
    assert all(sum(exponent) == d for _, exponent in terms)
    assert len({exponent for _, exponent in terms}) == len(terms)
    return terms


def main():
    result = {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "status": "running", "failures": [],
        "structural_cases": [], "seed_coefficient_cases": [],
        "stabilizer_cases": [], "scope_counterexamples": []}
    cases = [(2, h) for h in range(2, 7)] + [
        (3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)]
    for p, h in cases:
        n, nu, w, prefixes, vectors, residuals, monomials = seed(p, h)
        assert len(nu) == (2 * h - 1) * (p - 1)
        assert sum(nu) == n and sum(w) == n - 1
        assert all(residual == 0 for residual in residuals)
        assert all(sum(a * b for a, b in zip(w, u)) == t
                   for t, u in enumerate(vectors))
        assert vectors[0] == [0] * len(w)
        assert vectors[-1] == [1] * len(w)
        assert all(sum(monomial) == n for monomial in monomials)
        assert all(e in (0, 1, 2) for monomial in monomials[1:]
                   for e in monomial)
        assert len(set(monomials)) == len(nu)
        assert all(any(monomial[i] > 0 for monomial in monomials)
                   for i in range(n))
        numerator = factorial(n)
        denominator = 1
        for a in nu:
            denominator *= factorial(a)
        assert numerator % denominator == 0
        diagonal = numerator // denominator
        assert vp(diagonal, p) == h - 1
        result["structural_cases"].append({
            "p": p, "h": h, "N": n, "s": len(nu),
            "B_h": str(diagonal), "valuation": vp(diagonal, p),
            "all_structural_assertions_passed": True})

    for p, h in [(2, 2), (2, 3), (3, 2)]:
        n, nu, _, _, _, _, monomials = seed(p, h)
        terms = [(1, monomial) for monomial in monomials]
        for power in range(2 * n + 1):
            value, matching, examined = diagonal_by_counts(terms, power)
            if power % n:
                expected, expected_counts = 0, []
            else:
                a = power // n
                denom = 1
                for v in nu:
                    denom *= factorial(a * v)
                expected = factorial(power) // denom
                expected_counts = [tuple(a * v for v in nu)]
            assert value == expected
            assert matching == expected_counts
            result["seed_coefficient_cases"].append({
                "p": p, "h": h, "power": power,
                "diagonal": str(value), "count_vectors_examined": examined,
                "matching_count_vectors": matching, "passed": True})

    stabilization_inputs = [
        {"label": "p2_h2", "p": 2, "h": 2, "Q": 6,
         "seed": seed(2, 2)[-1]},
        {"label": "p2_h1", "p": 2, "h": 1, "Q": 4,
         "seed": [(1,)]}]
    for case in stabilization_inputs:
        terms = stabilize(case["seed"], case["Q"])
        for t in range(1, case["Q"] + 1):
            value, _, examined = diagonal_by_counts(terms, t - 1)
            seed_value, _, _ = diagonal_by_counts(
                [(1, monomial) for monomial in case["seed"]], t - 1)
            assert value == seed_value
            result["stabilizer_cases"].append({
                "case": case["label"], "t": t, "Q": case["Q"],
                "diagonal": str(value), "seed_diagonal": str(seed_value),
                "count_vectors_examined": examined,
                "is_endpoint": t == case["Q"], "passed": True})

    # An intentionally inadmissible no-padding extension fails at the endpoint.
    # This is a failed shortcut, not a counterexample to the stated theorem.
    fermat = [(1, (3, 0, 0)), (1, (0, 3, 0)), (1, (0, 0, 3))]
    changed = [(2, (3, 0, 0)), (1, (0, 3, 0)), (1, (0, 0, 3))]
    old, _, _ = diagonal_by_counts(fermat, 3)
    new, _, _ = diagonal_by_counts(changed, 3)
    assert (old, new) == (6, 12)
    result["scope_counterexamples"].append({
        "description": "No-padding endpoint extension, outside hypotheses",
        "G_diagonal_b4": old, "A_diagonal_b4": new,
        "expected_failure_of_extension_confirmed": True})
    result["completed_utc"] = datetime.now(timezone.utc).isoformat()
    result["status"] = "passed"
    destination = Path(__file__).resolve().parents[1] / "certificates" / "all_height_seed_results.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "status": result["status"],
        "structural_cases": len(result["structural_cases"]),
        "seed_coefficient_cases": len(result["seed_coefficient_cases"]),
        "stabilizer_cases": len(result["stabilizer_cases"]),
        "scope_counterexamples": len(result["scope_counterexamples"]),
        "count_vectors_examined": sum(x["count_vectors_examined"] for
            key in ("seed_coefficient_cases", "stabilizer_cases")
            for x in result[key]),
        "output": str(destination)}))


if __name__ == "__main__":
    main()
