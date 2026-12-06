"""Check the two eigenideals, their product, and every small residue-field fibre."""
import json
from itertools import product
from sympy import Matrix, expand, groebner, symbols

x,y,z=symbols('x y z')
a,b=x-1,x+1
relation=x*x+y*z-1
normal_form=groebner([relation],x,y,z)
def zero(f):
    return normal_form.reduce(expand(f))[1]==0
sigma=Matrix([[x,y],[z,-x]])
eye=Matrix.eye(2)
assert all(zero(t) for t in sigma*sigma-eye)
for sign,generators in [(1,[(b,z),(y,-a)]),(-1,[(a,z),(y,-b)])]:
    for coords in generators:
        assert all(zero(t) for t in (sigma-sign*eye)*Matrix(coords))
assert zero(a*b+y*z)
assert expand(b-a)==2
fibres={}
for p in (2,3,5,7,11,13):
    total=0;rank_zero=[]
    for xx,yy,zz in product(range(p),repeat=3):
        if (xx*xx+yy*zz-1)%p:continue
        total+=1
        for sign in (1,-1):
            minors=[xx-sign,yy,zz,-xx-sign]
            if all(v%p==0 for v in minors):rank_zero.append([xx,yy,zz,sign])
    assert rank_zero==([[1,0,0,1],[1,0,0,-1]] if p==2 else [])
    fibres[str(p)]={'points':total,'zero_matrices':rank_zero}
print(json.dumps(fibres,indent=2))
