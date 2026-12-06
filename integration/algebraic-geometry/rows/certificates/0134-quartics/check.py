"""Point counts and Picard group orders of the two pointed plane quartics."""
from collections import Counter
from itertools import product
from sympy import Poly, symbols
from fractions import Fraction


def field(p, d):
    x = symbols("x")
    for lower in product(range(p), repeat=d):
        if Poly(x**d + sum(a*x**i for i,a in enumerate(lower)), x, modulus=p).is_irreducible:
            break
    elements = list(product(range(p), repeat=d))
    def add(a, b):
        return tuple((u+v)%p for u,v in zip(a,b))
    def multiply(a,b):
        coeffs = [0]*(2*d-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b):
                coeffs[i+j] += u*v
        for k in range(2*d-2,d-1,-1):
            for i,u in enumerate(lower):
                coeffs[k-d+i] -= coeffs[k]*u
        return tuple(c%p for c in coeffs[:d])
    def fourth(a):
        square=multiply(a,a)
        return multiply(square,square)
    return elements,add,fourth


def check(p, sign, expected):
    traces = []
    counts = []
    for d in (1,2,3):
        elements,add,fourth=field(p,d)
        multiplicity=Counter(fourth(t) for t in elements)
        target=((-sign)%p,) + (0,)*(d-1)
        minus_one=(p-1,)+(0,)*(d-1)
        affine=sum(c1*c2 for a,c1 in multiplicity.items()
                         for b,c2 in multiplicity.items() if add(a,b)==target)
        points=affine+multiplicity[minus_one]
        counts.append(points)
        traces.append(p**d+1-points)
    # Three elementary symmetric functions from the power sums; the other
    # half of a genus-three numerator is forced by the functional equation.
    coeffs=[Fraction(1)]
    for k in range(1,4):
        coeffs.append(-sum(traces[i-1]*coeffs[k-i] for i in range(1,k+1))/k)
    full=coeffs+[coeffs[2]*p,coeffs[1]*p**2,p**3]
    assert all(int(y)==y for y in full)
    assert sum(full)==expected
    print(f"q={p}, N1,N2,N3={counts}, coefficients={list(map(int,full))}, #J(F_q)={expected}")


if __name__=="__main__":
    check(3,1,64)
    check(5,-1,256)
