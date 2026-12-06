"""Compute example weight polygons directly from the kernels of exterior derivations."""
from fractions import Fraction
from itertools import combinations
from sympy import Matrix
def kernel_weights(strings):
    weights=[]
    successors=[]
    for centre,length in strings:
        start=len(weights)
        for j in range(length):
            weights.append(centre+length-1-2*j)
            successors.append(start+j+1 if j+1<length else None)
    k=[0]
    for r in range(1,len(weights)+1):
        basis=list(combinations(range(len(weights)),r))
        grouped={}
        for wedge in basis:
            grouped.setdefault(sum(weights[i] for i in wedge),[]).append(wedge)
        for w,src in sorted(grouped.items(),reverse=True):
            dst=grouped.get(w-2,[])
            if not dst or len(src)>len(dst):
                k.append(w);break
            indices={a:i for i,a in enumerate(dst)}
            mat=Matrix.zeros(len(dst),len(src))
            for j,wed in enumerate(src):
                for t,i in enumerate(wed):
                    ni=successors[i]
                    if ni is None or ni in wed:continue
                    # The successor is the next consecutive basis vector in its string.
                    out=wed[:t]+(ni,)+wed[t+1:]
                    mat[indices[out],j]+=1
            if mat.rank()<len(src):
                k.append(w);break
    return k
def concave_slopes(k):
    hull=[]
    slope=lambda a,b:Fraction(k[b]-k[a],b-a)
    for i in range(len(k)):
        while len(hull)>1 and slope(hull[-2],hull[-1])<=slope(hull[-1],i):
            hull.pop()
        hull.append(i)
    return [slope(a,b) for a,b in zip(hull,hull[1:]) for _ in range(b-a)]
for case in [[(1,2),(1,2)],[(3,3),(0,2),(-1,1)],[(2,2),(0,3),(1,2)],[(0,1),(0,4)],[(2,1),(-2,1)],[(4,3),(4,2),(1,2)]]:
    k=kernel_weights(case)
    slopes=concave_slopes(k)
    expected=sorted([c for c,l in case for _ in range(l)],reverse=True)
    assert slopes==expected
    lengths={l for _,l in case}
    assert max(Fraction(k[i],i) for i in lengths)==max(expected)
    print(case,k,[int(x) for x in slopes])
