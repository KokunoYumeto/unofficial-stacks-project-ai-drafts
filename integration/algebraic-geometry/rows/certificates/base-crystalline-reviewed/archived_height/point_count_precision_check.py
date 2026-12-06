#!/usr/bin/env python3
"""Exact characteristic-two point-count precision obstruction.

The count enumerates projective representatives and independently checks the
corresponding affine-cone identity. Arithmetic is in F4=F2[t]/(t^2+t+1).
The polynomial and coefficient checks use integer exponent dictionaries.
"""
from itertools import product
from pathlib import Path
import hashlib
import json

def mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 4:
            a ^= 7
    return out

def power(a, n):
    out = 1
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out

def representatives(q):
    for leading in range(5):
        for tail in product(range(q), repeat=4-leading):
            yield (0,)*leading + (1,) + tail

def evaluate(v, fermat):
    x1, x2, x3, y, z = v
    a = power(x1, 3)
    if fermat:
        a ^= power(x2, 3) ^ power(x3, 3)
    return (mul(mul(y, z), a) ^ power(y, 5) ^ power(x1, 5)
            ^ power(x2, 5) ^ power(x3, 5) ^ mul(x1, power(z, 4)))

def integer_polynomial(fermat):
    terms = {
        (3,0,0,1,1): 1,
        (0,0,0,5,0): 1,
        (5,0,0,0,0): 1,
        (0,5,0,0,0): 1,
        (0,0,5,0,0): 1,
        (1,0,0,0,4): -1,
    }
    if fermat:
        terms[(0,3,0,1,1)] = 1
        terms[(0,0,3,1,1)] = 1
    return terms

def coefficient_power(poly, exponent, target):
    acc = {(0,)*len(target): 1}
    for unused in range(exponent):
        new = {}
        for a, ca in acc.items():
            for b, cb in poly.items():
                c = tuple(x+y for x,y in zip(a,b))
                if all(x<=y for x,y in zip(c,target)):
                    new[c] = new.get(c,0)+ca*cb
        acc = new
    return acc.get(tuple(target),0)

def main():
    assert all(mul(a,b)==mul(b,a) for a in range(4) for b in range(4))
    assert all(mul(mul(a,b),c)==mul(a,mul(b,c))
               for a in range(4) for b in range(4) for c in range(4))
    assert all(power(a,4)==a for a in range(4))
    cases=[]
    for name, fermat in [("axis",False),("three_cubes",True)]:
        counts={}
        for q in [2,4]:
            reps=list(representatives(q))
            assert len(reps)==sum(q**i for i in range(5))
            projective=sum(evaluate(v,fermat)==0 for v in reps)
            affine=sum(evaluate(v,fermat)==0
                       for v in product(range(q),repeat=5))
            assert affine==1+(q-1)*projective
            counts[str(q)]={"projective":projective,"affine":affine}
        n1=counts["2"]["projective"]
        n2=counts["4"]["projective"]
        tau1=15-n1
        tau2=85-n2
        assert (tau1*tau1-tau2)%2==0
        e2=(tau1*tau1-tau2)//2
        poly=integer_polynomial(fermat)
        a2=coefficient_power(poly,1,(1,)*5)
        a4=coefficient_power(poly,3,(3,)*5)
        assert a2==0 and a4%2==0
        assert e2%4 == 2*((a4//2)%2)
        cases.append({
            "name":name,"A":"x1^3+x2^3+x3^3" if fermat else "x1^3",
            "counts":counts, "a2":a2, "a4":a4,
            "height":"2" if a4%4==2 else ">=3",
            "tau1":tau1, "tau2":tau2,"e2":e2,
            "N1_mod4":n1%4,"N2_mod4":n2%4,"N2_mod8":n2%8,
        })
    assert cases[0]["counts"]["2"]["projective"]==15
    assert cases[0]["counts"]["4"]["projective"]==85
    assert cases[1]["counts"]["2"]["projective"]==15
    assert cases[1]["counts"]["4"]["projective"]==89
    assert cases[0]["N1_mod4"]==cases[1]["N1_mod4"]
    assert cases[0]["N2_mod4"]==cases[1]["N2_mod4"]
    assert cases[0]["N2_mod8"]!=cases[1]["N2_mod8"]
    certificate={
        "polynomial":"F_A=yzA+y^5+x1^5+x2^5+x3^5-x1*z^4",
        "dimension":3, "characteristic":2,
        "field4":"F2[t]/(t^2+t+1)",
        "smoothness":"Proved in point_count_height2.tex by the gradient argument.",
        "height_source":"Stienstra logarithm plus independently proved height-two criterion.",
        "cases":cases,
        "checks":"Exact exhaustive projective and affine counts; exact integer coefficients; field identities.",
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    out=Path(__file__).with_name("point_count_precision_certificate.json")
    out.write_text(json.dumps(certificate,indent=2)+"\n")
    print(json.dumps(certificate,indent=2))

if __name__=="__main__":
    main()
