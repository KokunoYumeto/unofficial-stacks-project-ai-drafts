#!/usr/bin/env python3
"""Independent finite checks for STACKS_EXT_01; not a formal proof."""
import json
from itertools import product
from math import comb


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for a in range(total + 1):
            for rest in compositions(total - a, length - 1):
                yield (a,) + rest


def modpoly(coeffs, p):
    c = [x % p for x in coeffs]
    while c and c[-1] == 0:
        c.pop()
    return c


def rem(f, g, p):
    f, g = modpoly(f, p), modpoly(g, p)
    while len(f) >= len(g) and f:
        c = f[-1] * pow(g[-1], -1, p) % p
        d = len(f) - len(g)
        for j, a in enumerate(g):
            f[j + d] = (f[j + d] - c * a) % p
        f = modpoly(f, p)
    return f


def gcd(f, g, p):
    while g:
        f, g = g, rem(f, g, p)
    return modpoly([x * pow(f[-1], -1, p) for x in f], p)


bounds = []
for generators in range(1, 6):
    for q in [2, 3, 4, 5]:
        exponent = generators * (q - 1) + 1
        monomials = list(compositions(exponent, generators))
        assert len(monomials) == comb(exponent + generators - 1, generators - 1)
        assert all(max(m) >= q for m in monomials)
        # The previous degree has a surviving monomial, so the bound is sharp
        # in a polynomial ring modulo all qth powers of its variables.
        survivor = (q - 1,) * generators
        assert sum(survivor) == exponent - 1 and max(survivor) < q
        bounds.append({"generators": generators, "q": q,
                       "nilpotence_bound": exponent,
                       "monomials_checked": len(monomials),
                       "sharp_survivor": survivor})

cusp = []
for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
    a, b = (1, 0) if p == 2 else ((p - 3) // 2, 1)
    assert 2 * a + 3 * b == p
    assert 3 * p == 2 * p + 2 * a + 3 * b
    cusp.append({"prime": p, "t_power_in_cusp": {"t2_exponent": a,
                "t3_exponent": b}, "frobenius_exponent_identity":
                f"{3*p} = {2*p} + 2*{a} + 3*{b}"})

# Encode 1 by 0, x^i by i>0, y^i by -i, and the zero monomial by None.
def node_multiply(a, b):
    if a is None or b is None:
        return None
    if a * b < 0:
        return None
    return a + b


def node_retract(a, p):
    return a // p if a is not None and a % p == 0 else None


node_checks = []
for prime in [2, 3, 5]:
    count = 0
    for base in [0, 1, -1]:
        for module_monomial in range(-12, 13):
            lhs = node_retract(node_multiply(prime * base, module_monomial), prime)
            rhs = node_multiply(base, node_retract(module_monomial, prime))
            assert lhs == rhs
            count += 1
    node_checks.append({"prime": prime, "source_generator_linearity_cases": count})


# Stacks morphisms.tex, lemma-make-universal-homeo, proof of (1).
p, lam = 5, 2
x, y = pow(lam, 2, p), pow(lam, 3, p)
assert pow(x, 3, p) == pow(y, 2, p)
printed_gcd = gcd([-x, 0, 1], [-x, 0, 0, 1], p)
corrected_gcd = gcd([-x, 0, 1], [-y, 0, 0, 1], p)
assert printed_gcd == [1]
assert corrected_gcd == [(-lam) % p, 1]

print(json.dumps({
    "scope": "Finite computations; universal arguments are in the proof review.",
    "nilpotence_bounds": bounds,
    "cusp_nonpurity": cusp,
    "relative_node_splitting": node_checks,
    "stacks_erratum_witness": {
        "field": "F_5", "lambda": lam, "x": x, "y": y,
        "x_cubed_equals_y_squared": True,
        "printed_polynomial_gcd_low_to_high": printed_gcd,
        "corrected_polynomial_gcd_low_to_high": corrected_gcd,
        "conclusion": "Printed second constant lambda^2 yields the zero ring; lambda^3 yields the expected unique point."
    }
}, indent=2))
