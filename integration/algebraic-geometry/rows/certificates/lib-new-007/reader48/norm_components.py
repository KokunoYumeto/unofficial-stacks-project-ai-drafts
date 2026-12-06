"""Reduced-trace discriminant and explicit field-valued norm component groups."""
from itertools import product
from sympy import Matrix, Rational, diag
q = Rational(1,2)
# Coordinates of 1,e=(1+j)/2,i,ei=(i-k)/2 in 1,i,j,k.
basis=Matrix([[1,q,0,0],[0,0,1,q],[0,q,0,0],[0,0,0,-q]])
gram=basis.T*diag(2,-2,-6,-6)*basis
assert abs(gram.det())==9
def test_group(m,split):
    elements=list(product(range(m), range(2 if split else 1), range(2)))
    def mult(a,b):
        x,u,e=a
        y,v,f=b
        if e:
            if split:
                v=(v+y)%2
            else:
                y=(3*y)%m
        return ((x+y)%m,(u+v)%(2 if split else 1),e^f)
    identity=(0,0,0)
    assert all(mult(mult(a,b),c)==mult(a,mult(b,c)) for a,b,c in product(elements,repeat=3))
    inverses={a:next(b for b in elements if mult(a,b)==mult(b,a)==identity) for a in elements}
    comm={mult(mult(a,b),mult(inverses[a],inverses[b])) for a,b in product(elements,repeat=2)}
    assert len(comm)==2
    return len(elements)
assert test_group(4,False)==8
assert test_group(8,True)==32
print('Reduced trace determinant has absolute value 9; ramified finite-field groups have orders 8,32, both with commutator of order 2.')
