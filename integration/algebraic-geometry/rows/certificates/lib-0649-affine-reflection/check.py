"""Check all ordinary row-function identities modulo eight."""
from pathlib import Path
from itertools import product
import json

identity = (1, 0, 0)
even = {(x, a, b) for x, a, b in product(range(0, 8, 2), range(8), range(8))}

def multiply(r, s):
    x, a, b = r
    y, c, d = s
    return x*y % 8, (a+x*c) % 8, (d+y*b) % 8

def binary_correction(b, i):
    def low(n):
        return n & 1
    def digit_product(n):
        return low(n) * low(n // 2)
    return 4*(low(b)*digit_product(i) + digit_product(b)*low(i))

def check(monoid, function):
    for r, s in product(monoid, repeat=2):
        w = multiply(r,s)
        assert w in monoid
        for i in range(8):
            lhs = function[w][i] - r[0]*function[s][i]
            lhs -= function[r][(s[1] + s[0]*i) % 8] - function[r][s[1]]
            assert (lhs-r[1]*s[2]*i) % 8 == 0, (r,s,i,lhs)
    return dict(actors=len(monoid), coordinates=8, identities=8*len(monoid)**2)

linear = even | {(x,0,0) for x in (1,3,5,7)}
H = {r: [r[1]*r[2]*i - (binary_correction(r[2],i) if r[0] in (2,6) else 0)
          for i in range(8)] for r in linear}
mirror = even | {identity, (7,0,1)}
F = {r: [r[1]*r[2]*i for i in range(8)] for r in mirror if r[0] == 0 or r == identity}
vectors = Path(__file__).with_name('reflection-vectors.txt').read_text().splitlines()
for r, digits in zip(sorted(mirror-set(F)), vectors, strict=True):
    F[r] = [0] + list(map(int, digits))
print(json.dumps(dict(linear_units=check(linear,H), reflected=check(mirror,F)),indent=2))
