"""Recheck the 15-row order obstruction of native_fixed_order.tex with interval arithmetic."""
from functools import cache
from fractions import Fraction as Q
from mpmath import iv
iv.dps=35
rows=(1,30,31,33,39,57,32,45,76,90,72,82,86,96,119)
def real(p):
    return iv.mpf(p.numerator)/p.denominator
@cache
def entropy(p):
    if not p or p==1:return iv.mpf(0)
    a=real(p); return -a*iv.ln(a)-(1-a)*iv.ln(1-a)
@cache
def tangent(t):
    a=real(t);return entropy(t),iv.ln((1-a)/a)
def permute(order): return tuple(sorted(sum(((a>>(bit-1))&1)<<i for i,bit in enumerate(order)) for a in rows))
@cache
def split(a): return tuple(x>>1 for x in a if not x%2),tuple(x>>1 for x in a if x%2)
@cache
def bound(a,b,k):
    if not a or not b:return 0
    if not k:return 1
    a0,a1=split(a);b0,b1=split(b)
    return bound(a0,b0,k-1)+max(bound(a0,b1,k-1),bound(a1,b0,k-1),bound(a1,b1,k-1))
@cache
def score(a,b,k,greedy):
    if not a or not b or not k or len(a)==len(b)==1:return iv.mpf(0)
    a0,a1=split(a);b0,b1=split(b); p=Q(len(a1),len(a));r=Q(len(b1),len(b))
    if a==b and not greedy:
        if not a0: return score(a1,a1,k-1,False)
        if not a1: return score(a0,a0,k-1,False)
        if score(a0,a0,k-1,False)==0 and score(a1,a1,k-1,False)==0:
            if bound(a0,a1,k-1)<=len(a1) or score(a0,a1,k-1,False).b < (iv.ln(real(Q(len(a1),len(a0))))/2).a:
                return iv.mpf(0)
    v=[score(a0,b0,k-1,greedy),score(a1,b0,k-1,greedy),score(a0,b1,k-1,greedy),score(a1,b1,k-1,greedy)]
    l=max(p,r); h=min(p+r,Q(1))
    def continuation(s):
        return (sum(real(w)*u for u,w in zip(v,(1-s,s-r,s-p,p+r-s))) - (entropy(p)+entropy(r))/2)
    if greedy:
        s=max(l,min(h,Q(1,2)));return entropy(s)+continuation(s)
    # Each tangent majorizes entropy on the whole interval. The remaining term
    # is affine in s, so its maximum is at one of the two rational endpoints.
    el=continuation(l);eh=continuation(h);ubs=[]
    for j in range(1,256):
        t=Q(j,256); ht,dt=tangent(t)
        ubs.append(max((ht+dt*real(l-t)+el).b,(ht+dt*real(h-t)+eh).b))
    return min(ubs)
print('coordinate counts:',[sum(bool(a&(1<<i)) for a in rows) for i in range(7)])
assert 77 not in rows and all(a in rows for a in (1,76))
a=permute([1,2,3,4,5,6,7]);v=score(a,a,7,False)
print('first order maximum:',v);assert v==0
a=permute([1,2,3,5,6,4,7]);v=score(a,a,7,True)
print('second order greedy interval:',v)
assert v.a>real(Q(3,50)).b
