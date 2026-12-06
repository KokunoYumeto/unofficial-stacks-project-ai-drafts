"""Exact coefficient checks for the three displayed low-rank lattice matrices."""
import json
import sympy as s
pi,t,theta=s.symbols('pi t theta')
def reduced(expr,p,n):
    return s.rem(s.rem(s.expand(expr),pi**p-p,pi),t**n,t).expand()
M=s.Matrix([[1-t,0,pi**2*(t-t**2)],[pi,1-t,-3*(1-t)**2],[0,1,-2*(1-t)]])
assert all(reduced(v,3,3)==0 for v in M**3-s.eye(3))
N=s.Matrix([[1-t**2,pi**3*(t**2-t**4)],[pi,-1+t**2]])
assert all(s.rem(s.expand(v),pi**4-2,pi)==0 for v in N**2-(1-t**4)*s.eye(2))
q=2*theta
c=-theta*(theta+1)
d=1+q
a=q-c*t/d
U=c**2/d**2+c*t
F=t**3+2*t+4
T=s.Matrix([[1+a,-t],[U*t,-1-a]])
assert all(s.cancel(v)==0 for v in T**2-(1-c*F)*s.eye(2))
minimal=s.resultant(theta**3+theta+1,t-(theta**2+theta),theta)
assert s.Poly(minimal,t,modulus=2).is_irreducible
assert (s.diff(2*t**3+t+1,t).subs(t,1)%2)==1
print(json.dumps(dict(cubic_cyclic_action_exponent=3,quartic_square='I-t^4 I',lower_coefficient_square='I-c F(t) I',residue_minpoly=str(s.Poly(minimal,t,modulus=2).as_expr()),N=2),indent=2))
