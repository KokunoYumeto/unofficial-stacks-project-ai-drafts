#!/usr/bin/env python3
"""Exact finite corroboration of the independent cusp/counterexample proofs.

No computer algebra package or floating point arithmetic is used. Polynomials
are sparse dictionaries over F_p[t,z]. Division is monic division in z.
The module F_p[t,t^-1]/F_p[t] is represented exactly by negative exponents;
it is not approximated by a quotient in which t becomes nilpotent.

This program verifies the expressly listed primes, levels and thickenings.
It is not a formal proof for every prime or every infinitesimal test. Those
quantifiers are established in the independent prose reconstruction.
CC0-1.0. GPT-6 Astra Pro, same-model independent worker, 2026-11-28 Europe/Berlin.
"""

from math import comb
import json


def clean(a, p):
    return {k: v % p for k, v in a.items() if v % p}


def plus(a, b, p):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return clean(out, p)


def times(a, b, p):
    out = {}
    for (at, az), av in a.items():
        for (bt, bz), bv in b.items():
            k = (at + bt, az + bz)
            out[k] = out.get(k, 0) + av * bv
    return clean(out, p)


def equation(p, m):
    """Return (z^p-tz)^m without using a quotient-ring formula."""
    return clean({(m-j, p*j+m-j): comb(m, j)*(-1)**(m-j)
                  for j in range(m+1)}, p)


def remainder(a, p, m):
    divisor = equation(p, m)
    degree = p*m
    assert divisor[(0, degree)] == 1
    out = clean(a, p)
    while out:
        at, az = max(out, key=lambda k: (k[1], k[0]))
        if az < degree:
            break
        coefficient = out[(at, az)]
        for (dt, dz), dv in divisor.items():
            key = (at+dt, az-degree+dz)
            out[key] = (out.get(key, 0)-coefficient*dv) % p
            if not out[key]:
                del out[key]
    assert all(az < degree for _, az in out)
    return out


def power(a, exponent, p, m):
    out = {(0, 0): 1}
    a = remainder(a, p, m)
    while exponent:
        if exponent & 1:
            out = remainder(times(out, a, p), p, m)
        a = remainder(times(a, a, p), p, m)
        exponent //= 2
    return out


def pole_order(p, n):
    return sum(p**i for i in range(n))


def tensor_pole(a, pole, p):
    """Return coefficients in L, as (z degree, positive pole order)."""
    out = {}
    for (at, az), av in a.items():
        if at < pole:
            key = (az, pole-at)
            out[key] = (out.get(key, 0)+av) % p
    return clean(out, p)


def ordinary_string(a):
    return [{'t_degree': t, 'z_degree': z, 'coefficient': c}
            for (t, z), c in sorted(a.items(), key=lambda kv: (kv[0][1], kv[0][0]))]


def module_string(a):
    return [{'z_degree': z, 'pole_order': pole, 'coefficient': c}
            for (z, pole), c in sorted(a.items())]


def module_action(a, v, p, m):
    raw_v = {(-pole, z): coefficient for (z, pole), coefficient in v.items()}
    reduced = remainder(times(a, raw_v, p), p, m)
    return { (z, -t): coefficient for (t, z), coefficient in reduced.items() if t < 0 }


def square_zero_product(a, b, p, m):
    a0, a1 = a
    b0, b1 = b
    return (remainder(times(a0, b0, p), p, m),
            plus(module_action(a0, b1, p, m), module_action(b0, a1, p, m), p))


def minimal_level(p, m):
    n = 0
    while p**n < m:
        n += 1
    return n


def run():
    primes = [2, 3, 5, 7, 11, 13, 17, 19]
    levels = list(range(1, 5))
    thickenings = list(range(2, 7))
    z = {(0, 1): 1}
    lift_multipliers = [{(0, 0): 1}, {(1, 0): 1}, z,
                        {(0, 2): 1, (1, 0): 1}]
    out = {'arithmetic': 'exact sparse F_p[t,z]; exact negative-pole module',
           'scope': {'primes': primes, 'levels_on_second_order_test': levels,
                     'nilpotent_thickening_powers': thickenings,
                     'lift_multipliers': ['1', 't', 'z', 'z^2+t']},
           'basis_checks': [], 'counterexample_checks': [], 'cusp_checks': []}
    number_of_lift_checks = 0
    number_of_transition_checks = 0
    for p in primes:
        f = equation(p, 1)
        basis_check = {'p': p, 'rank_of_A': p, 'rank_of_second_order_test': 2*p,
                       'monic_equation_A': ordinary_string(f),
                       'monic_equation_second_order': ordinary_string(equation(p, 2))}
        for m in [1]+thickenings:
            for degree in range(p*m):
                a = {(0, degree): 1}
                assert remainder(a, p, m) == a
            assert remainder(equation(p, m), p, m) == {}
        basis_check['normal_basis_and_relation_checks'] = 'PASS'
        out['basis_checks'].append(basis_check)
        expected = {(p, 1): 1}
        one = {(0, 0): 1}
        assert square_zero_product(({}, expected), ({}, expected), p, 2) == ({}, {})
        inverse_section = {key: -value for key, value in expected.items()}
        assert square_zero_product((one, expected), (one, inverse_section), p, 2) == (one, {})
        assert tensor_pole(remainder(power(z, p, p, 2), p, 1), 1, p) == {}
        for n in levels:
            sn = pole_order(p, n)
            snext = pole_order(p, n+1)
            assert snext-p**n == sn
            assert tensor_pole(power(z, p**n, p, 2), sn, p) == expected
        for m in thickenings:
            n = minimal_level(p, m)
            zn = power(z, p**n, p, m)
            sn = tensor_pole(zn, pole_order(p, n), p)
            snext = tensor_pole(power(z, p**(n+1), p, m), pole_order(p, n+1), p)
            assert sn == snext
            for multiplier in lift_multipliers:
                different_lift = plus(z, times(f, multiplier, p), p)
                assert power(different_lift, p**n, p, m) == zn
                number_of_lift_checks += 1
            for r in range(1, m+1):
                level_r = minimal_level(p, r)
                restricted = tensor_pole(remainder(zn, p, r), pole_order(p, n), p)
                direct = tensor_pole(power(z, p**level_r, p, r),
                                     pole_order(p, level_r), p)
                assert restricted == direct
                number_of_transition_checks += 1
        out['counterexample_checks'].append({
            'p': p, 'pole_orders_n_0_to_4': [pole_order(p, n) for n in range(5)],
            'second_order_section': module_string(expected),
            'evaluation_on_X': [], 'level_independence': 'PASS',
            'lift_independence': 'PASS', 'restriction_naturality': 'PASS',
            'square_zero_section_squared': [],
            'square_zero_extension_automorphism_inverse_check': 'PASS'
        })
        # In k[a,b]/(b^2-a^3), reduce b^p using b^2=a^3.
        a_power = 3*(p//2)
        b_power = p % 2
        assert a_power >= p
        # b survives in k[a,b]/(a,b^2), while b^p is in (a^p).
        out['cusp_checks'].append({
            'p': p, 'remainder_of_b_mod_a_and_b2_minus_a3': 'b',
            'normal_form_b_power_p': {'a_degree': a_power, 'b_degree': b_power},
            'divisible_by_a_power_p': True,
            'remainder_mod_a_power_p_and_b2_minus_a3': 0,
            'u_semigroup_quotient_exponent': p,
            'quotient_exponent_in_semigroup_2_3': p >= 2
        })
    out['totals'] = {'prime_cases': len(primes),
                     'second_order_level_checks': len(primes)*len(levels),
                     'lift_checks': number_of_lift_checks,
                     'restriction_checks': number_of_transition_checks,
                     'cusp_ideal_checks': len(primes)}
    out['result'] = 'PASS'
    out['quantifier_limit'] = ('Finite exact corroboration only. The proof for every prime, '
                              'every nilpotent test, and every coefficient base ring is '
                              'the independent mathematical reconstruction.')
    return out


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
