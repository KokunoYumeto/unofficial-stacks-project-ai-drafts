"""Verify the four birational parametrizations and the invariant-family pullback."""
from sympy import symbols, cancel
import json
r,s,t=symbols('r s t')
def zero(q):assert cancel(q)==0
x=(8*r*s-r**2)/(8*r*s**2-1);T=s*x;y=4*T*(T-1)+r*x
zero(y**2-x**3-16*T**2*(T-1)**2);zero((y-4*T*(T-1))/x-r);zero(T/x-s)
x=(r**2-s)/(1-s**2);T=s*x;y=r*x
zero(y**2-x**3+T*(T-1)*x);zero(y/x-r);zero(T/x-s)
j=1728*(s**2-1)/(s**2-r**3);x=j*(j-1728)*r;y=j*(j-1728)**2*s
zero(y**2-x**3+1728*j**2*(j-1728)**3);zero(x/(j*(j-1728))-r);zero(y/(j*(j-1728)**2)-s)
k=r**3/(s**2-r-1);x=k*r;y=k**2*s
zero(y**2-x**3-k**3*x-k**4);zero(x/k-r);zero(y/k**2-s)
q=t**2-t+1;D=t*(t-1);R=(t-2)*(t+1)*(2*t-1);j=256*q**3/D**2;w=64*q*R/D**2
zero(4*q**3-27*D**2-R**2);zero(j-1728-64*R**2/D**2)
zero((-1728*j**2*(j-1728)**3)/w**6+432*D**2)
x=4*D;y=4*D*(2*t-1)
zero(x+64*D**2/x**2-4*q);zero(y*(1-128*D**2/x**3)-4*R)
a2=-(1+t);a4=t;b2=4*a2;b4=2*a4
zero(b2**2-24*b4-16*q);zero(-b2**3+36*b2*b4-32*R)
zero((16*q)**3-(32*R)**2-1728*16*D**2)
print(json.dumps({'birationalSurfaces':4,'inverseCoordinatesPerSurface':2,'legendreIdentities':8}))
