"""Verify the leading-unit certificates of the ramified integral divisor argument."""
from itertools import product
from math import comb

def matching_polynomial(word, prime):
    opens = []
    pairs = []
    for j, symbol in enumerate(word):
        if symbol == 0:
            opens.append(j)
        elif opens:
            pairs.append((opens.pop(),j))
        else:
            return None
    # Bit 0 represents x, bit 1 represents y. Remaining x slots are paired by x*x.
    assert len(opens) % 2 == 0
    terms = {0:1}
    for i,j in pairs:
        updated = {}
        for mask, coefficient in terms.items():
            for index, sign in [(j,1),(i,-1)]:
                bit = 1 << (len(word)-1-index)
                updated[mask | bit] = (updated.get(mask | bit,0)+sign*coefficient) % prime
        terms = {a:b for a,b in updated.items() if b}
    return terms

for prime in (2,3,5,7):
    for slots in (2,4,6,8,10,12):
        leading = set()
        for word in product((0,1),repeat=slots):
            entries = matching_polynomial(word,prime)
            if entries is None: continue
            mask = sum(value << (slots-1-i) for i,value in enumerate(word))
            assert min(entries) == mask and entries[mask] == 1
            leading.add(mask)
        assert len(leading) == comb(slots,slots//2)
    print("Prime",prime,"all even blocks through twelve slots verified")
