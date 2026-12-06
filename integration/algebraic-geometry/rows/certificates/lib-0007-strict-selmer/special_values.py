"""Enumerate exact Bernoulli sums for the finite dyadic-character tests."""
from fractions import Fraction
from math import gcd
import json
from sympy import Poly,Symbol

X=Symbol('b')

def numerator(c, parity, eisenstein):
    m=2**c; n=m//4; d=max(1,n//2); f=m*(3 if eisenstein else 1)
    index={}
    for t in range(n):
        z=pow(5,t,m);index[z]=(t,1);index[-z%m]=(t,parity)
    a=[0]*d
    for u in range(1,f+1):
        if gcd(u,f)!=1:continue
        t,s=index[u%m];k=1 if not eisenstein or u%3==1 else -1
        a[t%d]-=u*s*k*((-1)**(t//d) if n>1 else 1)
    return [Fraction(y,f) for y in a]

def poly(coeff):return sum(a*X**i for i,a in enumerate(coeff))

items=[(2,-1,False,'1/2'),(3,1,True,'2'),(4,1,True,'-2*b'),(4,-1,False,'b + 1'),(5,-1,False,'1 + b - b**2 - b**3'),(5,1,True,'2 + 2*b**2 - 2*b**3')]
for c,p,e,want in items:
    found=Poly(poly(numerator(c,p,e)),X);expected=Poly(want,X)
    assert found==expected,(c,p,e,found,expected)
    print(json.dumps({'conductor_two_exponent':c,'parity':p,'twist_minus_three':e,'value':str(found.as_expr())}))
for ell in (3,5,7,11,13):
    rows=[]
    for c in range(3,11):
        a=numerator(c,1,True);N=2**(c-3)
        d=Poly(poly(a),X,modulus=ell).gcd(Poly(X**N+1,X,modulus=ell)).degree()
        rows.append([c,int(d)])
    assert [r for r in rows if r[1]]==([[5,2]] if ell==3 else [])
    print(json.dumps({'ell':ell,'conductor_exponent_and_primitive_zero_degree':rows}))
