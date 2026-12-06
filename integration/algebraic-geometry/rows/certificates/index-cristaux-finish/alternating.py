"""Expand M B M+B^[2]=x^[2] C^t+C (x^[2])^t in characteristic two."""
from collections import defaultdict
from itertools import product
import json
P=list(product(range(3),repeat=2));directions=[(1,0),(0,1),(1,1),(1,2)];zero=(0,0)
def add(p,q):return tuple((x+y)%3 for x,y in zip(p,q))
def neg(p):return tuple(-x%3 for x in p)
def minus(p,q):return add(p,neg(q))
def direction(p):
    return next(i for i,d in enumerate(directions) if p==d or p==neg(d))
def a(p,q):return [] if p==q else [direction(minus(p,q))]
def quad(e,m):
    if e==0:return [m,m]
    v=directions[e-1];return [add(m,v),minus(m,v)]
def gf_mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a*=2;b//=2
        if a&16:a^=19
    return r
def gf_pow(a,b):
    v=1
    for _ in range(b):v=gf_mul(v,a)
    return v
eq=[];odd=[]
for i,j in [(zero,d) for d in directions]:
    F=defaultdict(set)
    def toggle(m,col,aa):
        key=tuple(sorted(m));t=(col,tuple(sorted(aa)));F[key].symmetric_difference_update({t})
    for l,k in product(P,repeat=2):
        if l==k:continue
        aa=a(i,l)+a(k,j);front=[neg(add(i,l)),neg(add(k,j))]
        for e in range(5):toggle(front+quad(e,neg(add(l,k))),direction(minus(l,k))*5+e,aa)
    for e in range(5):toggle(quad(e,neg(add(i,j)))*2,24+direction(minus(i,j))*5+e,[])
    for e in range(1,5):
        toggle([i,i]+quad(e,j),19+e,[]);toggle([j,j]+quad(e,i),19+e,[])
    for m,v in F.items():
        if not v:continue
        eq.append(v)
        if any(m.count(x)%2 for x in m):odd.append(v)
def rank(params):
    piv={}
    for row in odd:
        c=[0]*24
        for col,aa in row:
            v=1
            for j in aa:v=gf_mul(v,params[j])
            c[col]^=v
        for i in sorted(piv):
            if c[i]:
                v=c[i];c=[a^gf_mul(v,b) for a,b in zip(c,piv[i])]
        if any(c):
            i=next(k for k,a in enumerate(c) if a);d=gf_pow(c[i],14)
            piv[i]=[gf_mul(d,a) for a in c]
    return len(piv)
r=[rank(s) for s in [(2,3,4,5),(2,3,6,6),(2,4,8,3),(0,0,0,0),(1,1,1,1)]]
assert (len(eq),len(odd),r)==(220,200,[24,24,24,20,20])
print(json.dumps({'coefficient_equations':len(eq),'odd_linear_equations':len(odd),'GF16_ranks':r},indent=2))
