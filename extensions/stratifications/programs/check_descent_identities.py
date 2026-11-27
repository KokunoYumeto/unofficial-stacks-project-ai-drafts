#!/usr/bin/env python3
"""Exact finite checks supplementing the universal algebraic proofs.

Run: python3 programs/check_descent_identities.py
No symbolic algebra package or input manuscript computation is used.
"""
from collections import defaultdict
from itertools import product
from math import comb
import json

def add(target, source, scalar=1):
    for key, value in source.items():
        target[key] += scalar * value
        if not target[key]:
            del target[key]

def differential(expr):
    out = defaultdict(int)
    for (coefficient, word), value in expr.items():
        for i in range(len(word)+1):
            key = (coefficient, word[:i]+('1',)+word[i:])
            out[key] += (-1)**i * value
            if not out[key]:
                del out[key]
    return dict(out)

def contraction(expr):
    out = defaultdict(int)
    for (coefficient, word), value in expr.items():
        if not word:
            continue
        head = () if word[0] == '1' else (word[0],)
        key = (tuple(sorted(coefficient+head)), word[1:])
        out[key] += value
    return {k: v for k, v in out.items() if v}

cech = []
for factors in range(10):
    word = tuple('a'+str(i) for i in range(factors))
    start = {(('c',), word): 1}
    result = defaultdict(int)
    add(result, contraction(differential(start)))
    add(result, differential(contraction(start)))
    assert dict(result) == start
    if factors:
        assert not differential(differential(start))
    cech.append({'tensor_factors': factors, 'hd_plus_dh': 'identity'})

bounds = []
for q in [1,2,3,4,5,7,9]:
    for s in range(1,5):
        degrees = [sum(v) for v in product(range(q), repeat=s)]
        assert max(degrees) == s*(q-1)
        bounds.append({'generators': s, 'power': q,
                       'nilpotence_bound': s*(q-1)+1,
                       'monomials_examined': len(degrees)})

mixed = 0
for q in [2,3,5]:
    for d in range(1,5):
        for m in range(1,5):
            maximum = max(a+sum(v) for a in range(m)
                          for v in product(range(q), repeat=d))
            assert maximum+1 == m+d*(q-1)
            mixed += 1

frobenius = []
for p in [2,3,5,7,11]:
    for n in range(1,4):
        q = p**n
        assert all(comb(q,j) % p == 0 for j in range(1,q))
        pairs = [divmod(e,q) for e in range(3*q+1)]
        assert len(set(pairs)) == len(pairs)
        assert all(e == q*v+r and 0 <= r < q
                   for e,(v,r) in enumerate(pairs))
        frobenius.append({'p':p,'n':n,'q':q,'binomial_check':'pass'})

print(json.dumps({
    'outcome':'PASS',
    'cech_contraction':cech,
    'diagonal_cofinality_bounds':bounds,
    'mixed_nilpotence_bounds_checked':mixed,
    'frobenius_power_and_monomial_division':frobenius,
    'scope':'Exact finite checks; universal claims are proved in the chapter. '
            'These are not formal certificates of the categorical theorems.'
},indent=2))
