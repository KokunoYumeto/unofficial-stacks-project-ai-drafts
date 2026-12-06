"""Verify the order-two subgroup formulas over the domain uv=2."""
from sympy import symbols, expand, cancel, rem
v,x,t,w=symbols('v x t w')
u=2/v
z=-v**2*x
equation=z+(u+v**2)*x*z+z*z-x**3
assert cancel(rem(expand(equation),x*x+v*x,x))==0
assert cancel((2+(u+v**2)*x+z).subs(x,-v))==0
# Arithmetic in the rank-two coordinate algebra and its tensor square.
def reduced(expr):
    return cancel(rem(rem(expand(expr),t*t+t,t),w*w+w,w))
law=t+w+u*v*t*w
assert reduced(law**2+law)==0
assert reduced(v*law-(v*t+v*w+u*(v*t)*(v*w)))==0
assert reduced(u*law-(u*t+u*w+v*(u*t)*(u*w)))==0
for a in range(3):
    for b in range(3):
        if a+b:assert reduced((u*t)**a*(v*t)**b-(-1)**(a+b-1)*u**a*v**b*t)==0
print('Weierstrass, order-two, Hopf law and closure subalgebra identities verified.')
