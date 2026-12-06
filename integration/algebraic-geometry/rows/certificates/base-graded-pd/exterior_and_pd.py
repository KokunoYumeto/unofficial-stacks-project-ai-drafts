"""Integer and finite-ring checks for exterior differentials and divided powers."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial, gcd
import json
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def wedge(a, b):
    if set(a) & set(b):
        return 0, ()
    inversions = sum(i > j for i in a for j in b)
    return (-1) ** inversions, tuple(sorted(a + b))


def differential(word):
    result = defaultdict(int)
    generator_images = {0: (1, 2), 1: (0, 1)}
    for i, letter in enumerate(word):
        if letter not in generator_images:
            continue
        sign, term = wedge(word[:i], generator_images[letter]); sign2, term = wedge(term, word[i+1:]); result[term] += (-1)**i * sign * sign2
    return {a: v for a, v in result.items() if v}


def exterior():
    basis = [v for i in range(4) for v in combinations(range(3), i)]
    for a in basis:
        for b in basis:
            c, w = wedge(a, b)
            lhs = {t: c*n for t, n in differential(w).items() if c*n}
            rhs = defaultdict(int)
            for t, n in differential(a).items():
                s,w = wedge(t,b); rhs[w] += n*s
            for t,n in differential(b).items():
                s,w = wedge(a,t); rhs[w] += (-1)**len(a)*n*s
            assert lhs == {t: n for t,n in rhs.items() if n}
    assert differential((1,2)) == {(0,1,2):1}
    source, target = list(combinations(range(6),2)),list(combinations(range(6),4))
    matrix = Matrix.zeros(len(target), len(source))
    for c,v in enumerate(source):
        for r in range(3):
            sign,w = wedge((2*r,2*r+1), v)
            if sign: matrix[target.index(w), c] += sign
    smith = [abs(int(i)) for i in smith_normal_form(matrix,domain=ZZ).diagonal()]
    assert smith == [1]*14+[2]
    return {'basis_pair_Leibniz_checks':64,'d_squared_x':{'xyz':1}, 'full_genus_three_Lefschetz_Smith':smith}


def signed_invariants():
    # One even and two odd generators. Compute invariant coefficients from all adjacent transpositions independently of the multiset stabilizer argument.
    checks = 0
    for n in range(1,7):
        for multiset in combinations_with_replacement(range(3),n):
            words = sorted(set(permutations(multiset)))
            for mod in [2,3,4,6,9]:
                count=0
                for initial in range(mod):
                    assigned={multiset:initial}; todo=[multiset]; consistent=True
                    while todo:
                        w=todo.pop()
                        for j in range(n-1):
                            v=w[:j]+(w[j+1],w[j])+w[j+2:]
                            value=assigned[w]*(-1 if w[j] and w[j+1] else 1)%mod
                            if v in assigned:
                                if assigned[v]!=value:consistent=False
                            else:assigned[v]=value; todo.append(v)
                    assert len(assigned)==len(words)
                    count += consistent
                odd_repeat=any(multiset.count(b)>1 for b in [1,2]); assert count==(gcd(mod,2) if odd_repeat else mod)
                checks+=1
    return checks


def vp_factorial(n,p):
    s=0
    while n:
        n//=p; s+=n
    return s


def partitions(n,lo=1):
    if not n:
        yield ();return
    for k in range(lo, n+1):
        for rest in partitions(n-k,k):yield (k,)+rest


def divided_powers():
    count=0
    for n in range(1,23):
        for parts in partitions(n):
            den=1
            for k in parts:den*=factorial(k)
            for p in [2,3,5,7,11]:
                for t in [1,2,3]:
                    valuation=t*n-sum(vp_factorial(k,p) for k in parts)
                    lower=t*n-vp_factorial(n,p);assert valuation>=lower
                    assert valuation==lower if len(parts)==1 else True
                    assert factorial(n)%den==0;count+=1
    corners=0
    for p in [2,3,5,7,11,13]:
        for j in range(1,4):
            r=p**j;s=p*r
            assert vp_factorial(s,p)-vp_factorial(r,p)-vp_factorial(s-r,p)==1
            for h in range(1,s-r+1):
                assert vp_factorial(s,p)-vp_factorial(h,p)-vp_factorial(s-h,p)>=1;corners+=1
    return {'partition_valuations':count,'adjacent_prime_power_corner_coefficients':corners}


if __name__=='__main__':
    record={**exterior(),'signed_orbit_congruence_systems':signed_invariants(),**divided_powers()}
    print(json.dumps(record,indent=2))
