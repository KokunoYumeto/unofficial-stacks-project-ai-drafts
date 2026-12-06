"""Exhaust the degree-three linear conjugator equations in the finite F2 algebra."""
from itertools import product
def pol(mask,n):
    return {''.join(w) for i,w in enumerate(product('XY', repeat=n)) if mask>>i & 1}
def bracket(c,t):
    return {w+t for w in c}^{t+w for w in c}
for d in [1,2]:
    assert [i for i in range(2**(2**d)) if not bracket(pol(i,d),'X') and not bracket(pol(i,d),'Y')]==[0]
w=bracket(bracket(bracket({'X'},'Y'),'Y'),'X')
assert w=={'XXYY','YYXX'}
assert not any(bracket(pol(i,3),'X')==bracket(pol(i,3),'Y')==w for i in range(256))
assert [sum(r**i for i in range(1,5)) for r in (3,5)]==[120,780]
print('256 degree-three conjugators tested; no solution. Ambient order exponents 120 and 780.')
