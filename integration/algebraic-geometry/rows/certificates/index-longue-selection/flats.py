"""Intersection lattice of the ten character hyperplanes over F_163."""
from collections import Counter
from itertools import combinations, product
import json

prime = 163
edges = list(combinations(range(4), 2))

def row_reduce(rows):
    matrix = [[c % prime for c in row] for row in rows]
    rank = 0
    for j in range(6):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][j]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inv = pow(matrix[rank][j], -1, prime)
        matrix[rank] = [c * inv % prime for c in matrix[rank]]
        for i in range(len(matrix)):
            if i != rank:
                scalar = matrix[i][j]
                matrix[i] = [(a - scalar*b) % prime for a,b in zip(matrix[i],matrix[rank])]
        rank += 1
    return tuple(tuple(row) for row in matrix[:rank])

ambient = [1]*6
normals = [[int(i == j) for j in range(6)] for i in range(6)]
normals.extend([[int(v in edge) for edge in edges] for v in range(4)])
flats = {row_reduce([ambient])}
for normal in normals:
    flats |= {row_reduce(list(flat)+[normal]) for flat in flats}
distribution = dict(sorted(Counter(6-len(flat) for flat in flats).items(), reverse=True))
small_heads = {tuple(v)+(-sum(v) % prime,) for v in product((-1,0,1),repeat=5)}-{(0,)*6}
assert list(distribution.values()) == [1,10,45,75,30,1]
assert len(small_heads) == 242
counts = Counter()
for head in small_heads:
    weights = dict(zip(edges, head))
    for vertex in range(4):
        weights[vertex, 4] = -sum(value for edge,value in zip(edges,head) if vertex in edge) % prime
    zeros = sum(value % prime == 0 for value in weights.values())
    planes = sum(all(value % prime == 0 for edge,value in weights.items() if vertex in edge)
                 for vertex in range(5))
    counts["heads_with_cups"] += int(zeros > 0)
    counts["zero_edges"] += zeros
    counts["heads_on_planes"] += planes
    counts["cup_columns"] += zeros - 4*planes + 6*planes
assert counts["heads_with_cups"] == 210 and counts["cup_columns"] == 766
print(json.dumps(dict(nonzero_small_heads=len(small_heads), flats=len(flats),by_dimension=distribution,
                      columns=counts),indent=2))
