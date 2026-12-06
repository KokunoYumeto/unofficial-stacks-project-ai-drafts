"""Normalized bar homology of the six-element target, with modular sparse elimination."""
from itertools import product
import json

maps=tuple(product(range(2),repeat=2))
def delta(x):return x[1]-x[0]
H=[(u,v) for u in maps for v in maps if delta(u)==delta(v)]
one=H.index(((0,1),(0,1)))
def compose(f,g):return tuple(f[x] for x in g)
def mul(i,j):
    u,v=H[i];w,z=H[j]
    return H.index((compose(u,w),compose(z,v)))
assert all(mul(mul(i,j),k)==mul(i,mul(j,k)) for i,j,k in product(range(6),repeat=3))
assert all(mul(one,i)==mul(i,one)==i for i in range(6))
proper=[i for i in range(6) if i!=one]

def rank(n,p):
    low={w:i for i,w in enumerate(product(proper,repeat=n-1))}
    pivots={}
    for w in product(proper,repeat=n):
        faces=[w[1:]]+[w[:i]+(mul(w[i],w[i+1]),)+w[i+2:] for i in range(n-1)]+[w[:-1]]
        v={}
        for i,t in enumerate(faces):
            if t in low:
                j=low[t];v[j]=(v.get(j,0)+(-1)**i)%p
        v={k:c for k,c in v.items() if c}
        while v:
            k=min(v);c=v[k]
            if k not in pivots:
                pivots[k]={i:a*pow(c,-1,p)%p for i,a in v.items()}
                break
            for i,b in pivots[k].items():
                a=(v.get(i,0)-c*b)%p
                if a:v[i]=a
                else:v.pop(i,None)
    return len(pivots)
if __name__=='__main__':
    out={}
    for p in (2,3,5,7,11):
        r=[0]+[rank(n,p) for n in range(1,6)]
        h=[5**n-r[n]-r[n+1] for n in range(5)]
        if p!=2:assert h==[1,0,1,0,0]
        out[p]={'boundary_ranks_through_5':r[1:],'betti_through_4':h}
    print(json.dumps(out,indent=2))
