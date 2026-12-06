"""Two independent graded Euler computations for ample complete intersections."""
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, prod
import json

def comps(c,s):
    if c==1:
        yield (s,)
    else:
        for j in range(s+1):
            for tail in comps(c-1,s-j):yield (j,)+tail

def eulerian(n,k):
    # Standard descent polynomial; degree n-1.
    return sum((-1)**j*comb(n+1,j)*(k+1-j)**n for j in range(k+1))

def compute(g, n):
    c,d=len(n),g-len(n)
    # HRR on a principally polarized ambient space: integral of exp(a theta)=a^g.
    shifts=[(sum(n[j] for j in a),(-1)**len(a)) for s in range(c+1) for a in combinations(range(c),s)]
    chi=[]
    for i in range(d+1):
        tot=0
        for k in range(i+1):
            for alpha in comps(c,k):
                a=sum(x*v for x,v in zip(alpha,n))
                tot+=(-1)**k*comb(g,i-k)*sum(sign*(-a-shift)**g for shift,sign in shifts)
        chi.append(tot)
    # Lu's independent termwise Eulerian-number expansion evaluated on theta^g/g!=1.
    other=[0]*(d+1)
    for beta in comps(c,d):
        exps=tuple(b+1 for b in beta)
        multinomial=factorial(g)//prod(factorial(e) for e in exps)
        weight=multinomial*prod(v**e for v,e in zip(n,exps))
        for u in product(*(range(e) for e in exps)):
            i=sum(u)
            other[i]+=(-1)**(d-i)*weight*prod(eulerian(e,k) for e,k in zip(exps,u))
    assert chi==other,(g,n,chi,other)
    h=[[None]*(d+1) for i in range(d+1)]
    for i in range(d+1):
        for j in range(d+1):
            if i+j<d:h[i][j]=comb(g,i)*comb(g,j)
            if i+j>d:h[i][j]=comb(g,d-i)*comb(g,d-j)
        mid=d-i
        h[i][mid]=(-1)**mid*(chi[i]-sum((-1)**j*x for j,x in enumerate(h[i]) if x is not None))
    assert all(h[i][j]>=0 and h[i][j]==h[j][i]==h[d-i][d-j] for i in range(d+1) for j in range(d+1))
    top=(-1)**d*factorial(g)*prod(n)*sum(prod(v**e for v,e in zip(n,alpha)) for alpha in comps(c,d))
    assert sum((-1)**i*x for i,x in enumerate(chi))==top
    return h

def main():
    rows=[]
    for g in range(2,9):
        for c in range(1,min(g-1,4)+1):
            for n in combinations_with_replacement((1,2,3),c):
                h=compute(g,n);rows.append((g,n,h))
    out=dict(verified=len(rows),ambient_dimensions=[2,8],codimensions=[1,4],degree_multiples=[1,2,3],curve_genus=compute(3,(1,1))[1][0],fourfold_hodge=compute(6,(1,1)))
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__':main()
