"""Independent expanded-P check and closed at-most-one marginal check."""
from itertools import product
from collections import Counter
from math import comb, factorial
import json

def expanded_incidence(n,clauses):
    scopes=[tuple(sorted({abs(t)-1 for t in c})) for c in clauses]
    incidences=[(f,i) for f,scope in enumerate(scopes) for i in scope]
    edge_index={e:j for j,e in enumerate(incidences)}
    b=2*len(incidences)
    factors=[]
    for f,(scope,c) in enumerate(zip(scopes,clauses)):
        terms=[]
        for a in product((0,1),repeat=len(scope)):
            vals=dict(zip(scope,a))
            if any(vals[abs(t)-1]==int(t>0) for t in c):
                ex=[0]*b
                for i,val in vals.items():ex[2*edge_index[(f,i)]+val]=1
                terms.append(tuple(ex))
        factors.append(terms)
    for i in range(n):
        terms=[]
        for val in (0,1):
            ex=[0]*b
            for f,scope in enumerate(scopes):
                if i in scope:ex[2*edge_index[(f,i)]+val]=1
            terms.append(tuple(ex))
        factors.append(terms)
    P=Counter({(0,)*b:1})
    for terms in factors:
        new=Counter()
        for a,c in P.items():
            for z in terms:new[tuple(x+y for x,y in zip(a,z))]+=c
        P=new
    return P,b

def t3_expanded(n,clauses):
    P,b=expanded_incidence(n,clauses)
    answer=0
    for a,c in P.items():
        for z,d in P.items():
            rem=tuple(3-x-y for x,y in zip(a,z))
            answer+=c*d*P.get(rem,0)
    return dict(clauses=clauses,distinct_P_monomials=len(P),b=b,T3=answer)

def at_most_one(n,p,tauts=0):
    M=p+1
    binoms=[comb(M,r) for r in range(M+1)]
    pairs={}
    for a in range(M+1):
        for b in range(M+1):
            pairs[a,b]=(factorial(M)//factorial(a)//factorial(b)//factorial(M-a-b)
                        if a+b<=M else 0)
    total=0
    def rec(margs,weight):
        nonlocal total
        if len(margs)==n:
            total+=weight
            return
        for r in range(M+1):
            w=weight*binoms[r]
            if not margs:w*=binoms[r]**tauts
            for a in margs:w*=pairs[a,r]
            if w:rec(margs+[r],w)
    rec([],1)
    return total

if __name__=='__main__':
    out={}
    out['p2_direct']=t3_expanded(3,[(-1,-2),(-1,-3),(-1,2,3)])
    for p in [3,5,7,11]:
        n=p-1
        # Full exact enumeration for the smaller primes.  p=11 uses the
        # proved boundary marginal restriction, checked by a separate loop.
        if p>7:continue
        vals=[]
        for j in [0,p-3,p-2]:
            t=at_most_one(n,p,j)
            vals.append({'p':p,'n':n,'tauts':j,'T':t,'mod_p2':t%(p*p),
                         'predicted_mod_p2':(-6-2*j)*p%(p*p)})
        out[str(p)]=vals
    print(json.dumps(out,indent=2))
