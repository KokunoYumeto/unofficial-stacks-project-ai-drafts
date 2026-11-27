#!/usr/bin/env python3
"""Fresh finite-prefix checks for the statement-only counterexample re-proof.

The universal proof is in reviews/independent_counterexamples.md.  This program
uses finite square-zero coefficient models to check algebra, not to replace the
infinite module M=F_p[t,t^{-1}]/F_p[t]. No supplied computations were read.

Exact command (from final ZIP root):
  python3 programs/independent_counterexample_checks.py
"""
from math import comb
import json

class Quotient:
    # R_N[z]/(z^degree-t^weight*z^low),
    # R_N=F_p[t,e]/(e^2,t^N e); monomials t^a e^b z^c.
    def __init__(self,p,N,degree,weight,low):
        self.p,self.N,self.degree,self.weight,self.low=p,N,degree,weight,low
    def normal(self,data):
        out={}
        for (a,b,c),v in data.items():
            if b>=2: continue
            while c>=self.degree:
                c-=self.degree-self.low
                a+=self.weight
            if b and a>=self.N: continue
            key=(a,b,c)
            out[key]=(out.get(key,0)+v)%self.p
            if not out[key]: del out[key]
        return out
    def mon(self,a=0,b=0,c=0,v=1): return self.normal({(a,b,c):v})
    def add(self,*args):
        out={}
        for data in args:
            for key,v in data.items(): out[key]=out.get(key,0)+v
        return self.normal(out)
    def neg(self,data): return self.normal({k:-v for k,v in data.items()})
    def mul(self,x,y):
        out={}
        for (a,b,c),u in x.items():
            for (d,e,f),v in y.items():
                key=(a+d,b+e,c+f)
                out[key]=out.get(key,0)+u*v
        return self.normal(out)
    def power(self,x,n):
        out=self.mon()
        while n:
            if n&1: out=self.mul(out,x)
            n//=2
            if n: x=self.mul(x,x)
        return out

results=[]
for p in [2,3,5,7,11]:
    depth=4
    sums=[0]
    for n in range(depth): sums.append(sums[-1]+p**n)
    N=sums[-1]
    Q=Quotient(p,N,p*p,p,p)
    one,t,z=Q.mon(),Q.mon(a=1),Q.mon(c=1)
    q=Q.add(Q.power(z,p),Q.neg(Q.mul(t,z)))
    assert Q.power(q,p)=={},'thickening relation'
    es=[Q.mon(a=N-s,b=1) for s in sums]
    assert es[0]=={}
    for n in range(depth):
        assert Q.mul(Q.mon(a=p**n),es[n+1])==es[n]
    sigmas=[Q.mul(es[n],Q.power(z,p**n)) for n in range(1,depth+1)]
    assert sigmas[0], 'nonzero section'
    assert all(x==sigmas[0] for x in sigmas), 'eventual compatibility'
    sigma=sigmas[0]
    assert Q.mul(sigma,sigma)=={}
    assert Q.mul(Q.add(one,sigma),Q.add(one,Q.neg(sigma)))==one
    w=Q.add(one,t,z,Q.power(z,2))
    alternate=Q.add(z,Q.mul(q,w))
    assert Q.power(alternate,p)==Q.power(z,p), 'lift independence'
    B=Quotient(p,N,p,1,1)
    assert B.normal(sigma)=={}, 'restriction is zero'
    assert all(comb(p,j)%p==0 for j in range(1,p)), 'Frobenius coefficients'
    results.append({'p':p,'depth':depth,'s_n':sums,'N':N,
                    'test_free_rank':p*p,
                    'nonzero_section_normal_form':[[list(k),v] for k,v in sigma.items()],
                    'checks':['Frobenius binomial identity','square-zero coefficients',
                              'coefficient recurrence','nilpotent test relation',
                              'eventual compatibility','lift independence',
                              'nonzero test value','zero restriction','unit inverse']})
print(json.dumps({'status':'PASS','scope':'finite-prefix computational checks; all-prime proof is algebraic',
                  'cases':results},indent=2))
