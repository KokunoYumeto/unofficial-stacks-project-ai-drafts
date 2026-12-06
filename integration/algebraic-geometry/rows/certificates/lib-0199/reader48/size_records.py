"""The pasted numerical records and a finite product-of-norms control case."""
from fractions import Fraction as Q
from itertools import product
from math import prod
k,m,t,r,f=8,2,15,9,8
assert 4*t*r+1==541>max(11,7)
assert -Q(7,2)-(-Q(1,2))==-3
assert r+t==24<8*f*r+4==580
assert 3**4==81
d=(2,3)
coeff={a:prod((Q(1) if b==0 else Q(0))-Q(1,s) for b,s in zip(a,d)) for a in product(*map(range,d))}
assert coeff[0,0]==Q(1,3)
for j in range(2):
 for a in coeff:
    assert sum(v for b,v in coeff.items() if b[1-j]==a[1-j])==0
print('Host constant 541, endpoint −3, rank 24 < 580. Product norm-kernel check passed.')
