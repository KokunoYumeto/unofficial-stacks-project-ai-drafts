"""Test the net's six reorderings and all 64 principal loop coordinates."""
from itertools import permutations, product
from collections import Counter
import json
Q = range(8)
def mul(a,b):
    return a ^ b ^ int(a//2 == b//2 == 1)
triples = [(a,b,mul(a,b)) for a,b in product(Q, repeat=2)]
counts = Counter()
for indexes in permutations(range(3)):
    tab = {(z[indexes[0]],z[indexes[1]]):z[indexes[2]] for z in triples}
    right = {(value,b):a for (a,b),value in tab.items()}
    left = {(a,value):b for (a,b),value in tab.items()}
    for a,b in product(Q,repeat=2):
        e = tab[a,b]
        op = {(x,y):tab[right[x,b],left[a,y]] for x,y in product(Q,repeat=2)}
        assert all(op[e,x] == x == op[x,e] for x in Q)
        for x in Q:
            inv = next(y for y in Q if op[x,y]==e)
            assert op[inv,x]==e
        failures = sum(op[op[x,x],y] != op[x,op[x,y]] for x,y in product(Q,repeat=2))
        assert failures > 0
        counts[failures] += 1
print(json.dumps({'isotopes':sum(counts.values()),'left_alternative_failure_histogram':dict(sorted(counts.items()))},indent=2))
