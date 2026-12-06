"""Independent integer and F3 checks of Q25 Propositions 3.1, 8.2 and Theorem 4.2."""
from itertools import product
import json
import sympy as s

def finite():
    P=s.Matrix([[0,1],[0,0]])
    key=lambda A:tuple(int(q)%3 for q in A)
    zero=(0,)*4
    A=[s.Matrix(2,2,m) for m in product(range(3), repeat=4)]
    anti={key(H) for H in A if key(P*H+H*P)==zero}
    brackets={key(H*P-P*H) for H in A}
    annihil={key(H) for H in A if key(P*H)==key(H*P)==zero}
    assert anti==brackets=={(a,b,0,(-a)%3) for a,b in product(range(3), repeat=2)}
    assert annihil=={(0,b,0,0) for b in range(3)}
    return dict(enumerated=len(A),anticommutator=len(anti),commutator=len(brackets),both_annihilators=len(annihil))

def cubic():
    t,x,z=s.symbols('t x z')
    U=s.Matrix(3,3,lambda i,j:s.Symbol('uvw'[i]+str(j+1)))
    v=[tuple(U.col(i)) for i in range(3)]
    def r(q):
        u,a,b=q; R=s.zeros(6);R[0,1:3]=s.Matrix([[a,b]])
        R[1:3,3:5]=s.Matrix([[x*b,z*b],[-x*a,-z*a]])
        R[3:5,5]=s.Matrix([a,b]);return R
    def c(q,Q):
        u,a,b=q;w,A,B=Q; C=s.zeros(6)
        C[0,3:5]=s.Matrix([[-u*B+b*w,u*A-a*w]])
        C[1:3,5]=s.Matrix([-b*w,a*w]);return C
    Fs=[t*u+x*a+z*b for u,a,b in v]
    q,Q=v[:2];u,a,b=q;w,A,B=Q
    vproof=s.zeros(6);vproof[0,3:5]=s.Matrix([[Fs[0]*B-b*Fs[1],a*Fs[1]-Fs[0]*A]])
    vproof[1:3,5]=s.Matrix([b*Fs[1],-a*Fs[1]])
    assert (r(q)*r(Q)-t*c(q,Q)-vproof).applyfunc(s.expand)==s.zeros(6)
    d=(r(v[0])*c(v[1],v[2])-c(v[0],v[1])*r(v[2])).applyfunc(s.expand)
    expected=s.zeros(6);expected[0,5]=-U.det()
    assert d==expected
    return dict(nonzero_entry='row 1, column 6',terms=str(d[0,5]),primitive_coefficients=sorted(set(s.Poly(d[0,5]).coeffs()),key=int))
if __name__=='__main__':print(json.dumps(dict(rank_two=finite(),rank_six=cubic()),indent=2,default=int))
