"""Independently test nilpotent projector lifting over Q[T]/(T(T-2)(T+3))^N."""
from sympy import Poly, Rational, Symbol, binomial, lcm
import json
from pathlib import Path
t=Symbol('t')
Q=lambda x:Poly(x,t,domain='QQ')
roots=(0,2,-3)
P=Q(t*(t-2)*(t+3))
D=30
data=[]
for n in range(1,11):
    den=2*n-1
    s=sum((Q(binomial(den,k))*Q(t)**k*Q(1-t)**(den-k) for k in range(n,den+1)),Q(0))
    assert s.degree()==den and s.LC()==(-1)**(n-1)*binomial(2*n-2,n-1)
    assert s.rem(Q(t)**n).is_zero and (s-Q(1)).rem(Q(1-t)**n).is_zero
    modulus=P**n
    lifted=[]
    denominators=[]
    for alpha in roots:
        f=Q(t-alpha); co=P.exquo(f); resultant=co.eval(alpha)
        e=co.mul_ground(1/resultant)
        a=s.compose(e).rem(modulus)
        assert (a*a-a).rem(modulus).is_zero
        assert (f**n*a).rem(modulus).is_zero
        assert all((a*b).rem(modulus).is_zero for b in lifted)
        N=int(lcm([z.q for z in a.all_coeffs()]))
        assert int(resultant)**den%N == 0 and D**den%N==0
        lifted.append(a);denominators.append(N)
    assert sum(lifted,Q(0))==Q(1)
    data.append(dict(n=n,component_denominators=denominators,common_bound=D**den))
# In A=Z[T]/(2P0,P0^2), P0=T(T-1) vanishes over Q but maps nontrivially 
# under T -> eps in F2[eps]/eps^2.  Thus the N=1 rational equality does not lift.
epsilon=Poly(t,t,modulus=2); p0=epsilon*(epsilon-1)
assert p0.rem(epsilon**2)==epsilon
assert (2*p0).is_zero and (p0**2).rem(epsilon**2).is_zero
out={'factors':['T','T-2','T+3'],'pairwise_resultant_product':D,'orders':data,'rational_vs_integral':['2P0=0','P0^2=0','P0 maps to nonzero eps under T->eps']}
print(json.dumps(out,indent=2))
