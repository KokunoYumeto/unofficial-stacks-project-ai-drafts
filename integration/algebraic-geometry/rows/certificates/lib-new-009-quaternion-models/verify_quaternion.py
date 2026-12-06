"""Exact local, Jordan and matrix checks. Mathematical argument covers all primes."""
import json
from sympy import Matrix, eye, diag, kronecker_product as kron, Rational, Poly, symbols, factor, invert, primerange
from math import isqrt
x=symbols('x')
G0=Matrix([[2,-1],[-1,2]]);G=diag(G0,G0)
zeta=Matrix([[0,-1],[1,-1]])
I0=eye(2)+2*zeta
conj=Matrix([[1,-1],[0,-1]])
I=diag(I0,I0);F1=diag(conj,conj)
F2=Matrix.vstack(Matrix.hstack(Matrix.zeros(2),-conj),Matrix.hstack(conj,Matrix.zeros(2)))
def evalmatrix(poly,M):
    ret=Matrix.zeros(M.rows)
    for a in poly.all_coeffs():ret=ret*M+a*eye(M.rows)
    return ret
def semisimple(poly):
    P=Poly(poly,x,domain='QQ');s=P.sqf_part();v=Poly(x,x,domain='QQ')
    steps=0
    while not s.compose(v).rem(P).is_zero:
        den=s.diff().compose(v).rem(P);v=(v-s.compose(v)*invert(den,P)).rem(P);steps+=1
    return v,steps

def run():
    goods=0
    assert G.det()==9 and I*I==-3*eye(4) and I.T*G==-G*I
    for f,p in ((F1,(x**2-1)**2),(F2,(x*x+1)**2)):
        assert f.T*G*f==G and f*I==-I*f and factor(f.charpoly(x).as_expr()-p)==0
    for prime in primerange(3,257):
        sol=next((a,b) for a in range(prime) for b in range(prime) if (1+a*a+b*b)%prime==0)
        assert any(sol);goods+=1
    t=1
    for k in range(3,161):
        if (3*t*t+5)%(1<<(k+1)):t+=1<<(k-1)
        assert (3*t*t+5)%(1<<(k+1))==0
    assert {((a*a+b*b)%4) for a in range(4) for b in range(4)}=={0,1,2}
    assert {(a*a+b*b)%4 for a in range(4) for b in range(4) if a%2 or b%2}=={1,2}
    # Test the primary-squarefree polynomial on repeated algebraic eigenvalues with real Frobenius purity.
    n=0;maximum=0
    for t in (2,3,5,7,9,12):
        co,si=Rational(t*t-1,t*t+1),Rational(2*t,t*t+1)
        rot=Matrix([[co,-si],[si,co]])
        F=kron(F2,rot);U=kron(I,eye(2));P=Poly(F.charpoly(x).as_expr(),x).sqf_part()
        # Triangular nonlinear part of size 2; transpose inverse can be paired to get an isometry.
        A=Matrix.vstack(Matrix.hstack(F,F),Matrix.hstack(Matrix.zeros(8),F))
        U2=diag(U,U);q,steps=semisimple(P.as_expr()**2);maximum=max(maximum,steps)
        S=evalmatrix(q,A);assert S==diag(F,F) and U2*S==-S*U2
        Z=S-S.inv();C=Z**2
        assert Z.det()!=0 and Z*U2==-U2*Z
        assert C==(-4*co**2)*eye(16) and (-4*co**2)<0;n+=1
    # Both endpoint roots give z=0, while nonreal roots of unity +/-i give c=-4.
    assert F1-F1.inv()==Matrix.zeros(4) and (F2-F2.inv())**2==-4*eye(4)
    return dict(odd_prime_norm_certificates=goods,dyadic_sqrt_modulus_power=161,definite_gram_determinant=9,nonsemisimple_quaternion_cases=n,Hensel_Newton_steps_needed=maximum,p2_involution_obstruction_mod4=True)

if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
