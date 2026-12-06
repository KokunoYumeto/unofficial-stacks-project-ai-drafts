"""Check the two F4 relative norms and the three binary character quotients on the ordinary square."""
from itertools import product
from functools import reduce
from operator import xor
import numpy as np,json
from cartier_products import pair,rank,rem,mul,gcd
from hasse_norms import prod,charpoly,powmod
M=np.array([[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]],dtype='uint8')
B=[(0,0),(1,0),(0,1)];D=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]
def matrix(V,s):
    r=len(V);n=r*r;T=np.zeros((n,n),dtype='uint8');P=[[tuple(V.index(x) for x in pair(True,a,b,True)) for a in V] for b in V]
    for j,k in product(range(r),repeat=2):
        for u,v in product(range(r),repeat=2):
            for z,w in product(P[j][u],P[k][v]):T[r*z+w,r*j+k]^=s[r*u+v]
    return T
def deriv(s,which):
    v=0;D=[0,2,0,8,20,8]
    for i,j in product(range(6),repeat=2):
        if s>>(6*i+j)&1:
            if which==1:
                for k in range(6):v^=((D[i]>>k)&1)<<(6*k+j)
            else:v^=D[j]<<(6*i)
    return v
def run():
    small=[]
    for vec,targ in [('231022012',0b101001101),('213312131',mul(3,0b10000011))]:
        T=matrix(B,list(map(int,vec)));N=prod(M[T,T],T,M)
        full=charpoly(N,M); q,r=rem(full,3);assert not r and q==targ
        small.append([vec,int(full),q])
    large=[]
    for s,expected in zip([17707720254,44837386541,65866883812],[72527306655,76780152929,75491139007]):
        T=matrix(D,[(s>>j)&1 for j in range(36)]);full=charpoly(T,M);assert full==expected
        cols=[sum(int(b)<<i for i,b in enumerate(row)) for row in T.T];assert rank(cols)==36
        h=[s,deriv(s,1),deriv(s,2),deriv(deriv(s,1),2)]
        assert rank(h)==4
        cm=[x^(1<<i) for i,x in enumerate(cols)]
        if s==65866883812:assert rank(cm+[s])==rank(cm+h)==33
        q,r=rem(full,17);assert not r;large.append([s,full,q,rank(h),rank(cm+[s]),rank(cm+h)])
    for f in [4828842351,4200117551,0b101001101,0b10000011]:
        n=f.bit_length()-1
        assert all(gcd(powmod(2,1<<j,f)^2,f)==1 for j in range(1,n//2+1))
        assert powmod(2,1<<n,f)==2
    assert all(powmod(2,((1<<32)-1)//q,4828842351)!=1 for q in [3,5,17,257,65537])
    return dict(F4=small,F2=large)
if __name__=='__main__':print(json.dumps(run(),indent=2))
