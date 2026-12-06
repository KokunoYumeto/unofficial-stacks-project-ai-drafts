"""Enumerate geometric Tate characters and fixed-lift Hodge types for the septic."""
from itertools import permutations, product
from collections import Counter
from fractions import Fraction
units=tuple(range(1,7))
positive={1,2,4}
alpha=(1,1,1,3,3,5)
def scale(k,a):return tuple(k*x%7 for x in a)
def hodge(a):return sum(a)//7-1
def opposite(a):
    c=Counter(a)
    return all(c[k]==c[7-k] for k in positive)
balanced={a for a in product(units,repeat=6) if sum(a)%7==0 and sum(j in positive for j in a)==3}
planes={a for a in balanced if opposite(a)}
exceptional={scale(j,a) for j in units for a in set(permutations(alpha))}
assert len(planes)==1860 and len(exceptional)==360
assert planes.isdisjoint(exceptional) and planes|exceptional==balanced
assert all(hodge(scale(k,a))==2 for a in planes for k in units)
assert [hodge(scale(k,alpha)) for k in units]==[1,2,1,3,2,3]
assert all(len({scale(k,a) for k in (1,2,4)})==3 for a in balanced)
diagonal={s for s in units if all(hodge(scale(k,alpha))+hodge(scale(k*s,alpha))==4 for k in units)}
assert diagonal=={6}
print(len(planes),len(exceptional),len(planes)//3,len(exceptional)//3,sorted(diagonal))
