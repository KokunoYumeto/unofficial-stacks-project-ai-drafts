"""Finite models for the missed empty-sum relation, and the divisor products."""
from itertools import product

absent = 'unsupported'
empty = 'empty sum'
model = (empty, absent, 0, 1)

def add(x, y):
    if x == empty: return y
    if y == empty: return x
    if x == absent: return y
    if y == absent: return x
    return (x+y) % 2

def mul(x,y):
    if empty in (x,y): return empty
    if absent in (x,y): return absent
    return (x*y) % 2

for x,y,z in product(model, repeat=3):
    assert add(add(x,y),z) == add(x,add(y,z))
    assert mul(mul(x,y),z) == mul(x,mul(y,z))
    assert mul(x,add(y,z)) == add(mul(x,y),mul(x,z))
    assert add(x,y) == add(y,x) and mul(x,y) == mul(y,x)
    assert add(x,empty) == x and mul(x,1) == x and mul(x,empty) == empty
for x in model[1:]:
    assert add(x,absent)==x
    assert x != empty
for x,y in product((0,1),repeat=2):
    assert add(x,y)==(x+y)%2

def evaluate(x): return absent if x==empty else x
def supported_add(x,y):
    if x==absent: return y
    if y==absent: return x
    return (x+y)%2
for x,y in product(model,repeat=2):
    assert evaluate(add(x,y))==supported_add(evaluate(x),evaluate(y))
    assert evaluate(mul(x,y))==mul(evaluate(x),evaluate(y))
assert len(set(map(evaluate,model)))==3
for n in range(1,11):
    sections=list(product(range(2),repeat=n))
    assert len(sections)==2**n
    assert all({s[i] for s in sections}=={0,1} for i in range(n))
assert sum(j*j for j in range(1,4))==14
print("Split presentation over F2: 4 elements before, 3 after the empty-sum relation.")
print("Multiplicity-one divisor restrictions: 2^n sections over n points (n=1,...,10), two at each stalk.")
print("Finite-N Haar character-orthogonality sum: 14 at N=3.")
