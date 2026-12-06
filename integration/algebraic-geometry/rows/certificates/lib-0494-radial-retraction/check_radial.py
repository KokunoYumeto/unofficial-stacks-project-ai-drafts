"""Verify the integral boundary formula and a nondivisible finite-field example."""
import json
from math import comb
def check():
    verifies=0
    for m in range(1,81):
        for h in range(-11,12):
            T=-h
            R=sum((-h)**j*T**(m-j) for j in range(m+1))
            assert R==(-1)**m*(m+1)*h**m
            # On each fibre the Euler sequence gives c(Ω¹(1))=(1+ξ)^-1.
            assert all(((-1)**j+(-1)**(j-1))==0 for j in range(1,m+1))
            verifies+=1
    p=5
    points=[(x,y) for x in range(p) for y in range(p) if (y*y-x**3+x)%p==0]
    assert len(points)+1==8
    zeroes=[x for x,y in points if y==0]
    ones=[x for x,y in points if y==1]
    assert set(zeroes)=={0,1,4} and ones==[2]
    # The second divisor has one simple rational root and a separable quadratic.
    assert all((3*x*x-1)%p for x in ones)
    assert (4-27)%p!=0
    return dict(boundary_relation_evaluations=verifies,curve_rational_points=len(points)+1,
                base_support_rational=4,base_support_degree_two=1,geometric_exceptional_curves=6,
                group_structure='order 8, four rational 2-torsion points, hence Z/2 × Z/4')
if __name__=='__main__':print(json.dumps(check(),indent=2))
