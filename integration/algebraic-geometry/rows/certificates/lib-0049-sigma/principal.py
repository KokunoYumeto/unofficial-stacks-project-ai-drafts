"""Evaluate the integral Krichever-frame determinant in the mod-p Hurwitz ring."""
from math import comb

def choose(n,k):
    return comb(n,k) if n>=0 else (-1)**k*comb(k-n-1,k)

def jets(p,d,N,L):
    # A coefficient is a derivative. Products use the binomial convolution.
    factors=[[comb(i+j,i)%p for j in range(N+1)] for i in range(N+1)]
    def clean(f):return {i:y%p for i,y in f.items() if y%p}
    def add(f,g,sign=1):
        h=f.copy()
        for j,b in g.items():h[j]=h.get(j,0)+sign*b
        return clean(h)
    def mul(f,g):
        h={}
        for i,a in f.items():
            for j,b in g.items():
                if i+j<=N and factors[i][j]:h[i+j]=h.get(i+j,0)+a*b*factors[i][j]
        return clean(h)
    def inv(f):
        v=pow(f[0],-1,p);h={0:v}
        for n in range(1,N+1):
            x=-v*sum(a*h.get(n-i,0)*factors[i][n-i] for i,a in f.items() if 0<i<=n)%p
            if x:h[n]=x
        return h
    A=[[{} for j in range(L)] for k in range(L)]
    for j,nj in enumerate([0,2,4]+list(range(6,L+3))):
        a=nj//2
        for r in range(7):
            coeff=1 if not r else a*(-1)**(r-1)*choose(7*r-a-1,r-1)//r
            for k in range(1,L+1):
                m=2-nj+14*r+k
                if 0<=m<=d*N and m%d==0 and coeff%p:A[k-1][j][m//d]=coeff%p
    det={0:1};size=len(A);j=0
    while j<size-2:
        row,col=next((r,c) for r in range(j,size) for c in range(j,size) if A[r][c].get(0))
        if row!=j:A[j],A[row]=A[row],A[j];det=clean({n:-v for n,v in det.items()})
        if col!=j:
            for r in range(size):A[r][j],A[r][col]=A[r][col],A[r][j]
            det=clean({n:-v for n,v in det.items()})
        pivot=A[j][j];det=mul(det,pivot);v=inv(pivot)
        for r in range(j+1,size):
            if not A[r][j]:continue
            u=mul(A[r][j],v)
            for c in range(j+1,size):
                if A[j][c]:A[r][c]=add(A[r][c],mul(u,A[j][c]),-1)
        j+=1
    det=mul(det,add(mul(A[j][j],A[j+1][j+1]),mul(A[j][j+1],A[j+1][j]),-1))
    return {n:v*4*pow(pow(2,n,p),-1,p)%p for n,v in sorted(det.items())}

if __name__=='__main__':
    for p,d,N,expected in [(3,5,18,{4:2,18:1}),(5,3,30,{2:3,16:4,30:4})]:
        for L in [90,104]:
            got=jets(p,d,N,L);assert got==expected,(p,L,got);print(p,L,got)
