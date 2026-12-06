"""Recover the five cross-component edges and their three balanced directions."""
import collections
import json
# Reduced words on 1=x, 2=y.
def reduce(word):
    result=[]
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)
def inverse(word):
    return tuple(-i for i in reversed(word))
def exponents(word):
    return word.count(1)-word.count(-1),word.count(2)-word.count(-2)
x=(1,);y=(2,);z=(-2,-1);identity=()
maps=[
    (x,y,identity,z,identity,identity),
    (x,identity,y,identity,z,identity),
    (identity,x,y,identity,identity,z),
    (identity,identity,identity,x,y,z),
    (x,y,z,z,reduce(inverse(z)+y+z),x),
]
pairs=[((3,),(5,)),((0,1),(4,5)),((0,),(3,)),((0,),(3,4)),((1,3),(5,))]
edges=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]+[(i,4) for i in range(4)]
zero_edges=[]
for pair in pairs:
    components=[]
    for mi,images in enumerate(maps):
        u,v=(reduce(sum((images[i] for i in indices),())) for indices in pair)
        if not reduce(u+v+inverse(u)+inverse(v)):
            continue
        a,b=exponents(u);c,d=exponents(v);det=a*d-b*c
        assert abs(det)==1
        coordinates=[]
        for q,t in [(1,1),(1,-2),(-2,1)]:
            m,n=(d*q-b*t)//det,(a*t-c*q)//det
            vals=[m*exponents(word)[0]+n*exponents(word)[1] for word in images]
            assert sum(vals)==0
            vals+=[-sum(vals[j] for j in range(6) if i in edges[j]) for i in range(4)]
            coordinates.append(vals)
        components.append((mi,coordinates))
    assert len(components)==2
    zeros=[]
    for a,b in zip(components[0][1],components[1][1]):
        coeff=list(zip(a,b));idx=coeff.index((0,0))
        assert sorted(coeff)==sorted([(0,0),(-2,-2),(-2,0),(0,-2),(1,0),(1,0),(0,1),(0,1),(1,1),(1,1)])
        zeros.append(edges[idx])
    assert len(set(zeros))==1
    zero_edges.append(''.join(str(i+1) for i in zeros[0]))
assert zero_edges==['15','23','45','34','12']
print(json.dumps({'zero_edges':zero_edges,'directions_per_pair':3,'ordered_component_cases':30}))
