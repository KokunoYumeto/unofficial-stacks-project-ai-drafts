#!/usr/bin/env python3
"""Independent exact coefficient check by expanding the whole incidence P.

This deliberately does not use the marginal-count dynamic program. Python 3
standard library only. It enumerates local terms, multiplies P, and takes the
coefficient of Z**(p+1) by a truncated convolution and a complement lookup.
"""
from collections import Counter
from itertools import product
from math import factorial
from pathlib import Path
import json,time

def sat_count(n,clauses):
    return sum(all(any(bool(a[abs(l)-1]) == (l>0) for l in c) for c in clauses)
               for a in product((0,1),repeat=n))

def mul(A,B,bound):
    out=Counter()
    for a,ca in A.items():
        for b,cb in B.items():
            v=tuple(x+y for x,y in zip(a,b))
            if max(v,default=0)<=bound:out[v]+=ca*cb
    return out

def incidence(n,clauses):
    clauses=list(clauses)
    used={abs(l) for c in clauses for l in c}
    clauses.extend([(i,-i) for i in range(1,n+1) if i not in used])
    scopes=[sorted({abs(l) for l in c}) for c in clauses]
    inc=[(f,i) for f,scope in enumerate(scopes) for i in scope]
    pos={e:j for j,e in enumerate(inc)};d=2*len(inc)
    factors=[]
    for f,(cl,scope) in enumerate(zip(clauses,scopes)):
        C=Counter()
        for bits in product((0,1),repeat=len(scope)):
            a=dict(zip(scope,bits))
            if not any(bool(a[abs(l)])==(l>0) for l in cl):continue
            e=[0]*d
            for i in scope:e[2*pos[f,i]+a[i]]=1
            C[tuple(e)]+=1
        factors.append(C)
    for i in range(1,n+1):
        C=Counter()
        for b in (0,1):
            e=[0]*d
            for f,scope in enumerate(scopes):
                if i in scope:e[2*pos[f,i]+b]=1
            C[tuple(e)]+=1
        factors.append(C)
    P=Counter({(0,)*d:1})
    for C in factors:P=mul(P,C,2)
    return P,d,clauses

def check(name,n,clauses,p):
    start=time.monotonic();P,d,normalized=incidence(n,clauses)
    S=sat_count(n,clauses);assert P.get((1,)*d,0)==S
    M=p+1
    def power(k):
        A=Counter({(0,)*d:1})
        for _ in range(k):A=mul(A,P,M)
        return A
    A=power(M//2);B=A if M%2==0 else mul(A,P,M)
    T=sum(ca*B.get(tuple(M-x for x in a),0) for a,ca in A.items())
    assert (T-S*S)%p==0
    unit=(-1)**M*factorial(p*p-1)//factorial(M)**(p-1)
    return {'name':name,'p':p,'declared_variables':n,'clauses':clauses,
            'normalized_clauses':normalized,'incidence_count':d//2,
            'expanded_P_terms':len(P),'S':S,'T_p_plus_1':T,
            'T_mod_p_squared':T%(p*p),'nonfixed_orbits':(T-S*S)//p,
            'orbit_mod_p':((T-S*S)//p)%p,
            'tag_unit_mod_p':unit%p,
            'a_p_squared_mod_p_squared':(unit*T)%(p*p),
            'half_power_terms':len(A),'other_half_terms':len(B),
            'elapsed_seconds':time.monotonic()-start}

if __name__=='__main__':
    cases=[
        ('p2_redundant',3,[(-1,-2),(-1,-3),(-1,2,3)],2),
        ('p2_simple',3,[(-1,)],2),
        ('p2_same_incidence',3,[(-1,)]+[(2,-2)]*5+[(3,-3)],2),
        ('p3_simple',3,[(-1,),(-2,-3)],3),
        ('p3_redundant',3,[(-1,),(-2,-3),(-1,-2)],3),
        ('p5_first',3,[(-1,-2),(-1,-3)],5),
        ('p5_second',3,[(-1,-2),(-1,2,-3)],5),
    ]
    out=[]
    for args in cases:
        result=check(*args);out.append(result);print(json.dumps(result),flush=True)
        Path(__file__).with_name('independent_replica_coefficients.json').write_text(json.dumps(out,indent=2)+'\n')
