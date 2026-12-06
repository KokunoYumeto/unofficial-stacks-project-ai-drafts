#!/usr/bin/env python3
"""Exact rational tests of full Poincare logarithms in additive coordinates.

This is a post-proof author check, not an independent reconstruction. The
input is the finite ghost-resolution definition, including all terms in
the requested total degree. No predicted initial monomial is substituted
for the full kernel. Integer Witt arrows have the stated constant ghosts.
Only Python's standard library is needed.
"""
from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
import argparse
import json


def add(a, b, scale=Q(1)):
    out = a.copy()
    for m, c in b.items():
        out[m] = out.get(m, Q(0)) + scale*c
    return {m:c for m,c in out.items() if c}


def mul(a, b, limit):
    out = {}
    for m,c in a.items():
        for n,d in b.items():
            e = tuple(x+y for x,y in zip(m,n))
            if sum(e) <= limit:
                out[e] = out.get(e, Q(0)) + c*d
    return {m:c for m,c in out.items() if c}


def power(a, n, limit, dim):
    out = {(0,)*dim:Q(1)}
    while n:
        if n & 1:
            out = mul(out,a,limit)
        n //= 2
        if n:
            a = mul(a,a,limit)
    return out


def exponential(a, limit, dim):
    out = {(0,)*dim:Q(1)}
    term = out.copy()
    for n in range(1,limit+1):
        term = {m:c/n for m,c in mul(term,a,limit).items()}
        if not term:
            break
        out = add(out,term)
    return out


def valuation(a,p):
    if not a:
        return None
    a=Q(a); n,d=abs(a.numerator),a.denominator; v=0
    while n%p == 0:
        n//=p; v+=1
    while d%p == 0:
        d//=p; v-=1
    return v


def monomial(dim,i,n):
    m=[0]*dim; m[i]=n
    return {tuple(m):Q(1)}


def vector_add(a,b,scale=Q(1)):
    return [add(x,y,scale) for x,y in zip(a,b)]


def ghost_shift(v,p,units,dual=False):
    h=len(v); out=[{} for _ in v]
    for i,x in enumerate(v):
        c=(Q(1,units[i])*(1 if i==0 else Q(1,p))) if dual else Q(units[i])*(Q(1,p) if i==0 else 1)
        out[(i+1)%h]=add(out[(i+1)%h],x,c)
    return out


def dot(a,b,limit):
    out={}
    for x,y in zip(a,b):
        out=add(out,mul(x,y,limit))
    return out


def full_ghost_data(p,h,limit,units):
    depth=0
    while p**depth<=limit:
        depth+=1
    x=[]; xp=[]
    for n in range(depth):
        v=[{} for _ in range(h)]; v[0]=monomial(h,0,p**n); x.append(v)
        v=[{} for _ in range(h)]
        for i in range(1,h):
            v[i]=monomial(h,i,p**n)
        xp.append(v)
    y=[None]*(depth+1); yp=[None]*(depth+1)
    y[depth]=[{} for _ in range(h)]; yp[depth]=[{} for _ in range(h)]
    for n in range(depth-1,0,-1):
        y[n]=vector_add(ghost_shift(y[n+1],p,units),x[n],Q(-1))
        yp[n]=vector_add(ghost_shift(yp[n+1],p,units,True),xp[n],Q(-1))
    cy=ghost_shift(y[1],p,units)
    cyp=ghost_shift(yp[1],p,units,True)
    l0=add(x[0][0],cy[0],Q(-1))
    lh=[add(xp[0][i],cyp[i],Q(-1)) for i in range(1,h)]
    z=[{} for _ in range(h)]; z[0]=l0
    yp0=[{} for _ in range(h)]; yp0[0]=cyp[0]
    b={}
    for n in range(depth):
        b=add(b,dot(ghost_shift(y[n+1],p,units),xp[n],limit),Q(1,p**n))
    b=add(b,dot(z,yp0,limit),Q(-1))
    return l0,lh,b


def substitute(a,series,limit,dim):
    out={}; cache={}
    for m,c in a.items():
        term={(0,)*dim:c}
        for i,n in enumerate(m):
            if not n:
                continue
            key=(i,n)
            if key not in cache:
                cache[key]=power(series[i],n,limit,dim)
            term=mul(term,cache[key],limit)
            if not term:
                break
        out=add(out,term)
    return out


def invert_logarithms(l0,lh,h,j,limit):
    logs=[l0]+lh
    nonlinear=[add(l,monomial(h,i,1),Q(-1)) for i,l in enumerate(logs)]
    target=[{} for _ in range(h)]
    target[0]=monomial(2,0,1); target[j]=monomial(2,1,1)
    current=[a.copy() for a in target]
    for _ in range(limit+1):
        new=[add(target[i],substitute(nonlinear[i],current,limit,2),Q(-1)) for i in range(h)]
        if new==current:
            break
        current=new
    else:
        raise AssertionError('formal inverse iteration did not stabilize')
    for i,l in enumerate(logs):
        assert substitute(l,current,limit,2)==target[i]
    return current


def harmonic_value(f,a,b,g=None):
    g=f if g is None else g
    # Direct application of all binomial summands and their four factorials.
    total=Q(0)
    for i in range(min(a,b)+1):
        term=(-1)**i*comb(a,i)*comb(b,i)
        term*=factorial(a-i)*factorial(b-i)*factorial(i)**2
        total+=term*f.get((a-i,b-i),Q(0))*g.get((i,i),Q(0))
    return total


def digits(n,p):
    s=0
    while n:
        s+=n%p; n//=p
    return s


def run_case(p,h,j,limit,units,lam):
    l0,lh,b=full_ghost_data(p,h,limit,units)
    inverse=invert_logarithms(l0,lh,h,j,limit)
    beta=substitute(b,inverse,limit,2)
    f=exponential({m:lam*c for m,c in beta.items()},limit,2)
    k=h-j; n_power=p**k; rows=[]
    r=0
    while (n_power+1)*p**r<=limit:
        a=p**r; d=p**(k+r); n=a+d
        ordinary=sum((c for (x,y),c in f.items() if x+y==n),Q(0))
        value=harmonic_value(f,a,d)
        expected=(p**r-1)//(p-1)
        assert valuation(ordinary,p)==-(p**(k+r)-1)//(p-1),(p,h,j,r,'ordinary',valuation(ordinary,p))
        assert valuation(factorial(n)*ordinary,p)==expected
        assert valuation(value,p)==expected,(p,h,j,r,'harmonic',valuation(value,p))
        rows.append({'r':r,'ordinary_degree':n,'harmonic_order':[a,d],
                     'ordinary_coefficient':str(ordinary),'harmonic_value':str(value),
                     'derivative_valuation':expected})
        r+=1
    # Independent diagonal-product extraction must agree with direct operator.
    diagonal={(i,i):(-1)**i*c for (i,jj),c in f.items() if i==jj}
    product=mul(f,diagonal,limit)
    checked=0; nonzero=0
    for n in range(limit+1):
        for a in range(n+1):
            d=n-a; v=harmonic_value(f,a,d)
            assert v==factorial(a)*factorial(d)*product.get((a,d),Q(0))
            if v:
                lower=Q(n,(p-1)*(n_power+1))-Q(digits(a,p)+digits(d,p),p-1)
                assert valuation(v,p)>=lower
                nonzero+=1
            checked+=1
    # An arbitrary rational balanced quadratic is invisible to the harmonic test.
    q=exponential({(1,1):Q(1,p)},limit,2)
    fq=mul(f,q,limit)
    gauge_checks=0
    for n in range(min(limit,14)+1):
        for a in range(n+1):
            d=n-a
            assert harmonic_value(fq,a,d)==harmonic_value(f,a,d)
            gauge_checks+=1
    # False control: using a quadratic in only the first column is not invariant.
    assert harmonic_value(fq,1,1,f)!=harmonic_value(f,1,1)
    return {'p':p,'h':h,'j':j,'degree_limit':limit,'integer_witt_arrows':units,
            'lambda':lam,'full_beta_terms':len(beta),'full_exponential_terms':len(f),
            'exact_witnesses':rows,'all_order_checks':checked,'nonzero_values':nonzero,
            'balanced_quadratic_checks':gauge_checks,
            'false_unbalanced_quadratic_rejected':True}


def main():
    cases=[]
    specifications=[(3,3,1,30),(3,3,2,36),(5,3,2,30),(3,4,3,12)]
    for p,h,j,limit in specifications:
        cases.append(run_case(p,h,j,limit,[1]*h,1))
        units=[1]*h; units[0]=p+1; units[-1]=p+1
        cases.append(run_case(p,h,j,limit,units,p+1))
    # Check summed harmonicity by actual differentiation in four variables.
    harmonicity=0; false_separate=0
    for a in range(1,8):
        for b in range(1,8):
            p={(a-i,b-i,i,i):Q((-1)**i*comb(a,i)*comb(b,i)) for i in range(min(a,b)+1)}
            columns=[]
            for x,y in [(0,1),(2,3)]:
                d={}
                for m,c in p.items():
                    if m[x] and m[y]:
                        n=list(m); n[x]-=1; n[y]-=1
                        d[tuple(n)]=d.get(tuple(n),Q(0))+c*m[x]*m[y]
                columns.append(d)
            assert not add(columns[0],columns[1]); harmonicity+=1
            assert columns[0] and columns[1]; false_separate+=1
    result={'method':'full finite ghost logarithms, exact formal inversion and rational exponential; author post-proof check',
            'cases':cases,'case_count':len(cases),
            'exact_witness_count':sum(len(c['exact_witnesses']) for c in cases),
            'all_order_checks':sum(c['all_order_checks'] for c in cases),
            'balanced_quadratic_checks':sum(c['balanced_quadratic_checks'] for c in cases),
            'summed_harmonicity_checks':harmonicity,'false_separate_column_claims_rejected':false_separate,
            'limitations':'Finite degree tests over rational constant-ghost unit arrows. They do not prove infinite radii, arbitrary Witt-arrow theorems, or any global realization.'}
    parser=argparse.ArgumentParser();parser.add_argument('--output',required=True);args=parser.parse_args()
    Path(args.output).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:result[k] for k in ['case_count','exact_witness_count','all_order_checks','balanced_quadratic_checks','summed_harmonicity_checks','false_separate_column_claims_rejected']}))


if __name__=='__main__':
    main()
