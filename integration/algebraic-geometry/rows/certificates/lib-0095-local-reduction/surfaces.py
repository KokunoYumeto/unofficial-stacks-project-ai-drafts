"""Direct finite-field counts, class polynomials, and exact cubic local solubility."""
from cypari import pari
from itertools import product
import json
import re

def emit(*args):
    print(json.dumps(args,separators=(",",":")))

def trace_sums(p):
    chi = [0]+[-1]*(p-1)
    for n in range(1,p): chi[n*n%p] = 1
    sums = [0,0,0,chi[6%p]]
    inv4 = pow(4,-1,p)
    for t in range(p):
        d = t*(t-1)
        for j,(a,b) in enumerate(((0,16*d*d),(-d,0),(0,-1728*t*t*(t-1728)**3),(-3*t**3*(t-1)*inv4,t**4*(t-1)**2*inv4))):
            sums[j] -= sum(chi[((n*n+a)*n+b)%p] for n in range(p))
    assert sums == [-p*(1+chi[-3]),-p*(1+chi[-1]),-p*(1+chi[-3]),-p]
    emit("traces",p,sums)

for p in list(map(int,pari.primes([5,199]))): trace_sums(p)

for d in [-7,-8,-11,-12,-16,-19,-27,-28,-43,-67,-163]:
    j = -int(pari.polclass(d).polcoef(0))
    a = [list(map(int,row)) for row in pari.factor(abs(j)).mattranspose()]
    b = [list(map(int,row)) for row in pari.factor(abs(j-1728)).mattranspose()]
    assert all(e%3==0 for p,e in a if p>=5)
    assert all(e%4 in [0,1,2] for p,e in b if p>=5)
    emit("cm",d,j,[p for p,e in b if p>=5 and e%4==1],[p for p,e in b if p>=5 and e%4==2])

def soluble(coeffs):
    powers = [int(pari.valuation(c,3)) for c in coeffs]
    r = next((e for e in range(3) if sum(v%3==e for v in powers)>=2),None)
    if r is None:return False
    a = [c//3**v * 3**((v-r)%3) for c,v in zip(coeffs,powers)]
    cubes = {x**3%27 for x in range(27)}
    return any( all([a[j]%3!=0]) and any((a[j]+a[(j+1)%3]*x+a[(j+2)%3]*y)%27==0 for x,y in product(cubes,repeat=2)) for j in range(3))

for a,b in product(range(3),repeat=2):
    D = 3**a * 2**b
    image=[]
    for v,w in product(range(3),repeat=2):
        t = 3**v * 2**w
        if soluble([-t*t,1,-8*D*t]): image.append([v,w])
    expected = [(v,w) for v,w in product(range(3),repeat=2) if (a==0 and v==0 and (b!=0 or w==0)) or a==1 or (a==2 and (a*w-b*v)%3==0)]
    assert image==[list(i) for i in expected]
    emit("kummer3",a,b,image)
