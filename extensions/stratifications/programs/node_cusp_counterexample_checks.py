#!/usr/bin/env python3
"""Fresh checks of nodal Frobenius splitting, cusp non-purity, and q^2 tests.

Exact command from final ZIP root:
  python3 programs/node_cusp_counterexample_checks.py

Finite ranges are stated in the JSON. The accompanying review gives proofs
for all primes and all monomials; a bounded enumeration is not a substitute.
"""
import json
from collections import defaultdict

# Basis of R[x,y]/(xy): (branch, exponent), where ('1',0) is the unit.
unit=('1',0)
def mon(branch,n): return unit if n==0 else (branch,n)
def multiply(a,b):
    if a==unit: return b
    if b==unit: return a
    if a[0]!=b[0]: return None
    return (a[0],a[1]+b[1])
def frobenius(a,p): return unit if a==unit else (a[0],p*a[1])
def retract(a,p):
    if a is None: return None
    if a==unit: return unit
    return (a[0],a[1]//p) if a[1]%p==0 else None

def multiply_with_zero(a,b):
    return None if a is None or b is None else multiply(a,b)

class SquareZeroPolynomialQuotient:
    """Sparse exact arithmetic over F_p[t,e]/(e^2,t^N e), modulo q(z)^h.

    The h values tested are 2 and p. The defining polynomial is computed
    by actual polynomial multiplication, not replaced by a guessed formula.
    """
    def __init__(self,p,N,h):
        self.p,self.N,self.h=p,N,h
        self.degree=p*h
        f={(0,p):1,(1,1):-1} # coefficient indexed by t-degree,z-degree
        relation={(0,0):1}
        for _ in range(h):
            out=defaultdict(int)
            for (a,c),v in relation.items():
                for (d,fz),w in f.items(): out[a+d,c+fz]+=v*w
            relation={k:v%p for k,v in out.items() if v%p}
        assert relation[(0,self.degree)]==1
        del relation[(0,self.degree)]
        self.lower=relation
    def normal(self,data):
        pending=defaultdict(int,data)
        out=defaultdict(int)
        while pending:
            (a,b,c),v=pending.popitem()
            v%=self.p
            if not v or b>=2 or (b and a>=self.N): continue
            if c>=self.degree:
                for (dt,dz),w in self.lower.items():
                    pending[a+dt,b,c-self.degree+dz]-=v*w
            else:
                out[a,b,c]+=v
        return {k:v%self.p for k,v in out.items() if v%self.p}
    def mon(self,a=0,b=0,c=0,v=1): return self.normal({(a,b,c):v})
    def add(self,*items):
        out=defaultdict(int)
        for data in items:
            for k,v in data.items():out[k]+=v
        return self.normal(out)
    def neg(self,data):return self.normal({k:-v for k,v in data.items()})
    def mul(self,x,y):
        out=defaultdict(int)
        for (a,b,c),v in x.items():
            for (d,e,f),w in y.items():out[a+d,b+e,c+f]+=v*w
        return self.normal(out)
    def power(self,x,n):
        out=self.mon()
        while n:
            if n&1:out=self.mul(out,x)
            n//=2
            if n:x=self.mul(x,x)
        return out

primes=[2,3,5,7,11]
node=[]
cusp=[]
comparison=[]
for p in primes:
    source=[unit]+[(branch,n) for branch in ('x','y') for n in range(1,13)]
    target=[unit]+[(branch,n) for branch in ('x','y') for n in range(1,3*p+4)]
    for a in source:
        assert retract(frobenius(a,p),p)==a
        for b in target:
            left=retract(multiply(frobenius(a,p),b),p)
            right=multiply_with_zero(a,retract(b,p))
            assert left==right,(p,a,b,left,right)
    node.append({'p':p,'source_exponents':12,'target_exponents':3*p+3,
                 'linearity_cases':len(source)*len(target),'left_inverse_cases':len(source),
                 'status':'PASS'})
    # Enumerate the cusp semigroup independently as sums of 2 and 3.
    cutoff=5*p+10
    S={2*a+3*b for a in range(cutoff//2+1) for b in range(cutoff//3+1)
       if 2*a+3*b<=cutoff}
    assert S=={0}|set(range(2,cutoff+1))
    assert 3 in S and 3 not in {2+s for s in S}
    assert p in S and 3*p in {2*p+s for s in S}
    a,b=(1,0) if p==2 else ((p-3)//2,1)
    assert 2*a+3*b==p
    cusp.append({'p':p,'semigroup_cutoff':cutoff,
                 't3_not_in_t2_ideal':True,'t3p_in_t2p_ideal':True,
                 'cofactor_t_to_p_as_t2_t3_powers':[a,b],'status':'PASS'})
    depth=3
    sums=[0]
    for n in range(depth):sums.append(sums[-1]+p**n)
    N=sums[-1]
    normal_forms=[]
    for h in sorted(set([2,p])):
        Q=SquareZeroPolynomialQuotient(p,N,h)
        one,t,z=Q.mon(),Q.mon(a=1),Q.mon(c=1)
        q=Q.add(Q.power(z,p),Q.neg(Q.mul(t,z)))
        assert Q.power(q,h)=={}
        assert Q.power(q,p)=={}
        es=[Q.mon(a=N-s,b=1) for s in sums]
        ss=[Q.mul(es[n],Q.power(z,p**n)) for n in range(1,depth+1)]
        assert ss[0] and all(s==ss[0] for s in ss)
        assert Q.mul(ss[0],ss[0])=={}
        assert Q.mul(Q.add(one,ss[0]),Q.add(one,Q.neg(ss[0])))==one
        zz=Q.add(z,Q.mul(q,Q.add(one,t,z)))
        assert Q.power(zz,p)==Q.power(z,p)
        normal_forms.append({'h':h,'free_rank':p*h,
                             'sigma':[[list(k),v] for k,v in sorted(ss[0].items())]})
    # Both quotient maps send the same monomial to the same nonzero basis vector.
    assert all(r['sigma']==normal_forms[0]['sigma'] for r in normal_forms)
    comparison.append({'p':p,'finite_chain_depth':depth,'models':normal_forms,
                       'q2_equals_qp':p==2,'status':'PASS'})
print(json.dumps({'status':'PASS',
  'scope':'bounded exact algebra checks; universal claims proved in review',
  'node':node,'cusp':cusp,'q_squared_and_q_to_p':comparison},indent=2))
