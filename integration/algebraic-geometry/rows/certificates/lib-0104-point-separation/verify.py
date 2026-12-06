"""Three finite-field point counts and the independent integral hyperplane identity."""
from itertools import product
import json


def count_three_field(modulus):
    degree = len(modulus)-1
    size=3**degree
    def unpack(x):
        return [(x//3**i)%3 for i in range(degree)]
    def encode(x):
        return sum((a%3)*3**i for i,a in enumerate(x))
    def add(x,y):
        return encode([a+b for a,b in zip(unpack(x),unpack(y))])
    def multiply(x,y):
        coeff=[0]*(2*degree-1)
        for i,a in enumerate(unpack(x)):
            for j,b in enumerate(unpack(y)):
                coeff[i+j]+=a*b
        for i in range(len(coeff)-1,degree-1,-1):
            for j,a in enumerate(modulus[:-1]):
                coeff[i-degree+j]-=coeff[i]*a
        return encode(coeff[:degree])
    squares=[multiply(x,x) for x in range(size)]
    assert all(any(multiply(a,b)==1 for b in range(size)) for a in range(1,size))
    total=squares.count(2)
    for x in range(size):
        xx=multiply(x,x); fourth=multiply(xx,xx); eighth=multiply(fourth,fourth)
        value=1
        for term in (xx,fourth,eighth):value=add(value,multiply(2,term))
        total+=squares.count(value)
    return total


counts=[count_three_field(p) for p in ([0,1],[1,0,1],[2,2,0,1])]
assert counts==[6,10,36]
traces=[3**n+1-pts for n,pts in enumerate(counts,1)]
coeff=[1]
for j in range(1,4):
    t=-sum(coeff[j-i]*traces[i-1] for i in range(1,j+1))
    assert t%j==0
    coeff.append(t//j)
poly=coeff+[3*coeff[2],9*coeff[1],27]
assert poly==[1,2,2,4,6,18,27]
# Norm of P(T) in Z[T]/(T^3-1) equals product of (1-alpha^3).
a,b,c=[sum(v for i,v in enumerate(reversed(poly)) if i%3==r) for r in range(3)]
jac27=a**3+b**3+c**3-3*a*b*c
assert jac27==25920
prime_to_three=jac27
while prime_to_three%3==0:prime_to_three//=3
e3=2+sum(w*w%3==(x**4+x**3+2*x*x+x+2)%3 for w,x in product(range(3),repeat=2))
e5=2+sum(w*w%5==(x**4+2*x**3+2*x*x-x-1)%5 for w,x in product(range(5),repeat=2))
assert (e3,e5,prime_to_three)==(5,8,320)
hyperplanes=[[v for v in range(16) if (v&m).bit_count()%2==0] for m in range(1,16)]
multiplicities=[sum(v in h for h in hyperplanes) for v in range(16)]
assert multiplicities==[15]+15*[7]
print(json.dumps(dict(F3_F9_F27_points=counts,elliptic_F3=e3,elliptic_F5=e5,
                      numerator_coefficients=poly,Jacobian_F27=jac27,
                      separating_degrees=[2*prime_to_three,2*e5],
                      hyperplane_multiplicities=multiplicities),indent=2))
