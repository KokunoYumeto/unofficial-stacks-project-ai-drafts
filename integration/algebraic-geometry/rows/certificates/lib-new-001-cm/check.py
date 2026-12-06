"""Recompute the signed reflex determinants, two Jacobi layers and period square."""
from collections import Counter
from functools import reduce
from operator import xor
from sympy import Poly, symbols, resultant

x = symbols('x')
for p,g,degree in [(29,2,3),(113,3,3),(163,2,2)]:
    h=(p-1)//2
    half=lambda k: int(pow(g,-k,p)<=h)
    q=sum((half(k)-half(k-1))*x**k for k in range(h))
    f=x**h+1
    det=int(resultant(f,q,x))
    factor=Poly(q,x,modulus=2).gcd(Poly(f,x,modulus=2)).as_expr()
    assert abs(det)&-abs(det)==1<<degree
    assert factor==(x**3+x**2+1 if degree==3 else x*x+x+1)
    print(p, 'v2(det)',degree,'gcd',factor)

for p,g in [(29,2),(113,3)]:
    prime=2*p+1
    log={pow(2,j,prime):j for j in range(2*p)}
    assert len(log)==2*p
    counts=Counter((log[j]+log[(1-j)%prime])%p for j in range(2,prime))
    assert counts[p-2]==1
    assert all(counts[j] in (0,2,4) for j in range(p) if j!=p-2)
    r={(j+2)%p for j in range(p) if counts[j] in (0,4)}
    transform=lambda a,n:{(n*j)%p for j in a}
    if p==29:
        layer=r^transform(r,g*g)
    else:
        residue=r^transform(r,2)
        layer=residue^transform(residue,g*g)
    if 0 in layer:
        layer=set(range(p))^layer
    assert layer==transform(layer,-1)
    P=sum(x**k for k in range((p-1)//2) if pow(g,k,p) in layer)
    value=Poly(P,x,modulus=2)%Poly(x**3+x*x+1,x,modulus=2)
    assert value.as_expr()==(x+1 if p==29 else 1)
    print('Jacobi witness',prime,value.as_expr())
p=163
def convolve(a,b):
    out=Counter()
    for i,ci in a.items():
        for j,cj in b.items():
            out[(i+j)%p]+=ci*cj
    return out
U=Counter({0:1})
for j in range(27):
    a=pow(8,j,p);U=convolve(U,{a:1,p-a:1})
v=Counter({0:5})
for j in range(27):
    a=2*pow(8,j,p)%p;v[a]+=1;v[p-a]+=1
diff=U+convolve(v,v)
assert len({diff[j] for j in range(p)})==1
print('U0 = -(5+period_1)^2')
