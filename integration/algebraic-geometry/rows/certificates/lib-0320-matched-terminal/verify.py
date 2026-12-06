"""Symbolic two-schedule identities, actual index ranges, and a forced positive terminal gap."""
from itertools import combinations,product
import json
from sympy import symbols,expand

p,t,z,D,b,w=symbols("p t z D b w", nonzero=True)
# t=p^a, z=p^(2M-2a). Each expression is Laurent in the displayed symbols.
def equal(a,b):
    assert expand(a-b)==0
prev_a=(p-1)*t/p*(p*z*D-b)
new_a=(p-1)*t*(z*D/p-b)
prev_b=(p-1)*t/p*(p**2*z-1)*w
new_b=(p-1)*t*(z-1)*w
equal(prev_a-new_a,(p-1)**2*t/p*(z*D+b))
equal(prev_b-new_b,(p-1)**2*t*(z+1/p)*w)
equal(prev_a-(t-1)*(z-1)*w-new_a,
      t*z/p*((p-1)**2*D-p*w)+(p-1)**2*t*b/p+(z+t-1)*w)
equal(prev_b-(t-1)*(p*z*D-b)-new_b,
      t*z*((p-1)**2*w-p*D)+p*z*D+(p-1)**2*t*w/p+(t-1)*b)
def check(p,q,v,g,E,w,b):
    D=(p+1)*E-b
    n=v+g-1;A=(p*p-1)*p**q*E
    H=(p-1)*p**(2*n)*D
    S=lambda j:p**(2*j+1)*D-b
    T=lambda h:(p**(2*h)-1)*w
    Atype=b<=(p-1)*E
    M=n if Atype else n-1
    def cap(a):
        if Atype:return (p-1)*p**(a-1)*(p**(2*M-2*a+1)*D-b)
        return (p-1)*p**(a-1)*(p**(2*M-2*a+2)-1)*w
    assert cap(1)<=(p-1)*S(n-1) and A+cap(1)<H
    forced=A-(p*p-1)*p**(q-1)*b
    assert 0<forced<A<cap(q)
    for a in range(1,q):
        j=M-a-1 if Atype else M-a
        h=M-a
        assert 0<=j<n and 1<=h<=n
        x,y=S(j),T(h)
        assert Atype==(x<y)
        assert cap(a+1)==(p-1)*p**a*min(x,y)
        assert cap(a)-(p**a-1)*max(x,y)>cap(a+1)
        assert cap(a)-cap(a+1)>A
        assert 0<A-(p*p-1)*p**a*b<A<cap(a+1)
    return Atype
counts=[0,0]; stages=0;boundary=0;rows=0
for pp,qq,extra,gg in product((5,7,11,17),(3,4,5,6,7,8,9,12,20,33),range(3),range(3,6)):
    for E in (pp-1,2*(pp-1),3*(pp-1)):
        choices=sorted(set(s for s in (E+1,E+2,2*E-1,2*E+1,(pp-1)*E-1,(pp-1)*E,(pp-1)*E+1,pp*E-2,pp*E-1) if s%pp and E<s<pp*E))
        for ww,bb in combinations(choices,2):
            branch=check(pp,qq,qq+extra,gg,E,ww,bb)
            counts[0 if branch else 1]+=1
            boundary+=bb==(pp-1)*E
            stages+=qq-1;rows+=1
print(json.dumps(dict(exact_symbolic_identities=4,parameter_sets=rows,
    A_branch=counts[0],B_branch=counts[1],branch_boundary_sets=boundary,
    scalar_transitions=stages,q_tested=[3,4,5,6,7,8,9,12,20,33]),indent=2))
