"""Exact verification of the displayed integral matrices in the SA08 lifting audit."""
import json
from math import factorial
from sympy import Matrix, ZZ, factor, symbols
from sympy.matrices.normalforms import smith_normal_form

p,c,t,u,v=symbols('p c t u v')
# v stands for t^(p-1). The relations in the two matrices are multiples of t^p-pcu.
M=Matrix([[v,u],[-p*c,-t]])
N=Matrix([[t,u],[-p*c,-v]])
assert M*N==N*M==Matrix.eye(2)*(t*v-p*c*u)
# Five independent rows of the six-column secondary obstruction block.
block=Matrix([[0,-c,-c,0,0],[1,-1,0,0,0],[0,0,0,1,0],[0,0,0,0,1],[0,p*c,0,0,p]])
assert factor(block.det()+p*c**2)==0
minor=block[:4,[0,2,3,4]].det();assert minor==c
numeric={}
for prime in [3,5,7,11,13,17,19,23,29,31]:
    unit=factorial(prime-1)
    integer=block.subs({c:unit,p:prime}); assert int(integer.det())%(prime**2)!=0
    smith=[abs(int(z)) for z in smith_normal_form(integer,domain=ZZ).diagonal()]
    numeric[prime]={'four_minor':int(minor.subs(c,unit)),'det':int(integer.det()),'positive_p_valuations':[1 for z in smith if z%prime==0]}
    assert numeric[prime]['positive_p_valuations']==[1]
# For the first resolved dyadic lattice, Tc-2k+2h vanishes, and no second relation occurs.
d0=Matrix([[-1,2,0],[2,0,2],[0,2,1],[0,-2,-1],[0,0,0]])
ker=[int(x) for x in d0.nullspace()[0]*2]
assert ker==[-2,-1,2] and d0*Matrix(ker)==Matrix.zeros(5,1)
assert [abs(int(z)) for z in smith_normal_form(d0,domain=ZZ).diagonal() if z]==[1,1]
print(json.dumps({'matrix_factorization_scalar':'t*v-p*c*u','AL62_kernel':ker,'AL127_symbolic_determinant':'-p*c^2','AL127_four_minor':'c','odd_prime_blocks':numeric},indent=2))
