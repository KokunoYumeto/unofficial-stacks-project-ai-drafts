"""Normalized rational bar differential of the five-element rectangular-band monoid."""
from itertools import product
import json
from sympy import zeros
arrows = tuple(product(range(2), repeat=2))
def boundary(n):
    low = list(product(arrows, repeat=n-1))
    high = list(product(arrows, repeat=n))
    idx = {word:i for i,word in enumerate(low)}
    d = zeros(len(low), len(high))
    for col,word in enumerate(high):
        faces = [word[1:]]
        for j in range(n-1):
            merged = (word[j][0], word[j+1][1])
            faces.append(word[:j]+(merged,)+word[j+2:])
        faces.append(word[:-1])
        for i,face in enumerate(faces):
            d[idx[face], col] += (-1)**i
    return d
a,b=boundary(2),boundary(3)
assert (a*b).is_zero_matrix
ranks=[a.rank(),b.rank()]
assert ranks==[4,11]
print(json.dumps(dict(dimensions=[1,4,16,64],ranks=ranks,H2=16-sum(ranks)),indent=2))
