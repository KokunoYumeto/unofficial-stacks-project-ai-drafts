"""Finite factors and discriminant used in the primitive quintic constructions."""
from sympy import Poly, symbols, discriminant
x,t=symbols('x t')
f=x**5-x-t
assert discriminant(f,x)==3125*t**4-256
for p,expected in [(2,[2,3]),(3,[5])]:
    g=Poly(f.subs(t,1),x,modulus=p)
    factors=g.factor_list()[1]
    assert sorted(h.degree() for h,e in factors for _ in range(e))==expected
    assert g.gcd(g.diff()).degree()==0
print('Discriminant 3125 t^4−256; squarefree factor degrees (2,3) mod 2 and (5) mod 3.')
