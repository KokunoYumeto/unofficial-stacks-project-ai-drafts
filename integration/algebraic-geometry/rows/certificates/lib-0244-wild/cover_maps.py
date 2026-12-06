"""Exact rational identities and finite residue tests for the marked cubic and quartic formulas."""
import json
from pathlib import Path
import sympy as s
l,u,v,X,Y,D,a,b,U,V,W,k=s.symbols('l u v X Y D a b U V W k')
d=l*u*(u-1)-(l-1)*v*(v-1)
Dx=l*(l-1)
F=l*u**3+(1-l)*v**3-1
xx=12*Dx*(u*v-1)/d
yy=-36*Dx*(l*u*(u+1)+(l-1)*v*(v+1))/d
def cleared_mod(expr,eq,var):
    N=s.cancel(expr).as_numer_denom()[0]
    return s.factor(s.prem(N,eq,var))==0
assert cleared_mod(yy**2-xx**3+432*Dx**2,F,v)
x1=a*U**2/V**2;y1=a*U*W/V**3
assert cleared_mod(y1**2-x1**3-a*b*x1,W**2-a*U**4-b*V**4,W)
cubic=s.symbols('x')
def phi(x,y):
    return (x**3+64*D**2)/x**2,y*(x**3-128*D**2)/x**3
def psi(x,y):
    return (x**3-1728*D**2)/(9*x**2),y*(x**3+3456*D**2)/(27*x**3)
A=Y**2-X**3-16*D**2;C=Y**2-X**3+432*D**2
px,py=phi(X,Y);qx,qy=psi(X,Y)
assert cleared_mod(py**2-px**3+432*D**2,A,Y)
assert cleared_mod(qy**2-qx**3-16*D**2,C,Y)
assert cleared_mod(qy-4*D-((Y-36*D)/(3*X))**3,C,Y)
# Explicit chords on the generic affine model check the dual composite including the sign.
slope=3*X**2/(2*Y);x2=slope**2-2*X;y2=slope*(X-x2)-Y
sl=(y2-Y)/(x2-X);x3=sl**2-x2-X;y3=sl*(X-x3)-Y
for comp,var in zip(psi(px,py),(x3,y3)):
    assert cleared_mod(comp-var,A,Y)
p=l;p2=l**2-l;xc=(3*p**2-p2)**2/(4*p**2)-2*p
assert s.factor(xc-(2*l-1)**2/4)==0
vals={}
for name,poly,p in [('g6',3*k*k+96*k+512,5),('g9',k**6+3*k**5+5*k**4+3*k**3+19*k*k+17*k+11,23),('g12',k**8+2*k**7+k**5+3,5)]:
 vals[name]=[int(poly.subs(k,i))%p for i in range(p)]
 assert 0 not in vals[name]
Path(__file__).with_suffix('.json').write_text(json.dumps({'cubic_pointed_map':True,'quartic_map':True,'phi_lands_on_C':True,'psi_lands_on_A':True,'psi_phi_is_tripling_in_both_coordinates':True,'marked_quartic_duplicate_x':True,'division_polynomial_residues':vals},indent=2)+'\n')
