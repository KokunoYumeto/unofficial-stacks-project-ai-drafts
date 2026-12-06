"""Exact arithmetic checks of the derivative and cyclic-display results, using no archived output."""
from fractions import Fraction
from pathlib import Path
from math import factorial
import json

def vp(a,p):
    x=Fraction(a)
    if not x: return float("inf")
    def count(n):
        k=0
        while n%p==0:
            n//=p;k+=1
        return k
    return count(x.numerator)-count(x.denominator)

def vfactor(n,p):
    s=0
    while n:
        n//=p;s+=n
    return s

def mult(f,g,N):
    res={}
    for i,a in f.items():
        for j,b in g.items():
            if i+j<=N:res[i+j]=res.get(i+j,0)+a*b
    return {i:a for i,a in res.items() if a}

def power(f,k,N):
    res={0:1}
    while k:
        if k%2:res=mult(res,f,N)
        k//=2
        if k:f=mult(f,f,N)
    return res

def inverse_log(p,edges,direction,N):
    # L_i(X)=X_i+sum_s X_{i-s}^{degree(i,s)}/p^s for a cycle of monomial arrows.
    d=len(edges); result=[{} for _ in edges];prec=1
    while prec<=N:
        target=[({1:Fraction(1)} if i==direction else {}) for i in range(d)]
        for i,out in enumerate(target):
            u=i;degree=1;s=0
            while True:
                s+=1;degree*=edges[u];u=(u-1)%d
                if degree>N:break
                for j,a in power(result[u],degree,N).items():
                    out[j]=out.get(j,0)-a/p**s
        if target==result:break
        result=target;prec+=1
    else:raise AssertionError("formal inverse did not stabilize")
    return result

def run():
    recurrence_count=0;stable_count=0;heights_two=0
    for p in [2,3,5,7,11,13]:
        for h in [1,2,3,4]:
            q=p**h; B=(q-p)//(p-1);b=[];limit=min(max(q*q+q,10000),100000)
            for n in range(limit):
                value=vfactor(n,p) if n<q else B+min(b[n-q+1],1+b[n-q]);b.append(value)
                assert value>=max(0,(B*n+q-2)//(q-1)-(h-1))
                recurrence_count+=1
                if n>=q*q:
                    assert value==B+b[n-q+1];stable_count+=1
                if h==2:
                    m=n//p;floors=0
                    while m:floors+=m;m//=q
                    assert value==max(floors,(p*n+q-2)//(q-1)-1,0);heights_two+=1
    words=0;directions=0
    for p in (2,3,5,7,11):
        for h in range(2,11):
            q=p**h
            for mask in range(1,2**h-1):
                A=[i for i in range(h) if mask>>i&1]
                m=len(A);gamma=[sum(p**((i-j)%h) for j in range(h) if (j in A)!=(i in A)) for i in range(h)]
                total=sum(gamma);assert 2*sum(gamma[i] for i in A)==total
                lhs=total*h*(p*p-1);rhs=4*m*(h-m)*p*(q-1)
                assert lhs<=rhs
                alternate=all(((j in A)!=((j+1)%h in A)) for j in range(h))
                assert (lhs==rhs)==alternate
                rn={j:(q-1)//(p-1)-gamma[j] for j in A};gaps={a:((A[(k+1)%m]-a)%h or h) for k,a in enumerate(A)}
                assert sum((p**gaps[j]-1)*rn[j] for j in A)==m*(q-1)
                for i in A:
                    assert sum((p**gaps[j]-1)*p**((j-i)%h) for j in A)==q-1
                    raw=Fraction(vfactor(q-1,p)*(q-1)+m*(q-1)-(q-1)*rn[i],q-1)
                    assert raw==gamma[i]-(h-m);directions+=1
                words+=1
    checks=[]
    for p,h,N in ((2,2,64),(2,3,64),(2,4,32),(3,2,81),(3,3,81),(5,2,25)):
        q=p**h;B=(q-p)//(p-1); coeff=inverse_log(p,[q],0,N)[0]
        for n,a in coeff.items():
            assert vp(a,p)>=Fraction(-(n-1),q-1)
        n=1
        while n<=N:
            assert vp(coeff[n],p)==Fraction(-(n-1),q-1);checks.append([p,h,0,n,vp(coeff[n],p)]);n*=q
        dual=[p*p]+[p]*(h-2)
        for j in range(len(dual)):
            coeff=inverse_log(p,dual,j,N)
            n=1
            while n<=N:
                val=vp(coeff[j][n],p)+vfactor(n,p)
                assert val==Fraction((n-1)*p**(j+1),q-1);checks.append([p,h,j+1,n,val]);n*=q
            if h==3:
                n=p if j==0 else p*p
                while n<=N:
                    val=vp(coeff[1-j][n],p)+vfactor(n,p)
                    assert val==(Fraction(p*p*(n//p-1),q-1) if j==0 else Fraction(p*(q*(n//(p*p))-1),q-1))
                    checks.append([p,h,-j-1,n,val]);n*=q
    return dict(recurrence_orders=recurrence_count,periodicity_tests=stable_count,height_two_exact=heights_two,cyclic_words=words,cyclic_direction_witnesses=directions,Honda_coefficients=checks)

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
