"""Reconstruct the two graph-divisor tensors over F5 and the integral eight-block witness."""
from itertools import combinations, permutations, product
from functools import reduce
from operator import xor
import json

indices = list(combinations(range(8), 4))
residues = [
    4,4,1,3,4,0,0,3,0,1,3,3,3,1,2,2,3,4,2,4,
    3,2,2,1,3,4,2,4,3,4,1,4,2,4,1,3,1,4,3,2,
    0,0,3,2,3,1,1,4,2,3,2,1,4,4,1,3,4,1,3,0,
    4,2,2,3,1,3,4,4,2,2,
]

def sign(seq):
    inversions = sum(a>b for a,b in combinations(seq,2))
    return -1 if inversions%2 else 1

def determinant(matrix):
    a = [list(row) for row in matrix]
    parity, previous = 1, 1
    for j in range(len(a)-1):
        pivot_row = next((i for i in range(j,len(a)) if a[i][j]),None)
        if pivot_row is None:
            return 0
        if pivot_row != j:
            a[j],a[pivot_row] = a[pivot_row],a[j]
            parity *= -1
        pivot = a[j][j]
        for i in range(j+1,len(a)):
            for k in range(j+1,len(a)):
                numerator = pivot*a[i][k]-a[i][j]*a[j][k]
                value,remainder = divmod(numerator,previous)
                assert remainder == 0
                a[i][k] = value
        previous = pivot
    return parity*a[-1][-1]

def derivative(coefficients):
    # Apply each of the 64 elementary substitutions to every exterior monomial independently.
    columns = []
    for i,j in product(range(8), repeat=2):
        column = dict.fromkeys(indices,0)
        for monomial,coefficient in zip(indices,coefficients):
            if j in monomial:
                out = tuple(i if k==j else k for k in monomial)
                if len(set(out)) == 4:
                    column[tuple(sorted(out))] += sign(out)*coefficient
        columns.append(list(column.values()))
    return [list(row) for row in zip(*columns)]

matrices = {'1':((1,0),(0,1)), 'I':((2,0),(0,3)), 'F':((0,2),(1,0)), 'IF':((0,4),(3,0))}
def divisor(i,j,end):
    rows = [[0]*8 for _ in range(2)]
    for k in range(2):
        rows[k][2*i+k] = 1
        rows[k][2*j:2*j+2] = matrices[end][k]
    return rows

pairs = [((1,3,'1'),(2,3,'IF')),((2,3,'1'),(2,3,'I')),((1,2,'F'),(1,2,'IF')),
         ((0,1,'I'),(0,3,'F')),((0,1,'1'),(1,2,'F')),((0,2,'1'),(1,3,'I'))]
products = [divisor(*a)+divisor(*b) for a,b in pairs]
small = [sum(determinant([[row[k] for k in indices4] for row in pair]) for pair in products)%5 for indices4 in indices]
assert small[0] == 3
values = [determinant([[v%5 for v in row] for row in derivative(c)[:64]]) for c in (residues,small)]
assert values == [26723729698312903479574054159209851065213568,17874121438459061441130235408435267443328]

weights = [reduce(xor,I) for I in indices]
zero = [I for I,w in zip(indices,weights) if w==0]
witness = [zero.index(I)+1 if I in zero else 0 for I in indices]
matrix = derivative(witness)
blocks = []
for d in range(8):
    rows = [i for i,w in enumerate(weights) if w==d][:8]
    cols = [8*(j^d)+j for j in range(8)]
    blocks.append(determinant([[matrix[i][j] for j in cols] for i in rows]))
assert blocks == [-1290240,-230400,-2073600,-921600,-11289600,-8294400,-3686400,-2073600]
print(json.dumps(dict(residue_minor=values[0],six_product_minor=values[1],mod_5=[n%5 for n in values],
                      six_product_coordinates=small,block_minors=blocks,mod_101=[b%101 for b in blocks]),indent=2))
