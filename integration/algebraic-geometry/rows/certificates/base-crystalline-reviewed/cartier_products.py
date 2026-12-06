"""Reconstruct Cartier pairings from the two elliptic equations. Integers represent polynomials in F2[c]."""
from itertools import product
from functools import reduce
from operator import xor
import json
Z=(0,0);X=(1,0);Y=(0,1);X2=(2,0);XY=(1,1);X3=(3,0)
A=[Z,X,X2,X3,Y,XY];B=[Z,X,Y];D=[Z,X,Y,X2,XY,X3]
def mul(a,b):
    o=0
    while b:
        if b&1:o^=a
        b>>=1;a<<=1
    return o
def rem(a,b):
    assert b
    q=0
    while a and a.bit_length()>=b.bit_length():
        k=a.bit_length()-b.bit_length();a^=b<<k;q^=1<<k
    return q,a
def gcd(a,b):
    while b:a,b=b,rem(a,b)[1]
    return a
def pair(o,x,y,specialize):
    a,b=x[0]+y[0],x[1]+y[1]; terms=[(a,b//2,1)] if b%2==0 else ([(a+2,0,1),(a-1,1,1),(a-1,0,1 if specialize else 2)] if o else [(a,1,1),(a+3,0,1)])
    out={}
    for k,n,c in terms:
        if k%2==(not o):
            t=(k//2,n);out[t]=out.get(t,0)^c
    return {v:k for v,k in out.items() if k}
def table(o1,b1,b2,section,specialize=True):
    basis=list(product(b1,b2));N=len(basis);T=[[0]*N for _ in basis]
    for i,(a,b) in enumerate(basis):
        for k,(u,v) in enumerate(basis):
            if not (section>>k&1):continue
            for x,c in pair(o1,a,u,specialize).items():
                for y,d in pair(False,b,v,True).items():
                    T[basis.index((x,y))][i]^=mul(c,d)
    return T
def matrixcols(M):return [sum(a<<i for i,a in enumerate(c)) for c in zip(*M)]
def act(M,x):return reduce(xor,(c for i,c in enumerate(M) if x>>i&1),0)
def rank(M):
    piv={}
    for x in M:
        while x:
            d=x.bit_length()
            if d not in piv:piv[d]=x;break
            x^=piv[d]
    return len(piv)
def det(R):
    A=[r[:] for r in R];n=len(A);den=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if A[j][k]),None)
        if j is None:return 0
        A[k],A[j]=A[j],A[k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=mul(A[k][k],A[i][j])^mul(A[i][k],A[k][j])
                A[i][j],re=rem(v,den);assert not re
        den=A[k][k]
    return A[-1][-1]
def run():
    ss=matrixcols(table(False,A,B,74594))
    expected=[4106,12,16432,4177,40,16660,32848,96,131456,33416,320,133280,12424,49472,82080,65664,164608,66560]
    assert ss==expected and rank(ss)==rank([act(ss,c) for c in ss])==16
    mixed_section=sum(1<<j for j in [0,1,3,4,5,13,16,17])
    M=list(zip(*table(True,D,B,mixed_section,False)))
    I=[0,7,2,3,8,5,6,9,11,1,10,14,13,15,4,12];J=[0,1,2,3,4,5,6,7,9,10,11,12,13,14,15,16]
    P=[[reduce(xor,(mul(M[i][k],mul(M[k][j],M[k][j])) for k in range(18)),0) for j in J] for i in I]
    delta=det(P);assert delta==1<<5
    result={}
    for s in [34346068584,68001692233]:
        H=table(True,A,A,s);T=matrixcols(H)
        assert rank(T)==rank([act(T,x) for x in T])==34
        if s==34346068584:
            cp=det([[v^(2 if i==j else 0) for j,v in enumerate(r)] for i,r in enumerate(H)])
            f=6372510499
            assert cp==mul(4,mul(5,f))
            x=2
            for k in range(1,33):
                x=rem(mul(x,x),f)[1]
                if k==16:assert gcd(x^2,f)==1
            assert x==2 and f!=int(bin(f)[2:][::-1],2)
        else:
            assert act(T,8601123076)^8601123076==26911823620
            assert act(T,41642123014)^41642123014==74729216
        result[s]=dict(rank=rank(T),rank_square=rank([act(T,x) for x in T]))
    return dict(supersingular_columns=ss,supersingular_stable_rank=rank(ss),uniform_minor_polynomial_integer=delta,mixed_ranks=result,characteristic_polynomial=cp,degree32_factor=f)
if __name__=='__main__':print(json.dumps(run(),indent=2))
