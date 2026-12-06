"""Exact norm, conjugate-prime, annihilator resultant and odd-character replay."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
import json
import sympy as sp

X = sp.Symbol('X')
DATA = {
251: (
    {503:130,17569:14935,5021:2312,24097:9512,7027:3674,259033:71439,13553:1645,73719703:15974466},
    [('b',[18,-52,-73],4),('b',[8,59,89,100,111],4),('b',[1,-2,-12,-16,-22],68),('b',['0',-1,2,-18,19,41],33),
     ('b',['0',1,2,40,42,122],80),('b',[1,-2,-5,8,-115],26),('b',['0',-1,7,-82,-104,110],69),
     ('c',['0',-3,18,43],42),('c',['0',1,-49,72],52)],
    [(6,259033),(4,7027),(3,24097),(5,5021),(7,17569),(8,73719703),(9,13553)],
    [7,11,348270001,9631365977251,369631114567755437243663626501]),
271: (
    {541:34,4877:1535,1627:1208,5419:4875,2711:243,13009:157,3251:337,36857:17210,3253:515,81299:1900,
     3793:1356,395119:381793,4337:1022,4700767:3411255},
    [('b',[1,-2,-111],108),('b',['-0',1,-4,10],84),('b',['0',1,-6,-33],15),('b',['0',1,-8,-129],73),
     ('b',[1,6,-51],99),('b',['-0',1,-13,-117],17),('b',['-0',1,9,-126],46),('b',['-0',1,-16,-119],67),
     ('b',[1,-14,-39],105),('b',['-0',1,19,127],23),('b',['-0',1,-47,89],43),('c',['0',-3,53],98),
     ('c',['0',-13,36],7),('c',['0',-16,43],134),('c',['0',-29,-95],37)],
    [(15,4700767),(9,36857),(13,395119),(12,5419),(3,81299),(6,3251),(4,4877),(7,13009),(2,1627),
     (10,2711),(14,4337),(8,541)],
    [11,31,37,271,811,1201,1621,15391,21961,7288651,20238391,751928131,666587726641])
}


@lru_cache(None)
def prime_certificate(n):
    """Lucas primality criterion with full recursively verified factorization of n-1."""
    if n==2:return True
    fac={int(k):int(v) for k,v in sp.factorint(n-1).items()}
    assert prod(k**v for k,v in fac.items())==n-1 and all(prime_certificate(k) for k in fac)
    for q in fac:
        assert any(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1 for a in range(2,1000))
    return True


def run(p):
    roots, inputs, pivots, factors=DATA[p]
    n=(p-1)//2
    cyclo=sp.Poly(sum(X**j for j in range(n)),X)
    trunc=sp.Poly(X**n-1,X)
    zero=sp.Poly(0,X);one=sp.Poly(1,X)
    cheb=[sp.Poly(2,X),sp.Poly(X,X)]
    for j in range(2,n+1):cheb.append(cheb[1]*cheb[-1]-cheb[-2])
    fieldpoly=one+sum(cheb[1:],zero)
    b=[one]+cheb[1:]; cumulative=[];s=zero
    for v in b:s+=v;cumulative.append(s)
    powers=[pow(6,j,p) for j in range(n)]
    assert len(set(powers)|{p-a for a in powers})==2*n
    residue_orbits={}
    for q,r in roots.items():
        assert prime_certificate(q) and q%p in (1,p-1) and fieldpoly.eval(r)%q==0
        cheb_q=[2,r]
        for j in range(2,p):cheb_q.append((r*cheb_q[-1]-cheb_q[-2])%q)
        orbit=[cheb_q[j] for j in powers]
        assert len(set(orbit))==n
        residue_orbits[q]=orbit
    rows={}; cert=[]
    for i,(basis,terms,conj_exp) in enumerate(inputs,1):
        family=b if basis=='b' else cumulative
        polynomial=sum(((-1 if str(j).startswith('-') else 1)*family[abs(int(j))] for j in terms),zero)
        norm=abs(int(fieldpoly.resultant(polynomial)))
        row={}
        for q,orbit in residue_orbits.items():
            if norm%q:continue
            # Faster modular Horner from highest coefficient.
            coeff=[int(w%q) for w in polynomial.all_coeffs()]
            def evaluate_mod(t):
                y=0
                for a in coeff:y=(y*t+a)%q
                return y
            pos=[j for j in range(n) if evaluate_mod(orbit[(j+conj_exp)%n])==0]
            if pos:row[q]=pos
        assert prod(q**len(pos) for q,pos in row.items())==norm
        cert.append({'absolute_norm':norm,'conjugate_prime_positions':row})
        rows[i]={q:sp.Poly(sum(X**j for j in pos),X) for q,pos in row.items()}
    for i,q in pivots:
        r=rows.pop(i);[(power,coeff)]=r[q].terms()
        assert abs(coeff)==1
        inv=sp.Poly(coeff*X**((-power[0])%n),X)
        for other in rows.values():
            v=other.pop(q,zero)*inv
            for key,f in r.items():
                if key!=q:other[key]=(other.get(key,zero)-v*f).rem(trunc)
    if p==251:
        polys=[rows[i][503] for i in (1,2)]
    else:
        f1=rows[11][3253]; assert not rows[11].get(3793,zero)
        f2=rows[1][3793]*rows[5][3253]-rows[5][3793]*rows[1][3253]
        polys=[f1,f2.rem(trunc)]
    res=[int(cyclo.resultant(f)) for f in polys]
    assert gcd(*res)==1
    odd=sp.Poly.from_list([2*a-p for a in reversed(powers)],X)
    value=abs(int(sp.Poly(X**n+1,X).resultant(odd)))
    assert value%(2*p)**(n-1)==0
    minus=value//(2*p)**(n-1)
    assert len(set(factors))==len(factors) and all(prime_certificate(q) for q in factors) and prod(factors)==minus
    return dict(relative_class_number=minus,distinct_prime_factors=factors,principal_relations=cert,
                pivot_count=len(pivots),first_annihilator_resultant=res[0], second_resultant_mod_first=res[1]%abs(res[0]),
                gcd_of_annihilator_resultants=1)

if __name__=='__main__':
    print(json.dumps({str(p):run(p) for p in DATA},indent=2))
