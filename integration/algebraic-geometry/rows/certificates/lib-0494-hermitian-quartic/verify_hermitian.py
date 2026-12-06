"""Recompute the Hermitian point counts, all F_9-lines, and Chern numbers."""
from itertools import combinations, product
from math import comb
import json


def count_hermitian_projective_points(p):
    # Norm from F_{p²} to F_p. Enumerate the fivefold additive convolution.
    norms = [1] + [p + 1] * (p-1)
    counts = [1] + [0]*(p-1)
    for _ in range(5):
        counts = [sum(counts[(j-i)%p]*v for i,v in enumerate(norms)) for j in range(p)]
    points, rem = divmod(counts[0]-1, p*p-1)
    assert rem == 0 and points == (p**5+1)*(p**2+1)
    betti=p*(p-1)*(p*p+1)
    assert sum(p**(2*j) for j in range(4))-points == -p**3*betti
    return points


def count_quartic_lines():
    # u²=-1 over F_3; encode a+b*u by a+3*b.
    add=[[((a%3+b%3)%3)+3*((a//3+b//3)%3) for b in range(9)] for a in range(9)]
    def multiply(a,b):
        x,y=a%3,a//3
        z,w=b%3,b//3
        return (x*z-y*w)%3+3*((x*w+y*z)%3)
    conjugate=lambda a: a%3+3*((-(a//3))%3)
    norm=[multiply(conjugate(a),a) for a in range(9)]
    herm=[[multiply(conjugate(a),b) for b in range(9)] for a in range(9)]
    classes=[]; total=0
    for i,j in combinations(range(5),2):
        free=[(k,h) for k,piv in enumerate((i,j)) for h in range(piv+1,5) if h!=j]
        rows=[[0]*5,[0]*5]; rows[0][i]=1; rows[1][j]=1; valid=0
        for vals in product(range(9),repeat=len(free)):
            total+=1
            for (k,h),v in zip(free,vals): rows[k][h]=v
            a,b=rows
            if sum(norm[x] for x in a)%3 or sum(norm[x] for x in b)%3:continue
            val=0
            for x,y in zip(a,b): val=add[val][herm[x][y]]
            if val==0: valid+=1
        classes.append(dict(pivots=[i,j],candidates=9**len(free),lines=valid))
    assert total==((9**5-1)*(9**4-1))//((9**2-1)*(9-1))
    assert sum(c['lines'] for c in classes)==6832
    return total,classes


def surface_numbers():
    # Homogeneous binary forms [coefficient of x^{d-i}y^i] for 0<=i<=d.
    def mul(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): c[i+j]+=x*y
        return c
    def integ(f):
        # degree six on G(2,5), coefficient x^4 y^3 of (x-y)f.
        assert len(f)==7
        return f[3]-f[2]
    roots=[[4,0],[3,1],[1,3],[0,4]]; c4=[1]
    for u in roots:c4=mul(c4,u)
    c1E=[sum(u[k] for u in roots) for k in range(2)]
    c2E=[sum(mul(u,v)[k] for u,v in combinations(roots,2)) for k in range(3)]
    # c1(T_G)=5H; ch2(T_G)=(x²+y²)/2+H².
    c2G=[11,23,11]
    c2S=[a-b+c-d for a,b,c,d in zip(c2G,mul([5,5],c1E),mul(c1E,c1E),c2E)]
    degree=integ(mul(c4,[1,2,1])); c2=integ(mul(c4,c2S))
    Ksquare=9*degree
    assert (degree,Ksquare,c2)==(160,1440,432)
    return dict(plucker_degree=degree,canonical_square=Ksquare,c2=c2,chi=(Ksquare+c2)//12)
if __name__=='__main__':
    planes,cells=count_quartic_lines()
    print(json.dumps(dict(points={p:count_hermitian_projective_points(p) for p in [3,7,11,19,23,31,43,47,59,67,71,79,83]},
                          hermitian_quartic_f9=dict(planes=planes,rref=cells,lines=sum(c['lines'] for c in cells)),
                          surface=surface_numbers()), indent=2))
