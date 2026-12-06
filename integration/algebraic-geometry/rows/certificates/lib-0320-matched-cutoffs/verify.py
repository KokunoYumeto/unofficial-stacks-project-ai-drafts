"""Check the comparison of proved valuation bounds on the indicated physical weights.
No existence hypothesis for a finite flat graph is tested by this calculation.
"""
from collections import Counter
from json import dumps

def cases(p,full):
    lo=(p**6-1)//(p-1)
    hi=(p**7-1)//(p-1)
    for t in range(1,p):
        for j in range(1,p+1):
            if t==j:
                continue
            a=t+(p-1)*j
            bottom=max(lo+1,p**5*max(a,p*t)//(p-1)+1)
            if full:
                values=range(bottom,hi+1)
            else:
                values=sorted(set(k for mid in (bottom,(bottom+hi)//2,hi) for k in range(mid-2,mid+3)
                                  if bottom<=k<=hi))
            for k in values:
                if k%p==0:
                    continue
                E=(p-1)*k
                w,b=sorted(((p+1)*E-p**6*a,(p+1)*E-p**7*t))
                if E<w<b<p*E:
                    yield k,t,j,E,w,b

def check(p,full):
    m=p*p-1
    m3=p**6-1
    count=Counter()
    sample=None
    for k,t,j,E,w,b in cases(p,full):
        assert b-w==p**6*(p-1)*abs(t-j)
        assert E<=p**7-1
        # General algebraic margins at v=5 and v>=6.
        assert (p-1)*p**6*m3-(p**5-p)*p**7 == (p-2)*p**12+p**8-(p-1)*p**6>0
        assert p*(m3*(p-1)+m)-m*p**6==-(p-1)*(p**6-p**2)<0
        for v in (3,4,5,6,7,9):
            A=m*p**v*E
            Tc=A+(m3-m)*p**2*w
            L0=A+m3*((2*p-1)*w-b)
            Jc=Tc-m3*b+1
            K2=Tc-p*m3*b+1
            Klin=Jc+m*w-A
            assert 0<K2<Jc and 0<Klin<Jc
            assert Klin-K2==m3*(p-1)*b+m*w-A
            assert (Klin>K2)==(v<=5)
            # In both iterations each new precision remains at its fixed cap.
            J=L0+1
            rounds=0
            while J<Jc:
                new=min(J+L0,Jc-1)+1
                assert new>J
                J=new
                rounds+=1
            assert J==Jc
            R2=min(Klin,K2)
            J=min(A+1,R2)
            while J<R2:
                J=min(A+J,R2)
            assert J==R2
            count[f'v{v}']+=1
        if sample is None:sample=dict(p=p,k=k,t=t,J=j,E=E,w=w,b=b)
    return {"selection":"all admissible integer weights" if full else "sampled endpoint and midpoint weights",
            "quantities":dict(count),"one_input":sample}

if __name__=='__main__':
    print(dumps({str(p):check(p,p==5) for p in (5,7,11)},indent=2))
