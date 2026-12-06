"""Integral resultants and explicit common-zero witnesses for the Fermat model."""
from functools import reduce
from math import gcd, prod
from sympy import Matrix, symbols, resultant, Poly, ZZ, factorint

A = [Matrix(b) for b in (
    [[-3,-5,5],[-3,-5,-2],[-5,3,-3],[5,1,-3]],
    [[-4,4,-1],[3,5,2],[-5,0,-1],[0,2,-5]],
    [[0,-1,-1],[0,-2,4],[-1,1,-4],[-5,-1,-3]],
    [[0,-4,1],[-5,-4,-4],[-1,5,1],[4,2,5]]
)]
col = [Matrix([list(v[:,i]) for v in A]) for i in range(3)]
bad = [2,3,41,359,568441,2182073381,112130535060961,3489639965855033,
       8201830412285849506763495363,318103221306541546601195325743,
       18962527601233271905304504065678860329726074232379116719]
def B(z):
    return sum((c*v for c,v in zip(z,col)),Matrix.zeros(4))
def base_digit_block(s):
    return reduce(lambda a,b:10**22*a+int(b),s.split(),0)
b=prod(bad[-5:])
u=base_digit_block("9775929557 5498909824067836438681 3661668792228888998135 3406188856567062160807 2407011390672166494312 4015434852273714047907 5544111450920816037964")
v=base_digit_block("11705052861 0898625246044601372827 1976754671812468001118 5625603349996399517753 7120246899039459653225 1744048247178728074137 5112012226472131290446")
for m,z,j in [(2,(0,1,1),0),(3,(1,-1,1),1),(41,(1,14,0),0),
              (359,(-4,108,1),0),(568441,(113722,-141093,1),0),
              (2182073381,(510728128,-863960729,1),0),(b,(u,v,1),0)]:
    M=B(z)
    w=list(M.adjugate()[:,j])
    assert gcd(m,*w)==gcd(m,*z)==1
    assert sum(a**4 for a in w)%m==sum(a**4 for a in z)%m==0
    assert all(x%m==0 for x in M*Matrix(w))
print("All seven integral witness substitutions passed.",flush=True)
def certified_prime(n, seen):
    if n in seen:return
    factors=factorint(n-1)
    assert prod(p**k for p,k in factors.items())==n-1
    for p in factors:certified_prime(int(p), seen)
    a=2
    while pow(a,n-1,n)!=1 or any(gcd(pow(a,(n-1)//p,n)-1,n)!=1 for p in factors):
        a+=1
        assert a<n
    seen.add(n)
seen={2}
for n in bad:certified_prime(n,seen)
print('Lucas primality certificates rederived for all eleven numbers.',flush=True)
x,y=symbols('x y')
values=[]
for z,origins,cols in [((x,y,1),(1,y,0),range(4)),((x,1,y),(1,0,y),range(1))]:
    mat=B(z)
    det=mat.det().expand()
    F=sum(t**4 for t in z)
    at_inf=resultant(B(origins).det(),sum(t**4 for t in origins),y)
    first=Poly(resultant(det,F,y),x,domain=ZZ)
    adj=mat.adjugate()
    for j in cols:
        P=sum(t**4 for t in adj[:,j])
        second=Poly(resultant(F,P,y),x,domain=ZZ)
        values.append(int(at_inf*first.resultant(second)))
        print('Resultant product',len(values),'verified.',flush=True)
assert abs(gcd(*values))==2**33*3**25*41**2*359*568441*2182073381*b
print('The gcd gives exactly the stated 11-prime support.')
