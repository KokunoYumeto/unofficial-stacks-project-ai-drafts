"""Exact finite ingredients of the CM sign and 5-adic transport examples."""
from fractions import Fraction
from sympy import Poly, symbols, discriminant
x = symbols('x')
cyclotomic = Poly(x**4 - x**3 - 4*x**2 + 4*x + 1, x)
intervals = [(-2,Fraction(-19,10)),(Fraction(-1,4),Fraction(-1,5)),
             (Fraction(13,10),Fraction(7,5)),(Fraction(9,5),Fraction(19,10))]
assert all(cyclotomic.eval(a)*cyclotomic.eval(b)<0 for a,b in intervals)
assert len([k for k in range(15) if k % 3 == 1 and k % 5 == 4]) == 1
assert [k for k in range(15) if k % 3 == 1 and k % 5 == 4] == [4]
points = [(i,j) for i in range(7) for j in range(7) if (j*j-i*(i-1)*(i-3)) % 7 == 0]
assert points == [(0,0),(1,0),(3,0)]
trace = 7+1-(len(points)+1)
assert trace == 4 and (trace**2-4*7) % 5 not in {j*j % 5 for j in range(5)}
assert discriminant(x**3-4*x+1,x) == 229
print('Four real cyclotomic roots isolated; scalar 4 mod 15; #E(F7)=4; nonsquare mod 5; disc of real cubic=229.')
