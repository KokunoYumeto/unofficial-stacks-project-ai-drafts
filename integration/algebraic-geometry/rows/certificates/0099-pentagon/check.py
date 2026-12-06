"""Reconstruct the integral S4 pentagon image from the printed Lyndon coefficients."""
from collections import Counter
from functools import lru_cache
from itertools import permutations

# The 42 integral coordinates of 2h in the printed Lyndon basis.
coefficients = [
    ('xxxxxxyyy', 2), ('xxxxxyxyy', -18), ('xxxxxyyxy', -24),
    ('xxxxxyyyy', -6), ('xxxxyxxyy', 18), ('xxxxyxyxy', -12),
    ('xxxxyxyyy', 19), ('xxxxyyxxy', 18), ('xxxxyyxyy', 48),
    ('xxxxyyyxy', 49), ('xxxxyyyyy', 6), ('xxxyxxxyy', -2),
    ('xxxyxxyxy', 32), ('xxxyxxyyy', -1), ('xxxyxyxxy', 20),
    ('xxxyxyxyy', 17), ('xxxyxyyxy', 11), ('xxxyxyyyy', -13),
    ('xxxyyxxyy', -20), ('xxxyyxyxy', -12), ('xxxyyxyyy', -43),
    ('xxxyyyxxy', -20), ('xxxyyyxyy', -105), ('xxxyyyyxy', -49),
    ('xxxyyyyyy', -2), ('xxyxxyxyy', -41), ('xxyxxyyxy', -72),
    ('xxyxxyyyy', -17), ('xxyxyxxyy', 59), ('xxyxyxyxy', -18),
    ('xxyxyxyyy', -34), ('xxyxyyxyy', -18), ('xxyxyyyxy', -68),
    ('xxyxyyyyy', 12), ('xxyyxxyyy', -11), ('xxyyxyxyy', -51),
    ('xxyyxyyyy', 30), ('xxyyyxyxy', -10), ('xxyyyxyyy', 40),
    ('xxyyyyxyy', 60), ('xxyyyyyxy', 24), ('xyxyxyxyy', 6),
]

def linear(terms):
    result = Counter()
    for factor, element in terms:
        for key, value in element.items():
            result[key] += factor * value
    return {key: value for key, value in result.items() if value}

def multiply(a, b):
    result = Counter()
    for g, x in a.items():
        for h, y in b.items():
            result[tuple(g[i] for i in h)] += x * y
    return {g: v for g, v in result.items() if v}

def evaluate(x, y):
    @lru_cache(maxsize=None)
    def word(w):
        if len(w) == 1:
            return x if w == "x" else y
        for i in range(1, len(w)):
            v = w[i:]
            if all(v < v[j:] for j in range(1, len(v))):
                a, b = word(w[:i]), word(v)
                return linear([(1, multiply(a, b)), (-1, multiply(b, a))])
        raise ValueError(w)
    return linear((c, word(w)) for w, c in coefficients)

def tr(i,j):
    perm = list(range(4))
    perm[i-1], perm[j-1] = perm[j-1], perm[i-1]
    return {tuple(perm):1}

def plus(a,b):
    return linear([(1,a),(1,b)])

a,b,c,d,e = tr(1,2),tr(1,3),tr(2,3),tr(2,4),tr(3,4)
delta = linear([(1,evaluate(a,plus(c,d))), (1,evaluate(plus(b,c),e)),
                (-1,evaluate(c,e)),(-1,evaluate(plus(a,b),plus(d,e))),(-1,evaluate(a,c))])
assert len(coefficients) == 42, len(coefficients)
assert delta == linear([(29120,e),(-29120,a)]), delta
print("Verified all 24 coefficients: 29120 times ((34)-(12)).")
