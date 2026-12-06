from fractions import Fraction as F
from math import gcd
from sympy import factorint
from itertools import product
def orbit(x):
 x=F(x);return {x,1-x,1/x,1/(1-x),x/(x-1),(x-1)/x}
def squareclass(x):
 n=x.numerator*x.denominator;d=1 if n>0 else -1
 for p,k in factorint(abs(n)).items():
  if k%2:d*=p
 return d
def j(x):return 256*(x*x-x+1)**3/(x*x*(1-x)**2)
def ep(t,p):return 1+sum(1 for x,y in product(range(p),repeat=2) if (y*y-x*(x-1)*(x-t))%p==0)
def modulus(x,p):return x.numerator*pow(x.denominator,-1,p)%p
orbits=[orbit(x) for x in [2,3,4,9]];pts=set.union(*orbits);assert len(pts)==21
pairs={(squareclass(x),squareclass(1-x)) for x in pts};assert len(pairs)==21
assert all(len({j(x) for x in o})==1 for o in orbits)
assert [len(x) for x in orbits]==[3,6,6,6] and sum(3 in factorint(j(x).denominator)for x in pts)==18
assert pow(5,9,11)*2*pow(23,-9,11)%11==7 and 13*pow(23,-9,11)%11==2
assert (2*pow(127,31,47)%47,-11*pow(23,27,47)%47)==(33,33)
assert (modulus(F(11,50),23),ep(20,23),ep(15,23))==(20,32,16)
sq={t*t%11 for t in range(1,11)}
s=[(v,w,z) for v,w,z in product(sorted(sq),repeat=3) if (5+3*v+z)%11==0 and (6+6*v+8*w)%11==0]
assert s==[(1,4,3),(9,9,1)]
def congruence_count(n):
 return sum((u-1)%gcd(n,8)==0 and (v-1)%gcd(n,8)==0 and (u+v-2)%gcd(n,3)==0 for u in range(n) for v in range(n))
for n in range(1,85):
 a=b=0;M=n
 while M%2==0:a+=1;M//=2
 while M%3==0:b+=1;M//=3
 assert congruence_count(n)==2**(2*max(0,a-3))*3**max(0,2*b-1)*M*M
print('21 distinct parameters and squareclass pairs; denominators and traces checked. Good-prime tests at 11, 23 and 47 and all 84 small Kummer fibre cardinalities pass.')
