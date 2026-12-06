"""Enumerate the integral graph classes for six distinct rows modulo eight."""
from itertools import combinations, product
from math import gcd
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_decomp

q = 8
identity = (1, 0)
coordinate_changes = list(product(range(1, q, 2), range(q)))

def multiply(g, h):
    return g[0] * h[0] % q, (g[1] + g[0] * h[1]) % q

def orbit(group, values):
    return {tuple((w * b + (1-u) * z) % q for (u, _), b in zip(group, values))
            for w, z in coordinate_changes}

def closure(generators, values):
    assigned = {identity: 0}
    todo = [identity]
    for g in todo:
        for h, bh in zip(generators, values):
            gh = multiply(g, h)
            b = (bh + h[0] * assigned[g]) % q
            if gh in assigned:
                if assigned[gh] != b:
                    return {}
            else:
                assigned[gh] = b
                todo.append(gh)
    return assigned

def retraction_test(rows, group):
    # By averaging a rational coboundary has denominator dividing |G|.
    # Its potential evaluates on the five augmentation basis elements.
    equations = []
    n = len(group)
    for u, z in group:
        for i, x in enumerate(rows[1:]):
            row = [int((u*x+z)%q == y) - int(z == y) - int(x == y) for y in rows[1:]]
            equations.append(row)
    diagonal, left, _ = smith_normal_decomp(Matrix(equations), domain=ZZ)
    def feasible(b):
        right = left * Matrix([n*v*x for v in b for x in rows[1:]])
        return all(int(y) % gcd(int(diagonal[j,j]) if j<diagonal.cols else 0, n*q) == 0
                   for j, y in enumerate(right))
    return feasible

def classify(rows):
    stabilizer = tuple(g for g in coordinate_changes
                       if {(g[0]*x+g[1])%q for x in rows} == set(rows))
    passing = []
    count = 0
    for size in range(1,len(stabilizer)+1):
        for group in combinations(stabilizer,size):
            if identity not in group or any(multiply(g,h) not in group for g,h in product(group, repeat=2)):
                continue
            gens = []
            covered = {identity}
            for g in group:
                if g not in covered:
                    gens.append(g)
                    covered = closure(gens,[0]*len(gens))
            classes = set()
            for values in product(range(q),repeat=len(gens)):
                b=closure(gens, values)
                if b:
                    classes.add(min(orbit(group,[b[g]for g in group])))
            feasible = retraction_test(rows, group)
            count += len(classes)
            passing.extend((group, b) for b in sorted(classes) if feasible(b))
    maximal = []
    for group,b in passing:
        if any(len(h)>len(group) and set(group)<=set(h) and b in orbit(group,[bh[h.index(g)] for g in group]) for h,bh in passing):
            continue
        maximal.append([group,b])
    return {'rows':rows, 'scalar_classes':count, 'integral_classes':len(passing), 'maxima':maximal}

if __name__ == '__main__':
    r=[classify(s)for s in [(0,1,2,3,4,5),(0,1,2,3,4,6),(0,1,2,4,5,6)]]
    assert [(a['scalar_classes'],a['integral_classes'],len(a['maxima']))for a in r] == [(3,3,2),(7,5,1),(31,28,5)]
    print(json.dumps(r,indent=2))
