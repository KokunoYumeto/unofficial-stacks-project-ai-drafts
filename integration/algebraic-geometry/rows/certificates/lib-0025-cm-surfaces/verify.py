"""CM discriminants through class number two, using Watkins's 9+18 fundamental fields."""
import json
from math import gcd, isqrt
from mpmath import iv
from sympy import factorint, kronecker_symbol

fundamental={1:[3,4,7,8,11,19,43,67,163],2:[15,20,24,35,40,51,52,88,91,115,123,148,187,232,235,267,403,427]}
classes={1:[],2:[]}
for h,ds in fundamental.items():
    for d in ds:
        for f in range(1,73):
            z=h*f
            for q in factorint(f):
                z=z//q*(q-int(kronecker_symbol(-d,q)))
            if f>1 and d in [3,4]:z//=3 if d==3 else 2
            if z not in classes:continue
            D=f*f*d
            forms=[]
            for a in range(1,isqrt(D//3)+1):
                for b in range(-a,a+1):
                    c,rem=divmod(b*b+D,4*a)
                    if rem or c<a or (b<0 and (abs(b)==a or a==c)) or gcd(gcd(a,b),c)!=1:continue
                    forms.append([a,b,c])
            assert len(forms)==z
            classes[z].append(D)
for group in classes.values():group.sort()
assert list(map(len,classes.values()))==[13,29]
iv.dps=45
t=56*iv.log(10); lhs=iv.exp(t/4)
rhs=51840*(241*512*iv.exp(4))*(3*t/2+6+iv.log(2*iv.pi))
assert lhs>rhs and 1/4-(3/2)/(3*t/2+6+iv.log(2*iv.pi))>0
print(json.dumps({'absolute_order_discriminants':classes,'unordered_rational_pairs':13*14//2,
                  'conjugate_pairs':29,'endpoint_margin':str(lhs-rhs),
                  'scope':'The exhaustive list of fundamental fields is the stated external input. All conductor and reduced-form checks are integral.'},indent=2))
