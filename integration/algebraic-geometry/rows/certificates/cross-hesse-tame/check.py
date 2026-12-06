"""Replay polynomial identities over Q(zeta)[t] and finite tame-level thresholds."""
from fractions import Fraction
from math import gcd
from collections import Counter
import json
import sympy as S

def solve():
    t,x,z,w,Z=S.symbols("t x z w Z")
    a=-27*t*(t**3+8); b=54*(t**6-20*t**3-8)
    def rem(q): return S.rem(S.expand(q),z*z+z+1,z).expand()
    eps=(1,z,z**2)
    pts=[(-9*t*t,12*(1+2*z)*(t**3-1))]+[(3*t*t+12*v*t+12*v*v,36*(v*t*t+v*v*t+1)) for v in eps]
    for X,Y in pts: assert rem(Y**2-X**3-a*X-b)==0
    assert rem(3*x**4+6*a*x**2+12*b*x-a**2-3*S.prod(x-X for X,_ in pts))==0
    assert S.expand(-16*(4*a**3+27*b*b)-2**12*3**9*(t**3-1)**3)==0
    cubic=lambda h:(h**3+a*h+b).subs(t,w+1).expand()
    assert (cubic(3*(w*w+Z))/27-(Z**3+3*w*w*Z**2-(12*w**3+18*w**2+36*w+27)*Z+12*w**4-36*w**3-117*w**2-108*w-54)).expand()==0
    coeffs=[cubic(Z+3*(w+3)**2).coeff(Z,j) for j in range(3)]
    assert [S.expand(a-b) for a,b in zip(coeffs,[1296*(w*w+3*w+3)**2,216*(w**3+6*w**2+12*w+9),9*(w+3)**2])]==[0]*3
    cases=realized=0
    for p in [3,5,7,11,13,17,19,23,29,31]:
        for m in [2,3,4,6]:
            if (p+1)%m: continue
            for n in range(1,5):
                qset=set(range(1,801))
                for s0 in range(2*n+2):
                    for r0 in range(n):
                        q0=(p+1)*p**(2*n+r0-2)//m
                        x0=q0//p**s0
                        qset.update(v*p**s0 for v in [x0-1,x0,x0+1,x0+2] if v>0)
                for q in qset:
                    cases+=1
                    e=q*(p-1);v=q;s=0
                    while v%p==0:s+=1;v//=p
                    admissible=s>=n-1 and m*e>=(p*p-1)*p**max(2*n-2,4*n-4-s)
                    choices=[r for r in range(n) if q%p**(2*n-r-2)==0 and m*q>=(p+1)*p**(2*n+r-2)]
                    assert bool(choices)==admissible
                    if not admissible:continue
                    realized+=1;r=max(choices);A=m*q//p**(2*n-r-2)-p**(2*r+1)
                    assert A>=p**(2*r) and (r==n-1 or A<p**(2*r+2)) and A%m==1
                    exact=(p-1)*p**(n-1)*(A+p**n+sum((p-1)*p**(n-j-1)*min(A,p**(2*j)) for j in range(1,n)))
                    assert exact==m*e
    return dict(Hesse_point_pairs=4,division_polynomial=1,discriminant=1,alternative_translations=2,tame_parameter_tests=cases,realized_weight_tests=realized)
if __name__=="__main__":print(json.dumps(solve(),sort_keys=True))
