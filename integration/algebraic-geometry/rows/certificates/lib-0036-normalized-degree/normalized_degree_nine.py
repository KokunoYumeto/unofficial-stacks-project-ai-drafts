"""Finite arithmetic for the normalized-generator degree-nine example.
Run with Python 3. The assertions check every reduced binary quadratic form,
the two separate splitting roots, both cube norms, and their distinct reduced
ideal-form classes. The short Kummer proof is stated after the output.
"""
from math import gcd, isqrt

D = -4027
C = (1-D)//4
assert D % 4 == 1 and all((-D) % r for r in range(2,isqrt(-D)+1))
forms = []
for a in range(1, isqrt((-D)//3)+1):
    for b in range(-a, a+1):
        c, rem = divmod(b*b-D,4*a)
        if rem or c<a or gcd(a,gcd(b,c))!=1: continue
        if (abs(b)==a or a==c) and b<0: continue
        forms.append((a,b,c))
expected = [(1,1,1007),(13,-9,79),(13,9,79),(17,-11,61),
            (17,11,61),(19,-1,53),(19,1,53),(29,-27,41),(29,27,41)]
assert forms==expected
for p,t,u in [(13,5,34),(17,6,62)]:
    assert (t*t-t+C)%p==0 and (2*t-1)%p!=0
    assert (u+t)%p==0 and (u+1-t)%p!=0
    assert u*u+u+C==p**3
    b=1-2*t
    assert (p,b,(b*b-D)//(4*p)) in forms
    print("p, root of omega, gamma constant term, norm:",p,t,u,p**3)
print("reduced forms:", forms)
