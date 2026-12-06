"""Exact exchanging-block calculations and Frobenius-fixed cycle ranks."""
import itertools
import json
import sympy as sp


def selected():
    T = sp.symbols('T')
    count=0
    for r in range(1,5):
        for values in itertools.combinations(range(2,8),r):
            for determinant in (-3,-1,1,2):
                blocks = [sp.Matrix([[0,t],[1,0]]) for t in values]
                scalar = sp.Integer(determinant)/sp.prod(-t for t in values)
                A = sp.diag(scalar,*blocks)
                assert A.det()==determinant
                n=A.rows
                S=sp.Matrix.vstack(sp.Matrix.hstack(sp.zeros(n),A),
                                   sp.Matrix.hstack(A.inv().T,sp.zeros(n)))
                polynomial=(T**2-1)*sp.prod((T**2-t)*(T**2-sp.Rational(1,t)) for t in values)
                assert S.charpoly(T).as_poly()==sp.Poly(polynomial,T)
                assert (S-sp.eye(2*n)).nullspace().__len__()==1
                assert (S+sp.eye(2*n)).nullspace().__len__()==1
                count+=1
    return count


def cycles():
    F=sp.diag(1,-1)
    U=sp.Matrix([[0,-3],[1,0]])
    G=(-sp.eye(2)+U)/2
    assert G**3==sp.eye(2) and F*G*F==G**2
    for b in (-5,-1,1,7):
        Q=b*sp.diag(1,3)
        assert U.T*Q==-Q*U and G.T*Q*G==Q and F.T*Q*F==Q
    triple=sp.Matrix([[1,0,0],[0,0,1],[0,1,0]])
    count=0
    for m,s,d0,d1 in itertools.product((0,2),(-1,1),(0,1),(0,1)):
        blocks=[triple]*m+[sp.Matrix([[s]])]*d0+[F]*d1
        H=sp.diag(*blocks)
        assert H.shape==(3*m+d0+2*d1,)*2 and H**2==sp.eye(H.rows)
        assert H.rows-(H-sp.eye(H.rows)).rank()==2*m+(s==1)*d0+d1
        count+=1
    return count

if __name__=='__main__':
    print(json.dumps(dict(exact_exchange_models=selected(),cycle_degree_and_rank_cases=cycles(),
                          verification='rational characteristic polynomial, both eigenspaces, Gram symmetry and fixed dimensions'),
                     indent=2,sort_keys=True))
