"""Exact sparse-polynomial orbit examples and integer bootstrap windows."""
from itertools import product,combinations
import json

def poly(p,terms):
    r={}
    for exponent,coeff in terms:
        v=(r.get(exponent,0)+coeff)%p
        if v:r[exponent]=v
        elif exponent in r:del r[exponent]
    return r
def plus(p,*xs):
    return poly(p,(pair for x in xs for pair in x.items()))
def shift(p,x,n,c=1):
    return poly(p,((e+n,c*v) for e,v in x.items()))
def times(p,x,y):
    return poly(p,((e+f,a*b) for e,a in x.items() for f,b in y.items()))
def frob(p,x):
    return {p*e:a for e,a in x.items()}
gates=orbit_points=x_ties=y_ties=0
for p,s,t,a,b in product((3,5,7),range(1,4),range(1,4),range(1,5),range(1,5)):
    A,B=(p-1)*s,(p-1)*t
    minus=poly(p,((A,1),(A+p*a,2)))
    plusdir=poly(p,((B+p*b,1),(B,2)))
    cx=plus(p,minus,shift(p,plusdir,a,-1))
    cy=plus(p,plusdir,shift(p,minus,b,-1))
    den=poly(p,((0,1),(a+b,-1)))
    assert min(cx)==min(A,a+B) and min(cy)==min(B,b+A)
    x_ties+= A==a+B
    y_ties+= B==b+A
    for v,w in product(range(p),repeat=2):
        x=poly(p,((s,v),(t+b,w)))
        y=poly(p,((s+a,v),(t,w)))
        nonlinear=plus(p,frob(p,x),shift(p,frob(p,y),0,2))
        assert times(p,den,nonlinear)==plus(p,times(p,cx,x),times(p,cy,y))
        orbit_points+=1
    gates+=1
windows=0
least_y_bonus=None
for p,v,g,c in product((5,7,11),range(3,7),range(3,6),range(2,6)):
    m=p*p-1
    for q,E in product(range(3,v+1),((p-1),2*(p-1),3*(p-1))):
        d=v+2*g+c-2
        z=p**(d+v-c)
        A=m*p**q*E
        V=m*p**(d+v)*E
        for w,b in combinations([s for s in range(E+1,min(E+9,p*E)) if s%p],2):
            H=(p-1)*z*((p+1)*E-b)
            Sout=(z//p)*((p+1)*E-b)-b
            Swp=z*((p**c-1)*(p+1)*E+w)-w
            Sbp=z*((p**c-1)*(p+1)*E+b)-b
            K=(p-1)*Sout
            t=(p+1)*(p*E-b)
            increment=A+(p-1)*t
            M=min(V,K+increment,(p-1)*Swp,K+Sbp-Swp)
            assert 0<A-m*b<K and A<K and A+K<H<V
            assert (p-1)*Swp>K and Sbp>Swp and M>K
            assert M<=V and M<=K+increment
            least_y_bonus=min(M-K,least_y_bonus) if least_y_bonus is not None else M-K
            windows+=1
print(json.dumps(dict(sharp_gate_examples=gates,exact_orbit_points=orbit_points,
    x_minimum_ties=x_ties,y_minimum_ties=y_ties,
    physical_integer_windows=windows,least_y_linear_bonus_in_sample=least_y_bonus),indent=2))
