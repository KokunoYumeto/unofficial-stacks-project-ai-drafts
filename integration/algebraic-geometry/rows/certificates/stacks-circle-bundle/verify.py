"""Check the cellular chain complex of the free antipodal/reflection quotient."""
import itertools
from collections import Counter
from sympy import Matrix, zeros

def opposite(cell):
    face, circle_cell = cell
    return tuple(-v for v in face), (5 - circle_cell if circle_cell >= 2 else circle_cell)

def orbit(cell):
    return min(cell, opposite(cell))

def degree(cell):
    face, circle_cell = cell
    return len(face) - 1 + int(circle_cell >= 2)

def boundary(cell):
    face, circle_cell = cell
    terms = Counter()
    if len(face) > 1:
        for k in range(len(face)):
            terms[orbit((face[:k] + face[k+1:], circle_cell))] += (-1)**k
    if circle_cell >= 2:
        parity = (-1)**(len(face)-1)
        terms[orbit((face, 1))] += parity
        terms[orbit((face, 0))] -= parity
    return terms

all_cells = set()
for size in (1,2,3):
    for axes in itertools.combinations((1,2,3),size):
        for signs in itertools.product((-1,1), repeat=size):
            face = tuple(i*e for i,e in zip(axes,signs))
            all_cells.update(orbit((face,i)) for i in range(4))
levels = [sorted(x for x in all_cells if degree(x)==k) for k in range(4)]
boundaries = []
for k in (1,2,3):
    target = {v:i for i,v in enumerate(levels[k-1])}
    matrix = zeros(len(target), len(levels[k]))
    for j,cell in enumerate(levels[k]):
        for v,c in boundary(cell).items():
            matrix[target[v],j] += c
    boundaries.append(matrix)
assert all((left*right).is_zero_matrix for left,right in zip(boundaries,boundaries[1:]))
ranks = [0]+[m.rank() for m in boundaries]+[0]
cells = [len(v) for v in levels]
betti = [n-ranks[i]-ranks[i+1] for i,n in enumerate(cells)]
assert cells==[6,18,20,8] and ranks[1:-1]==[5,13,7] and betti==[1,0,0,1]
print('Quotient cells',cells,'boundary ranks over Q',ranks[1:-1],'rational Betti numbers',betti)
