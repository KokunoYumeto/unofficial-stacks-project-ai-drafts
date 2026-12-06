"""Exact principal powers and the two balanced CM-type orbit constants."""
from fractions import Fraction
from math import factorial, comb
for m,qpow,R,C in ((4,768,Fraction(2),Fraction(80,3)),
                    (8,10569646080,Fraction(96,35),Fraction(2976,35))):
    w=2*factorial(m)
    q=2**(m*m//4-1)
    assert q*m*w//2==qpow
    orbit=comb(m,m//2)
    assert Fraction(3,4)*Fraction(2**m,orbit)==R
    assert 4*m*(Fraction(2**m,orbit)-1)==C
print('Both splitting-discriminant exponents and both pairs of CM-type constants agree.')
