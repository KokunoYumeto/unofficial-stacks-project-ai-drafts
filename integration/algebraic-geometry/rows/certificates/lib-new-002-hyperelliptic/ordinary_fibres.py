"""Independent finite checks of ordinary smooth monic septics in seven odd characteristics."""
import json
from itertools import product

def trimmed(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

def squarefree(f,p):
    a,b=list(f),trimmed([i*f[i]%p for i in range(1,len(f))])
    while b:
        while len(a)>=len(b):
            coeff=a[-1]*pow(b[-1],-1,p)%p
            shift=len(a)-len(b)
            for i,v in enumerate(b):
                a[shift+i]=(a[shift+i]-coeff*v)%p
            a=trimmed(a)
        a,b=b,a
    return len(a)==1

def hasse_witt(f,p):
    powers=[1]
    for _ in range((p-1)//2):
        out=[0]*(len(powers)+len(f)-1)
        for i,v in enumerate(powers):
            for j,w in enumerate(f):
                out[i+j]=(out[i+j]+v*w)%p
        powers=out
    def coeff(k):
        return powers[k] if 0<=k<len(powers) else 0
    return [[coeff(p*i-j) for j in range(1,4)] for i in range(1,4)]

def determinant(m,p):
    (a,b,c),(d,e,f),(g,h,i)=m
    return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%p

records=[]
for p in (3,5,7,11,13,17,19):
    for coefficients in product(range(3),repeat=7):
        f=[*coefficients,1]
        m=hasse_witt(f,p)
        det=determinant(m,p)
        if det and squarefree(f,p):
            records.append(dict(p=p,coefficients=f,matrix=m,determinant=det))
            break
    else:
        raise ValueError(f'No witness recovered in characteristic {p}')
print(json.dumps(records,indent=2))
