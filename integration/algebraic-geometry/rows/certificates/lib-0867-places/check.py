"""Exact independent checks of the fourfold, elliptic and unitary examples."""
import sympy as algebra
from fractions import Fraction
from itertools import product
T,x,y,z=algebra.symbols('T x y z')
f=T**4-T**3-4*T**2+4*T+1
intervals=[(-2,Fraction(-19,10)),(Fraction(-1,4),Fraction(-1,5)),(Fraction(13,10),Fraction(7,5)),(Fraction(9,5),Fraction(19,10))]
assert all(f.subs(T,a)*f.subs(T,b)<0 for a,b in intervals)
assert all(3-2*b>0 for a,b in intervals[:3]) and 3-2*intervals[3][0]<0
print('All four real roots distinctly bracketed; exactly the largest changes the sign of 3-2t.')
a,b=-4,3
c4=16*(a*a-3*b)
delta=16*b*b*(a*a-4*b)
points=[(i,j) for i,j in product(range(7),repeat=2) if (j*j-i*(i*i+a*i+b))%7==0]
assert (c4,delta)==(112,576) and points==[(0,0),(1,0),(3,0)]
assert (4**2-4*7)%5 not in {i*i%5 for i in range(5)}
print('c4, discriminant, F7 affine points, Frobenius discr mod 5:',c4,delta,points,(4**2-4*7)%5)
bar=lambda t:t.xreplace({T:-T})
J=algebra.Matrix([[0,0,1],[0,1,0],[1,0,0]])
w=x+y*T
q=algebra.eye(3);q[0,1]=-bar(w);q[1,2]=w;q[0,2]=-w*bar(w)/2+z*T
inv=J*q.applyfunc(bar).T*J
assert (inv*q-algebra.eye(3)).applyfunc(algebra.expand)==algebra.zeros(3)
B=algebra.Matrix(3,3,algebra.symbols('b0:9'))
adj=(q*B*inv).applyfunc(algebra.expand)
degree=max(algebra.Poly(v,x,y,z).total_degree() for v in adj)
assert degree==4
P=[q.diff(s).subs({x:0,y:0,z:0}) for s in (x,y,z)]
M=[J*d*J for d in P]
br=lambda a,b:a*b-b*a
basis=P+M+[br(P[0],M[0]),br(P[0],M[1])]
assert basis[-2]==algebra.diag(-1,0,1) and basis[-1]==T*algebra.diag(-1,2,-1)
columns=[algebra.Matrix([algebra.expand(v).coeff(T,k) for v in mat for k in (0,1)]) for mat in basis]
coeff=algebra.Matrix.hstack(*columns)
piv=coeff.T.rref()[1];minor=coeff[list(piv),:].det()
assert abs(minor)==1
print('Root transform identity holds, adjoint total degree',degree,'basis rows',piv,'unit minor',minor)
