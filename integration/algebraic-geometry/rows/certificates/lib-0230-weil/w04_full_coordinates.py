"""Independently compare the projector and six graphs in the integral exterior lattice."""
from itertools import combinations
from functools import reduce
from math import gcd
import json
from sympy import Matrix,diag,eye

coords=list(combinations(range(8),4))
def matrix(z):
    a,b=z
    return Matrix([[a,-b],[b,a-b]])
def conjugate(z):
    a,b=z
    return (a-b,-b)
def scalar(z):
    return diag(matrix(z),matrix(z),matrix(conjugate(z)),matrix(conjugate(z)))
def equations(a,b):
    return (-diag(matrix(a),matrix(b))).row_join(eye(4))
def four_form(mat):
    return [int(mat[:,inds].det()) for inds in coords]
def add(X,Y):return [x+y for x,y in zip(X,Y)]
def sub(X,Y):return [x-y for x,y in zip(X,Y)]
def times(k,X):return [k*x for x in X]
def cup(X,Y):
    total=0
    for inds,a in zip(coords,X):
        comp=tuple(i for i in range(8) if i not in inds)
        sign=(-1)**sum(j<i for i in inds for j in comp)
        total+=a*Y[coords.index(comp)]*sign
    return total
one=(1,0);om=(0,1);om2=(-1,-1)
def minus(z):return (-z[0],-z[1])
graphs=[(one,minus(om)),(one,minus(om2)),(om,minus(one)),(minus(om),minus(om)),(minus(om2),minus(one)),(minus(om2),minus(om2))]
classes=[four_form(equations(a,b)) for a,b in graphs]
target=[sum(v[:3])-sum(v[3:]) for v in zip(*classes)]
standard=equations(one,one);R=scalar(om);S=scalar((1,2))
def projector_part(T):
    return sub(sub(times(2,four_form(standard*T)),four_form(standard*R*T)),four_form(standard*R**2*T))
assert add(times(9,projector_part(eye(8))),projector_part(S))==times(18,target)
theta2=[2 if all((j//2)*2 in I and (j//2)*2+1 in I for j in I) else 0 for I in coords]
degrees=[cup(theta2,c) for c in classes]
assert degrees==[8]*6 and cup(theta2,target)==0 and cup(target,target)==18
assert reduce(gcd,target)==1
print(json.dumps({'orientation':list(range(8)),'graph_degrees':degrees,'target_gcd':reduce(gcd,target),'target_square':cup(target,target),'target_polarization_degree':cup(theta2,target),'plucker_coordinates_of_3w':target},indent=2))
