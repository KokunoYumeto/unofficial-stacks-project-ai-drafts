"""Independent arithmetic checks on the quartic order and the matrix detectors."""
from itertools import product
from sympy import Matrix, eye, zeros, diag, kronecker_product as kron, symbols, Poly
x=symbols('x')

def generated(matrices,p):
    n=matrices[0].rows
    basis={}
    def add(m):
        row=[int(x)%p for x in m]
        for j in sorted(basis):
            u=row[j];row=[(a-u*b)%p for a,b in zip(row,basis[j])]
        if not any(row):return False
        j=next(i for i,a in enumerate(row) if a)
        q=pow(row[j],-1,p);basis[j]=[(q*a)%p for a in row];return True
    products=[a*b for a,b in product(matrices, repeat=2)]
    queue=[eye(n)]
    for a in queue:
        if add(a):queue.extend((a*b).applyfunc(lambda v:v%p) for b in products)
    return len(basis)

for p in [2,3]:
    f=Poly(x**4-x-1,x,modulus=p)
    for deg in (1,2):
        for coeffs in product(range(p),repeat=deg):
            g=Poly(x**deg+sum(c*x**i for i,c in enumerate(coeffs)),x,modulus=p)
            assert not f.rem(g).is_zero
    print('quartic irreducible at',p)
J=diag(1,-1); U=Matrix([[0,1],[0,0]]); V=U.T
K3=[J,U,-V]
K5=[kron(J,J),kron(J,U),-kron(J,V),kron(U,eye(2)),kron(V,eye(2))]
for p in [2,3,5,7]:
    dims=[generated(m,p) for m in (K3,K5)]
    assert dims==[4,16]
    print('mod',p, 'even-product dimensions',dims)
