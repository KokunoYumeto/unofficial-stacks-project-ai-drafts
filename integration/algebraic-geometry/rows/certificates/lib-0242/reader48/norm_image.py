"""Exact Porteous/Todd and five-node multiplication checks for the norm image."""
from math import factorial,comb
from fractions import Fraction
import sympy as s
def moment(j):
 return sum(Fraction((-1)**k*3**(4-k)*factorial(j)*factorial(k)*comb(13-k,j)*comb(5,k)*3**k,3*factorial(k)) for k in range(5))
q=[moment(j) for j in range(5)];assert q==[27,216,1512,9072,45360]
x,z,t=s.symbols('x z t')
def integ(f):
 poly=s.Poly(f.expand(),x,z)
 return sum(poly.coeff_monomial(x**(4-j)*z**j)*q[j] for j in range(5))
# Degree-four expansion of (1+3 eta)(1+eta)^-4 exp(-theta/(1+eta)).
def c(j):
 return sum((-z)**k/s.factorial(k)*s.binomial(-4-k,j-k)*x**(j-k) for k in range(j+1)) + (0 if not j else 3*x*sum((-z)**k/s.factorial(k)*s.binomial(-4-k,j-k-1)*x**(j-k-1) for k in range(j)))
u,v,w,y=[c(j) for j in range(1,5)]
assert [integ(f) for f in [u**4,u*u*v,v*v,u*w,y]]==[91611,53190,30888,22518,7371]
td=[1,u/2,(u*u+v)/12,u*v/24,(-u**4+4*u*u*v+3*v*v+u*w-y)/720]
assert [integ(z**(4-j)*td[j]) for j in range(5)]==[45360,-27216,8568,-1872,318]
assert integ(u**4-3*u*u*v+v*v+2*u*w-y)==594
pairs=[(0,1),(2,4),(3,8),(5,11),(7,13)]
Q=s.prod((t-i)*(t-j) for i,j in pairs);q0=s.Poly(Q,t)
def f(p, root):
 a,b=p
 return q0.exquo(s.Poly(t-a,t))-q0.exquo(s.Poly(t-b,t))*root
F=[f(p,7)-f(pairs[-1],7) for p in pairs[:-1]]; G=[f(p,11)-f(pairs[-1],11) for p in pairs[:-1]]
L=[a*b for a in F for b in G]
M=s.Matrix([[L[j].nth(i)%19 for j in [*range(11),15]] for i in range(12)])
assert M.det()%19==6
print('Five symmetric-product moments, five Chern numbers, five Todd numbers, virtual c4=594; nodal 12×12 determinant 6 mod 19.')
