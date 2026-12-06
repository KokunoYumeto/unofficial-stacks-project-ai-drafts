"""Compute the ordinary Weil polynomials at 73 via exact residue-ring arithmetic."""
import json
from itertools import combinations

one=(1,)+(0,)*7
def reduce(a):
    a=list(a)+[0]*8
    for i in range(len(a)-1,7,-1):
        a[i-4]+=a[i]
        a[i-8]-=a[i]
    return tuple(a[:8])
def mul(a,b):
    c=[0]*15
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return reduce(c)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-v for v in a)
def product_ring(values):
    z=one
    for v in values:z=mul(z,v)
    return z
def poly(roots):
    z=[one]
    for root in roots:
        z=[add(mul(v,neg(root)),w) for v,w in zip(z+[(0,)*8],[(0,)*8]+z)]
    assert all(all(t==0 for t in v[1:]) for v in z)
    return list(reversed([v[0] for v in z]))
def coord(j):return 4*(j%4==3)+2*(j%8 in (5,7))+(j%3==2)
def delta(j):
    v=[0]*24
    for k in (7,6,3):v[j*k%24]+=1
    return reduce(v)
d={coord(j):delta(j) for j in (1,5,7,11,13,17,19,23)}
assert product_ring(d.values())==(73,0,0,0,0,0,0,0)
def flip(t,h):return sum(((t>>(i^h))&1)<<i for i in range(8))
def root(mask):return product_ring(d[j] for j in range(8) if mask&(1<<j))
def pair(m):return [m,255^m]
B=sorted({flip(23,h) for h in range(8)})
masks=[240,204,170,150,23]
polys={str(m):poly({root(flip(m,h)) for h in range(8)}) for m in masks}
assert polys['240']==[1,16,73] and polys['204']==[1,-2,73]
assert polys['23']==[1,-16,64,776,-13289,56648,341056,-6224272,28398241]
extra={}
for u,v in combinations(B,2):
    for w in pair(240):
        cols=[sum(t>>j&1 for t in [u,v,w])-1 for j in range(8)]
        if set(cols)!={0,1} or 255 in (u^v,u^w,v^w):continue
        m=sum(bit<<j for j,bit in enumerate(cols))
        assert mul(root(m),(73,0,0,0,0,0,0,0))==product_ring([root(u),root(v),root(w)])
        extra[m]=extra.get(m,0)+1
assert extra=={m:2 for v in [170,204,150] for m in pair(v)}
print(json.dumps({'polynomials_descending':polys,'fivefold_unbalanced_output_mask_multiplicity':extra,'norm_delta':73},indent=2,sort_keys=True))
