#!/usr/bin/env python3
"""Original exact coefficient experiments. Python 3 standard library only.

This is a small-input implementation of the coefficient method, not an
implementation of the Lauder--Wan zeta algorithm. Smoothness is an input
promise; the examples' smoothness arguments are in README.md.
"""
from __future__ import annotations

import argparse
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path


def add(a, b, modulus):
    out = dict(a)
    for alpha, value in b.items():
        out[alpha] = (out.get(alpha, 0) + value) % modulus
        if not out[alpha]:
            del out[alpha]
    return out


def multiply(a, b, cap, modulus, total_cap=None):
    out = {}
    for alpha, ca in a.items():
        for beta, cb in b.items():
            gamma = tuple(x+y for x, y in zip(alpha, beta))
            if any(x > cap for x in gamma):
                continue
            if total_cap is not None and sum(gamma) > total_cap:
                continue
            out[gamma] = (out.get(gamma, 0) + ca*cb) % modulus
    return {alpha: c for alpha, c in out.items() if c}


def power(poly, exponent, d, cap, modulus):
    result = {(0,)*d: 1}
    while exponent:
        if exponent & 1:
            result = multiply(result, poly, cap, modulus)
        exponent >>= 1
        if exponent:
            poly = multiply(poly, poly, cap, modulus)
    return result


def circuit_polynomial(gates, d, modulus):
    """Topological JSON DAG: ['x',i], ['c',z], ['+',a,b], ['*',a,b].

    Variable and gate indices are zero based. Terms above total degree d are
    discarded at every gate; the degree-d component is selected at the end.
    Thus circuit sharing is retained and semantic homogeneity is sufficient.
    """
    values = []
    for index, gate in enumerate(gates):
        op = gate[0]
        if op == 'x':
            alpha = [0]*d
            alpha[gate[1]] = 1
            value = {tuple(alpha): 1}
        elif op == 'c':
            value = {(0,)*d: gate[1] % modulus} if gate[1] % modulus else {}
        elif op in ('+', '*'):
            left, right = gate[1:]
            assert 0 <= left < index and 0 <= right < index
            value = (add(values[left], values[right], modulus) if op == '+'
                     else multiply(values[left], values[right], d, modulus, d))
        else:
            raise ValueError(f'Unsupported gate: {gate!r}')
        values.append(value)
    return {alpha: c for alpha, c in values[-1].items() if sum(alpha) == d}


def coefficient_residue(poly, d, p, index):
    exponent, modulus = p**index-1, p**index
    reduced = {a: c % modulus for a, c in poly.items() if c % modulus}
    return power(reduced, exponent, d, exponent, modulus).get((exponent,)*d, 0)


def stopping_bound(d):
    return 2 if d == 3 else 36 if d == 4 else math.comb(2*d-1, d-1)


def factorial_valuation(m, p):
    answer = 0
    while m:
        m //= p
        answer += m
    return answer


def fermat_residue(d, p, index):
    """Exact shortcut for sum x_i^d; avoids constructing huge factorials."""
    exponent, modulus = p**index-1, p**index
    if exponent % d:
        return 0, None
    count = exponent // d
    valuation = factorial_valuation(exponent, p)-d*factorial_valuation(count, p)
    if valuation >= index:
        return 0, valuation
    if exponent > 1000:
        raise ValueError('Small-case fallback limit; valuation did not settle residue')
    coefficient = math.factorial(exponent) // math.factorial(count)**d
    return coefficient % modulus, valuation


def valuation(c, p):
    assert c
    v = 0
    while c % p == 0:
        v += 1
        c //= p
    return v


def newton_segments(coefficients, p):
    """Exact rational slopes as numerator/denominator and horizontal length."""
    hull = []
    for x, c in enumerate(coefficients):
        if not c:
            continue
        point = (x, valuation(c, p))
        while len(hull) >= 2:
            a, b = hull[-2:]
            if (b[1]-a[1])*(point[0]-b[0]) < (point[1]-b[1])*(b[0]-a[0]):
                break
            hull.pop()
        hull.append(point)
    result = []
    for a, b in zip(hull, hull[1:]):
        dy, dx = b[1]-a[1], b[0]-a[0]
        divisor = math.gcd(dy, dx)
        result.append({'numerator': dy//divisor, 'denominator': dx//divisor,
                       'length': dx})
    return result


def gadget_values(p):
    """Direct exact multiplicity sum, without using the proved congruence."""
    n, r = p-1, p+1
    binomial = [math.comb(r, i) for i in range(r+1)]
    factorial = [math.factorial(i) for i in range(r+1)]
    edge = {(a, b): factorial[r]//(factorial[a]*factorial[b]*factorial[r-a-b])
            for a in range(r+1) for b in range(r-a+1)}
    totals = [0]*(p-1)
    feasible = 0

    def visit(prefix, weight):
        nonlocal feasible
        if len(prefix) == n:
            feasible += 1
            factor = 1
            for j in range(p-1):
                totals[j] += weight*factor
                factor *= binomial[prefix[0]]
            return
        maximum = min((r-a for a in prefix), default=r)
        for a in range(maximum+1):
            new_weight = weight*binomial[a]
            for b in prefix:
                new_weight *= edge[a, b]
            visit(prefix+(a,), new_weight)

    visit((), 1)
    rows = []
    for j, value in enumerate(totals):
        predicted = p*(n*(5*n*n-4*n+3)//2+2*n*j) % (p*p)
        assert value % (p*p) == predicted
        rows.append({'p': p, 'j': j, 'S': p, 'T_exact': str(value),
                     'T_mod_p2': value % (p*p), 'predicted': predicted})
    return {'p': p, 'feasible_multiplicity_vectors': feasible, 'rows': rows}


def checks():
    started = time.perf_counter()
    examples = []
    for p, expected in [(2, [0, 2]), (5, [0, 20]), (7, [6])]:
        poly = {tuple(3 if k == i else 0 for k in range(3)): 1 for i in range(3)}
        gates = [['x', 0], ['x', 1], ['x', 2], ['*', 0, 0], ['*', 3, 0],
                 ['*', 1, 1], ['*', 5, 1], ['*', 2, 2], ['*', 7, 2],
                 ['+', 4, 6], ['+', 9, 8]]
        assert circuit_polynomial(gates, 3, p**2) == poly
        residues = [coefficient_residue(poly, 3, p, j) for j in range(1, len(expected)+1)]
        assert residues == expected
        assert residues == [fermat_residue(3, p, j)[0] for j in range(1, len(expected)+1)]
        examples.append({'name': 'Fermat cubic', 'p': p, 'residues': residues,
                         'height': len(residues)})
    char2 = {(3, 0, 0): 1, (0, 2, 1): 1, (1, 1, 1): 1, (0, 0, 3): 1}
    assert coefficient_residue(char2, 3, 2, 1) == 1
    examples.append({'name': 'Characteristic-two ordinary cubic', 'p': 2,
                     'residues': [1], 'height': 1})
    char3 = {(0, 2, 1): 1, (3, 0, 0): -1, (1, 0, 2): 1}
    char3_residues = [coefficient_residue(char3, 3, 3, j) for j in (1, 2)]
    assert char3_residues == [0, 6]
    examples.append({'name': 'Characteristic-three supersingular cubic', 'p': 3,
                     'residues': char3_residues, 'height': 2})
    quartic = [{'index': j, 'residue': fermat_residue(4, 3, j)[0],
                'valuation_if_nonzero_integer': fermat_residue(4, 3, j)[1]}
               for j in range(1, stopping_bound(4)+1)]
    assert all(row['residue'] == 0 for row in quartic)
    # For odd j the integer coefficient is zero; for even j its valuation is exactly j.
    assert all(row['valuation_if_nonzero_integer'] == (j if j % 2 == 0 else None)
               for j, row in enumerate(quartic, 1))
    assert newton_segments([1, 0, 2], 2) == [{'numerator': 1, 'denominator': 2, 'length': 2}]
    assert newton_segments([1, 1, 2], 2) == [
        {'numerator': 0, 'denominator': 1, 'length': 1},
        {'numerator': 1, 'denominator': 1, 'length': 1}]
    return {'utc': datetime.now(timezone.utc).isoformat(), 'examples': examples,
            'Fermat_quartic_p3_infinity_certificate': quartic,
            'generic_gadgets': [gadget_values(p) for p in (3, 5, 7)],
            'elapsed_seconds': time.perf_counter()-started}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = checks()
    encoded = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
