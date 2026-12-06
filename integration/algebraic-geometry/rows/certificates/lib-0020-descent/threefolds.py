"""Verify the rational factors, the local residue tests, and the two low multiplicity profiles."""
from math import isqrt,gcd
import json
from sympy import Poly, symbols

t=symbols('t')
p0=Poly(t**6-24*t**3+512,t)
p1=Poly(t**12+24*t**9+64*t**6+12288*t**3+262144,t)
assert p0.is_irreducible and p1.is_irreducible
assert p0*p1==Poly(t**18+23040*t**9+134217728,t)
assert 12**2+23*4**2==512
assert Poly(t**6+t**3+1,t,modulus=2).is_irreducible
p=163
assert all(p%q for q in range(2,isqrt(p)+1))
roots=[r for r in range(p) if (r*r+23)%p==0]
values=[(818+399*r)%p for r in roots]
norm=818**2+23*399**2
discriminants=[4*p-23*y*y for y in range(isqrt(4*p//23)+1)]
assert roots==[38,125] and values==[6,0] and norm==p**3 and all(isqrt(s)**2!=s for s in discriminants)
assert pow(35,3,p)==6 and pow(6,27,p)==1 and pow(6,9,p)==58
periods=[pow(2,e,9) for e in range(1,7)]
assert periods==[2,4,8,7,5,1]
def generators(p,a):
    if gcd(a,9)==9:return [1]
    return [2,3] if p==2 and gcd(a,9)==3 else [3]
samples={}
for char in [2,163]:
    for exponent in range(1,10):
        gens=generators(char,exponent)
        reachable={0}
        for i in range(19):
            if i in reachable:reachable.update(i+m for m in gens)
        attained=sorted(i for i in reachable if i<=18)
        if char==2:
            expected=[r for r in range(19) if r%3==0 or exponent%9==0 or (r>=2 and exponent%3==0)]
        else:expected=[r for r in range(19) if r%3==0 or exponent%9==0]
        assert attained==expected
        samples[f'{char}^{exponent}']=gens
print(json.dumps(dict(characteristic_two_factors=[str(p0.as_expr()),str(p1.as_expr())],
                      order_of_two_mod_9=periods,p=p,quadratic_roots=roots,eta_residues=values,
                      eta_norm=norm,norm_form_tests=discriminants,cube_of_35=pow(35,3,p),
                      ninth_power_of_6=pow(6,9,p),generators_for_exponents_1_to_9=samples),indent=2))
