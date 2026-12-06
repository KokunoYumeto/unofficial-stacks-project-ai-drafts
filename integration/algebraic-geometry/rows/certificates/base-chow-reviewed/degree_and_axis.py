"""Integral projector and primitive product-axis identities used by the Chow and intersection reviews."""
from sympy import I,Matrix,eye,expand,ones,symbols
from math import isqrt
import json

eigen=[]
for j in range(5):
    ie=I**j*(-I)**(4-j);s=(1+I)**j*(1-I)**(4-j);eigen.append(int(expand((1+ie)*(4-s))))
assert eigen==[16,0,0,0,16];assert expand((2+I)**4)==-7+24*I
assert isqrt(4608**2+6144**2)**2==4608**2+6144**2
cost=8*isqrt(4608**2+6144**2);assert cost==61440
x=symbols('x');reps=0
for r in range(2,25):
    inv=sum((-1)**j*(j+1)*x**j for j in range(r+1))
    ident=expand((1+x)**2*inv-1);assert all(ident.coeff(x,j)==0 for j in range(r+1));reps+=1
    # No characteristic assumption enters the coefficient calculation. Numeric tests are over Q.
    for degree in range(3,9):
        for n in range(1,degree+1):
            mat=degree*eye(n)-ones(n)
            assert mat.det()==(degree-n)*degree**(n-1)
            assert mat.rank()==n-(degree==n)
a,b=1,0;pell=[]
for n in range(1,16):
    a,b=2*a+5*b,a+2*b;assert a*a-5*b*b==(-1)**n;pell.append(a*a)
print(json.dumps({'gaussian_projector_eigenvalues':eigen,'extraction_constant':cost,'principal_even_odd_cost':[cost*48**2,cost*192**2],'truncated_inverse_degrees':reps,'F5_graph_projection_coords':pell},indent=2))
