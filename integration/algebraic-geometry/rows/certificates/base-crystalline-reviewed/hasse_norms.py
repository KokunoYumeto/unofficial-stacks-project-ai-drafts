"""Rebuild six historical and supplemental Frobenius norms over F8; no precomputed matrix."""
from itertools import product
from math import isqrt
import numpy as np
import json
from cartier_products import pair,mul,rem,gcd
def fm(a,b):
    v=0
    while b:
        if b&1:v^=a
        a<<=1;b>>=1
        if a&8:a^=11
    return v
M=np.array([[fm(a,b) for b in range(8)] for a in range(8)],dtype='uint8')
def prod(a,b,M=M):
    c=np.zeros_like(a)
    for k in range(len(a)):c^=M[a[:,k,None],b[k,None,:]]
    return c
def charpoly(N,M=M):
    H=N.copy();n=len(H)
    for j in range(n-2):
        if not np.any(H[j+1:,j]):continue
        k=j+1+int(np.flatnonzero(H[j+1:,j])[0])
        H[[j+1,k]]=H[[k,j+1]];H[:,[j+1,k]]=H[:,[k,j+1]]
        iv=int(np.flatnonzero(M[H[j+1,j]]==1)[0])
        for i in range(j+2,n):
            a=M[iv,H[i,j]]
            if a:H[i]^=M[a,H[j+1]];H[:,j+1]^=M[a,H[:,i]]
    polys=[np.array([1],dtype='uint8')]
    for i in range(n):
        P=np.zeros(i+2,dtype='uint8');P[1:]=polys[-1];P[:-1]^=M[H[i,i],polys[-1]]
        u=1
        for j in range(i-1,-1,-1):
            u=M[u,H[j+1,j]]
            if not u:break
            P[:j+1]^=M[M[u,H[j,i]],polys[j]]
        polys.append(P)
    assert max(polys[-1])==1
    return sum(int(v)<<i for i,v in enumerate(polys[-1]))
def matrix(s,basis):
    n=len(basis);T=np.zeros((n*n,n*n),dtype='uint8')
    P=[[tuple(basis.index(v) for v in pair(False,a,b,True)) for b in basis] for a in basis]
    for j,k in product(range(n),repeat=2):
        c=s[j*n+k]
        if not c:continue
        for u,v in product(range(n),repeat=2):
            for w,z in product(P[j][u],P[k][v]):T[w*n+z,u*n+v]^=c
    return T
def powmod(a,n,p):
    v=1
    while n:
        if n%2:v=rem(mul(v,a),p)[1]
        n//=2;a=rem(mul(a,a),p)[1]
    return v
def run():
    small=[(0,0),(1,0),(0,1)]
    grouped=[(i,j) for j in range(2) for i in range((9-3*j)//2+1)]
    pole=sorted(grouped,key=lambda t:2*t[0]+3*t[1])
    rows=[('533304662',small,0b101001101,8),('074070157',small,0b10100111,7),('402563371 227275575 602350046 615731641 370310254 114742771 062254216 045771744 301337744',pole,1820833520684237166386675,80),('025145561 162504453 326637303 666040747 235574714 734012066 471426215 726157013 640117631',pole,912888032570741061416175,79),('566555044 571104257 367273443 230515327 454360574 203236770 321155015 725644405 221324642',grouped,1711881712824751605477025,80),('102721546 514321631 046600530 507106761 006444263 527230645 664213666 351335470 670673574',grouped,836116537373366189355357,79)]
    output=[]
    for digits,basis,f,d in rows:
        T=matrix([int(c) for c in digits.replace(' ','')],basis);T2=M[T,T];T4=M[T2,T2];N=prod(T4,prod(T2,T));n=charpoly(N)
        assert n==mul(f,2 if d%2==0 else 6),(f,d,n)
        for j in range(1,d//2+1):assert gcd(powmod(2,1<<j,f)^2,f)==1
        assert powmod(2,1<<d,f)==2
        if d in [8,80]:
            qs={8:[3,5,17],80:[3,5,5,11,17,31,41,257,61681,4278255361]}[d]
            from math import prod as product_of_numbers
            assert product_of_numbers(qs)==(1<<d)-1
            assert all(all(q%i for i in range(2,isqrt(q)+1)) for q in qs)
            assert all(powmod(2,((1<<d)-1)//q,f)!=1 for q in qs)
        output.append(dict(digits=digits,full_characteristic_polynomial=n,factor=f,irreducible_degree=d,zero_simple=True))
    return output
if __name__=='__main__':print(json.dumps(run(),indent=2))
