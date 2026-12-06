"""Check signed dual derivatives on explicit alternating tensors and periodic counts."""
from itertools import product
from math import comb
from random import Random
from pathlib import Path
import json
import sympy as sp

def rank_mod_p(mat,p):
    a=[[c % p for c in row] for row in mat]
    rank=0
    for j in range(len(a[0])):
        target=next((i for i in range(rank,len(a)) if a[i][j]),None)
        if target is None:
            continue
        a[rank],a[target]=a[target],a[rank]
        pivot=pow(a[rank][j],-1,p)
        for i in range(rank+1,len(a)):
            factor=a[i][j]*pivot
            a[i]=[(x-factor*y)%p for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank

def signed_derivatives():
    rng=Random(20261206); counts={}
    for p in (2,3,5,7):
        for h in (3,4,5,6):
            seen=set()
            for sample in range(25):
                # b(e_0,e_j)=e_j, hence its left annihilator is e_0^*.
                b=[[[0]*h for _ in range(h)]for _ in range(h)]
                for i in range(h):
                    for j in range(i+1,h):
                        val=[int(k==j) for k in range(h)] if i==0 else [rng.randrange(p) if sample else 0 for k in range(h)]
                        b[i][j]=val
                        b[j][i]=[(-v)%p for v in val]
                ell=[[b[i][j][0] for j in range(h)] for i in range(h)]
                derivative=[]
                for i in range(1,h):
                    # Normalize the first entry of ell(e0+epsilon e_i) to 1.
                    d=[0]+[(-b[i][j][0])%p for j in range(1,h)]
                    assert all((sum(d[k]*b[0][j][k] for k in range(h))+b[i][j][0])%p==0 for j in range(h))
                    derivative.append(d[1:])
                r=rank_mod_p(derivative,p);assert r==rank_mod_p(ell,p) and r%2==0
                seen.add(r)
            counts[f'F{p}, dimension {h}']=sorted(seen)
    return counts

def translation_law():
    counts={}
    for p,q,a in [(2,4,1),(3,9,2),(5,5,2)]:
        # Independent basis check, including all products which use x^q=a.
        checks=0
        for i,j,t in product(range(q),repeat=3):
            carry=int(i+j>=q);lhs=(a**carry*comb((i+j)%q,t))%p
            rhs=0
            for k in range(t+1):
                if i>=k and j>=t-k:
                    rhs+=comb(i,k)*comb(j,t-k)*a**int(i+j-t>=q)
            assert (lhs-rhs)%p==0;checks+=1
        counts[str(q)]=checks
    return counts

if __name__=='__main__':
    x=sp.symbols('x')
    periodic={}
    for f in range(1,9):
        poly=sp.Poly(x**(2**f)-x,x)
        assert poly.gcd(poly.diff()).degree()==0
        periodic[f]=poly.degree()
    # The finite flat nonsplit example over Z has reduced generic fibre and a nonreduced special fibre.
    assert sp.factor((x*x+1),modulus=2)==(x+1)**2
    assert sp.gcd(x*x+1,2*x)==1
    report={'alternating_incidence_ranks':signed_derivatives(),'quadratic_fixed_point_counts':periodic,'divided_translation_leibniz_products':translation_law(),'nonsplit_rank_two_example':'Z[x]/(x²+1), generic derivative coprime, special fibre F₂[x]/((x+1)²)'}
    out=Path(__file__).with_name('verification.json')
    out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(out)
