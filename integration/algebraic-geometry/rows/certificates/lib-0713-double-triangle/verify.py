"""Recover all strict nerve boundaries and the signed generator of XVIII.7."""
from itertools import combinations, permutations
from collections import Counter
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

vertices = tuple('012')
edges = tuple(''.join(pair) for pair in combinations(vertices, 2))
triangles = ('A', 'B')
objects = triangles + edges + vertices

def above(first, second):
    return ((first in triangles and second in edges + vertices)
            or (first in edges and second in vertices and second in first))

chains = [[chain for chain in combinations(objects, length)
           if all(above(a, b) for a, b in zip(chain, chain[1:]))]
          for length in (1, 2, 3)]

def boundary(chain):
    return [(chain[:i] + chain[i+1:], (-1)**i) for i in range(len(chain))]

matrices = []
for i in (1, 2):
    source, target = chains[i], chains[i-1]
    matrices.append(Matrix([[dict(boundary(s)).get(t, 0) for s in source] for t in target]))
assert (matrices[0]*matrices[1]).is_zero_matrix

c = Counter()
for edge, sign in [('01', 1), ('12', 1), ('02', -1)]:
    c[(edge, edge[1])] += sign
    c[(edge, edge[0])] -= sign
for t in triangles:
    U = Counter()
    for perm in permutations(vertices):
        sign = (-1)**sum(x > y for x, y in combinations(perm, 2))
        U[(t, ''.join(sorted(perm[:2])), perm[0])] += sign
    assert matrices[1]*Matrix([U[s] for s in chains[2]]) == -Matrix([c[s] for s in chains[1]])

smith = []
for m in matrices:
    diag = smith_normal_form(m, domain=ZZ).diagonal()
    smith.append([abs(int(s)) for s in diag if s])
assert list(map(len, chains)) == [8,18,12]
assert smith == [[1]*7, [1]*11]
print(json.dumps({'chain_ranks': list(map(len, chains)), 'smith_nonzero':smith,
                  'triangle_boundaries_equal_minus_c':True, 'primitive_integral_H2_rank':1},indent=2))
