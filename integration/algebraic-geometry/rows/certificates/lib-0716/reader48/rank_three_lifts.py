"""All five integral weighted structure tables, including zero-trace slots."""
from functools import lru_cache
from itertools import product
import sympy as sy
D=sy.Symbol('D')
q=sy.Symbol('q')
words=('1','2','12','21')
@lru_cache(None)
def coeff(expr):
    out={}
    for (n,),c in sy.Poly(sy.expand(expr),D).terms():
        for j in range(-n,n+1):
            out[j]=out.get(j,0)+int(c*sy.binomial(2*n,n+j))
    return {i:z for i,z in out.items() if z}
def normal(w):
    alpha=beta=0
    while len(w)>1:
        for k in range(len(w)-1):
            if w[k]==w[k+1]:
                w=w[:k]+w[k+1:];alpha+=1;break
        else:
            if len(w)<3:break
            assert w[0]==w[2]
            w=w[2:];beta+=1
    return w,alpha,beta
def table(lam,delta,G,S,W,U,V):
    rows={('bottom',):S}
    for i,x in product(range(2),words):
        for side in (0,1):rows[('one-bottom',i,x,side)]=D**(len(x)-1)*G[i]
        for j,y in product(range(2),words):
            if i!=j:
                rows[('cross',i,x,j,y)]=D**(len(x)+len(y)-2)*W
            else:
                z,alpha,beta=normal(x+y)
                rows[('same',i,x,y)]=delta[i]*D**alpha*lam[i]**beta
                rows[('same-bottom',i,x,y)]=D**(len(z)+alpha-1)*(V[i] if beta else U[i]/D)
    return rows
la=(D,(D-2)**2)
tr=table(la,(la[0]-la[1],la[1]-la[0]),(4*D*(D-1),D**2*(D-1)),4*D**2*(D-1)**2,D,(D,D),(5*D-4,2*D**2-5*D+4))
examples=[
 ('I',D*(D-3),(10,15),30,4*D**2-9*D),
 ('II',(D-1)*(D-2),(10,15),30,4*D**2-9*D),
 ('A',D*(D-3),(10,15),30,4*D**2-15*D+12),
 ('B',D*(D-3),(14,7),14,D),
 ('C',(D-1)*(D-2),(14,7),14,D)]
for (name,d,a,b,l1),expected in zip(examples,[(7952,54),(11764,58),(7656,54),(8288,38),(10804,42)]):
    lam=(l1,3*D**2-10*D+4)
    dim=table(lam,(d,d),[s*D*d for s in a],b*D*d**2,a[0]*a[1]*D/b,[s*(s-1)*D/b for s in a],[sy.Rational(s,b)*(s*D**2-lam[i]) for i,s in enumerate(a)])
    counts=[0,0]
    for k,x in tr.items():
        c,y=coeff(x),coeff(dim[k])
        for j in c.keys()|y.keys():
            cv,dv=c.get(j,0),y.get(j,0)
            assert dv>=abs(cv) and (dv-cv)%2==0
            counts[0]+=(dv-abs(cv))//2
            counts[1]+=int(cv==0 and dv>0)
        if name in ('II','C'):
            vals=[y.get(j,0) for j in range(min(y),max(y)+1)]
            assert vals==vals[::-1] and vals[:(len(vals)+1)//2]==sorted(vals[:(len(vals)+1)//2])
    assert tuple(counts)==expected
    print(name,*counts)
