"""Check the complete degree-51 polynomial of the sixfold supplier exactly."""
from math import factorial
import sympy as s
D=s.symbols('D')
r=64*D
a=(D-1)/(8*D)
R=560*r**2+8*D*r+6
q=R+7
p=[r,-8*(D-1),-2,(D-1)/(12*D),1/(96*D),-(D-1)/(3840*D**2),-1/(46080*D**2)]
N=s.Poly(s.expand(720*64*D**3*sum(v*(-r**2)**j*s.expand(3*R-r**2*a)**(6-j)/factorial(6-j) for j,v in enumerate(p))),D,domain=s.QQ)
a2=-r**4*(D+1)**2/(18*D)
a3=r**6*(D-1)*(D+1)**2/(648*D**2)
def poly(z):return s.Poly(s.expand(z),D,domain=s.QQ)
u=7*N-poly(r*q)
v=N.mul_ground(s.Rational(49,2))-poly(r*q**2/2+a2)
w=N.mul_ground(s.Rational(343,6))-poly(r*q**3/6+q*a2+a3)
C=poly(3**6*720*64*D**3)*(2*w-u*v+(u**3).mul_ground(s.Rational(1,6)))
bound=8*sum(abs(v)*4**j[0] for j,v in C.terms())
assert N.degree()==16 and C.degree()==51
assert 6432*10**171 < bound < 6434*10**171
assert 8*C.eval(4)>10**174
print('degrees',N.degree(),C.degree(),'coefficient bound verified')
