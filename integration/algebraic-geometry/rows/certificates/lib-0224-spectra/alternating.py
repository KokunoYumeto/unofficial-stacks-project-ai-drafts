"""Reconstruct the small symmetric and alternating characters and their spectra."""
from functools import cache
from math import gcd,lcm,prod
from collections import Counter
import numpy as np
from sympy.functions.combinatorial.numbers import jacobi_symbol

@cache
def partitions(n,cap):
    if not n:return [()]
    return [(j,)+p for j in range(min(n,cap),0,-1) for p in partitions(n-j,j)]

def transpose(p):
    return tuple(sum(a>=j for a in p) for j in range(1,p[0]+1))

@cache
def chi(lam,cycle):
    if not cycle:return int(not lam)
    b=tuple(row+len(lam)-1-i for i,row in enumerate(lam))
    k=cycle[0]
    ans=0
    for i,a in enumerate(b):
        if a<k or a-k in b:continue
        new=sorted((*b[:i],a-k,*b[i+1:]),reverse=True)
        p=tuple(j for h,z in enumerate(new) if (j:=z-len(new)+1+h))
        ans+=(-1)**sum(a-k<z<a for z in b)*chi(p,cycle[1:])
    return ans

@cache
def powers(c):
    o=lcm(*c)
    return tuple(tuple(sorted((v//gcd(v,k) for v in c for _ in range(gcd(v,k))),reverse=True)) for k in range(o))

def split_class(c):
    return len(set(c))==len(c) and all(v%2 for v in c)

def support(values):
    # Frobenius' Fourier projection formula. Multiplicities are integers.
    z=np.fft.fft(values)/len(values)
    m=np.rint(z.real).astype(int)
    assert max(abs(z-m))<1e-5 and min(m)>=0 and sum(m)==round(values[0].real)
    return sum(m)-max(m)

for n in range(8,15):
    p=partitions(n,n);srow=arow=nspec=0
    for lam in p:
        conj=transpose(lam);a=chi(lam,(1,)*n)
        if a==1:continue
        srow+=int(conj!=lam)
        if conj<lam:continue
        ar=2 if conj==lam else 1
        arow+=ar
        dim=a//ar
        standard=dim==n-1 and max(lam[0],conj[0])==n-1
        if not standard:
            assert dim>=14
            if dim<=15:assert n==8 and (4,4) in (lam,conj)
        diag=tuple(2*(v-i)-1 for i,v in enumerate(lam) if v>i)
        for c in p:
            if c==(1,)*n:continue
            vals=np.asarray([chi(lam,t) for t in powers(c)],dtype=complex)
            if conj!=lam:
                h=support(vals)
                if not standard:assert 7*h>=a
                if dim==14:assert 4*h>=a
            even=(n-len(c))%2==0
            if not even:continue
            mult=2 if split_class(c) else 1
            nspec+=mult*ar
            if ar==1:
                if not standard:assert 5*h>=a
            else:
                shift=np.zeros(len(vals),dtype=complex)
                if c==diag:
                    d=prod(c);rad=complex((-1)**((n-len(c))//2)*d)**0.5
                    for k,t in enumerate(powers(c)):
                        if t==c:shift[k]=int(jacobi_symbol(k,d))*rad
                for sign in [-1,1]:
                    h=support((vals+sign*shift)/2)
                    assert 5*h>=dim
                if (n-len(diag))%4==2:assert dim>15
    assert (arow,srow)==[(13,18),(17,26),(23,38),(30,52),(42,72),(54,96),(71,130)][n-8]
    print(n,'alternating rows',arow,'symmetric extension rows',srow,'nonidentity alternating evaluations',nspec)
