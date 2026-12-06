"""Exact coefficientwise cup-one sign check for bidegrees 1..5 in the free monoid."""
from collections import Counter
from itertools import product
import json
def faces(w):
    yield 1,w[1:]
    for i in range(len(w)-1):
        yield (-1)**(i+1),w[:i]+(w[i]+w[i+1],)+w[i+2:]
    yield (-1)**len(w),w[:-1]
def terms(p,r,w):
    for i in range(p):
        yield (-1)**((p-1-i)*(r-1)),w[:i]+(''.join(w[i:i+r]),)+w[i+r:],w[i:i+r]
total=0
for p,r in product(range(1,6),repeat=2):
    w=tuple(chr(97+i) for i in range(p+r));z=Counter()
    for a,face in faces(w):
        for b,u,v in terms(p,r,face):z[u,v]+=a*b
    for a,u,v in terms(p+1,r,w):
        for b,face in faces(u):z[face,v]-=a*b
    for a,u,v in terms(p,r+1,w):
        for b,face in faces(v):z[u,face]-=(-1)**(p-1)*a*b
    z[w[:p],w[p:]]-=(-1)**p
    z[w[r:],w[:r]]+=(-1)**(p+p*r)
    assert not any(z.values())
    total+=len(z)
print(json.dumps({'bidegrees':25,'distinct_symbolic_products_compared':total}))
