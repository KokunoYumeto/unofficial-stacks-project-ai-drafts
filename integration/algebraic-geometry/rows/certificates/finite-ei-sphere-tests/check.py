"""Evaluate the secondary indeterminacy on a periodically triangulated three-torus."""
from itertools import product,permutations
from math import gcd
import json
side=3
fundamental=[]
for origin in product(range(side),repeat=3):
    for axes in permutations(range(3)):
        vertices=[origin]
        for i in axes:
            v=list(vertices[-1])
            v[i]=(v[i]+1)%side
            vertices.append(tuple(v))
        sign=(-1)**sum(a>b for j,a in enumerate(axes) for b in axes[j+1:])
        fundamental.append((vertices,sign))

def winding(i,x,y):
    return int(x[i]==side-1 and y[i]==0)

triple={}
for i,j,k in product(range(3),repeat=3):
    total=0
    for (a,b,c,d),sign in fundamental:
        total+=sign*winding(i,a,b)*winding(j,b,c)*winding(k,c,d)
    expected=0 if len({i,j,k})<3 else (-1)**((i>j)+(i>k)+(j>k))
    assert total==expected
    triple[i,j,k]=total
count=0
for p in product(range(-3,4),repeat=3):
    indices=[]
    for a in range(3):
        indices.append(2*sum(t*triple[i,j,a] for (i,j),t in zip([(1,2),(2,0),(0,1)],p)))
    assert indices==[2*x for x in p]
    assert gcd(*indices)==2*gcd(*p)
    count+=1
print(json.dumps({'oriented_tetrahedra':len(fundamental),'triple_cup_products':len(triple),'primary_classes_with_stabilizer_tested':count},indent=2))
