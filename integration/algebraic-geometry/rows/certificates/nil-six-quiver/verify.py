"""Direct integral checks of the four literal six-element corners and the path resolution."""
from collections import Counter
from itertools import product
import json

def ring_table(r,t):
    one='1';a='a'
    def mult(x,y):
        if x==one:return y
        if y==one:return x
        if x==a and y==a:return (r,t)
        if x==a:return (r,y[1])
        if y==a:return (x[0],t)
        return (x[0],y[1])
    e=(r,t); f=(r,1-t);g=(1-r,t);h=(1-r,1-t)
    basis={'e':{e:1},'f':{one:1,e:-1},'u':{f:1,e:-1},'v':{g:1,e:-1},'w':{h:1,g:-1,f:-1,e:1},'s':{a:1,e:-1}}
    nonzero={'ee':'e','ff':'f','eu':'u','uf':'u','fv':'v','ve':'v','fw':'w','wf':'w','vu':'w','fs':'s','sf':'s'}
    for x,y in product(basis,repeat=2):
        value=Counter()
        for i,b in basis[x].items():
            for j,c in basis[y].items():value[mult(i,j)]+=b*c
        assert {k:v for k,v in value.items() if v}==basis.get(nonzero.get(x+y),{})
    return 36

end={'u':('e','f'),'v':('f','e'),'s':('f','f')}
def paths(n):
    out=[(a,) for a in end]
    for i in range(1,n):
        out=[p+(a,) for p in out for a in end if end[p[-1]][1]==end[a][0]]
    return out

def path_splits(w):
    L=len(w);bad={i for i in range(1,L) if w[i-1]+w[i]!='vu'}
    cells=set()
    for l in range(L+1):
        for r in range(l,L+1):
            if any(j<l or j>r for j in bad):continue
            if any(j not in bad for j in range(l+1,r)):continue
            cells.add((l,r))
    def diff(cell):
        l,r=cell
        if l==r:return {}
        return {k:s for k,s in [((l+1,r),1),((l,r-1),(-1)**(r-l))] if k in cells}
    sizes=Counter(r-l for l,r in cells)
    for c in cells:
        second=Counter()
        for k,s in diff(c).items():
            for j,d in diff(k).items():second[j]+=s*d
        assert not any(second.values())
    if not bad:
        assert sizes=={0:L+1,1:L}
        return 'interval'
    if max(bad)-min(bad)+1!=len(bad):
        assert not cells
        return 'zero'
    p,q=min(bad),max(bad)
    assert cells=={(l,r) for l in (p-1,p) for r in (q,q+1)}
    central=q-p
    assert sizes=={central:1,central+1:2,central+2:1}
    assert len(diff((p-1,q+1)))==2 and all(abs(v)==1 for d in cells for v in diff(d).values())
    return 'square'

def forbidden(n):
    return [p for p in paths(n) if all(a+b!='vu' for a,b in zip(p,p[1:]))]
def endpoints(w):
    return (w[0],w[-1])
def differential(w,q):
    # For q>=3, identify the four summands by outside endpoints rather than word length.
    label=lambda p:tuple(endpoints(p)) if len(p)>1 else {'u':('u','s'),'v':('s','v'),'s':('s','s')}[p[0]]
    return ((w[0],label(w[1:]),1),(w[-1],label(w[:-1]),(-1)**q))
tests=Counter()
for n in range(1,13):
    tests.update(path_splits(p) for p in paths(n))
    if 2<=n<=9:
        current={endpoints(p):differential(p,n) for p in forbidden(n)}
        # At length 2 endpoints vary (uv,us,sv,ss), as in every subsequent degree.
        future={endpoints(p):differential(p,n+2) for p in forbidden(n+2)}
        assert current==future
        future1={endpoints(p):differential(p,n+1) for p in forbidden(n+1)}
        assert {k:[(a,b,s%2) for a,b,s in v] for k,v in current.items()}=={k:[(a,b,s%2) for a,b,s in v] for k,v in future1.items()}
out={'literal_products':sum(ring_table(r,t) for r,t in product(range(2),repeat=2)),'path_types_through_length_12':dict(tests),'identified_differentials':list(range(2,10))}
print(json.dumps(out,indent=2))
