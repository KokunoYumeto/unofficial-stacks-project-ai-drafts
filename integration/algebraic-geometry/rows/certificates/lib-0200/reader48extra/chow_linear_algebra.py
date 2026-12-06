"""Finite independent tests of the integral Chow lattice and two intersection coefficients."""
from itertools import product
from math import comb
from sympy import Matrix, zeros
def cubic(value):
    # 0 = 1, 1 = hyperplane of plane blowup, 2..7 exceptional, 8 = point.
    # On the cubic the chosen ample class is 3H−sum E_i.
    if value==0:
        return [(1,3)]+[(i,-1) for i in range(2,8)]
    if value==1:
        return [(8,3)]
    if 2<=value<=7:
        return [(8,1)]
    return []
def basis(m,s,j):
    degrees=[0]+[1]*7+[2]
    return [(t,*v) for t in range(m+1) for v in product(range(9),repeat=s)
            if t+sum(degrees[d] for d in v)==j]
def matrix(m,s,j):
    dom=basis(m,s,j);ran=basis(m,s,j+1);ix={v:i for i,v in enumerate(ran)}
    result=zeros(len(ran),len(dom))
    for col,v in enumerate(dom):
        if v[0]<m:
            result[ix[(v[0]+1,*v[1:])],col]+=1
        for k in range(1,s+1):
            for value,coeff in cubic(v[k]):
                result[ix[(*v[:k],value,*v[k+1:])],col]+=coeff
    return result
for s in [1,2]:
    for m in [0,1,2]:
        b=matrix(m,s,s-1);b2=matrix(m,s,s)*b
        assert b.rank()==b.cols and b2.rank()==b.cols
        print(f's={s}, m={m}, b and b² injective on rank {b.cols}')
for r in range(2,61):
    norm=sum(comb(r+1,r-j)*(-2)**j for j in range(r+1))
    assert norm==(1+(-1)**r)//2
    assert 2*(norm-(1-norm))==2*(-1)**r
print('primitive middle quadric square verified for r=2,...,60')
g=Matrix([[4,1],[1,-2]])
assert (Matrix([[0,1]])*g*Matrix([-1,4]))[0]==-9
print('quartic line pairing with 4D−H equals −9')
