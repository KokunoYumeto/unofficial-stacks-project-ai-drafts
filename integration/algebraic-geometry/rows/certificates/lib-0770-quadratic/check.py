"""Verify the universal integral quadratic identities in the folio corrections."""
from sympy import symbols, expand
b1,b2,c1,c2,x,y,z = symbols("b1 b2 c1 c2 x y z")
d1,d2 = b1**2-4*c1, b2**2-4*c2
q1,q2 = x*x+b1*x+c1,y*y+b2*y+c2
product = x*y+(-b1-x)*(-b2-y)
constant = c1*d2 + c2*d1 + 4*c1*c2
q_product = product**2-b1*b2*product+constant
claimed = b2**2*q1+b1**2*q2+4*(q1*q2-c1*q2-c2*q1)
assert expand(q_product-claimed)==0
print('Corrected quadratic product: all integral coefficients agree.')
other = b1**2*q1+b2**2*q2+4*(q1*q2-c1*q2-c2*q1)
example={b1:1,b2:2,c1:0,c2:0,x:1,y:0}
print('At b1=1,b2=2,c1=c2=0,x=1,y=0:', q_product.subs(example), other.subs(example))
assert q_product.subs(example) != other.subs(example)
assert expand(4*constant - (b1*b1*b2*b2-d1*d2))==0
assert expand(product-(2*x*y+b1*y+b2*x+b1*b2))==0
print('Both the discriminant product and generator conjugation match over the integers.')
