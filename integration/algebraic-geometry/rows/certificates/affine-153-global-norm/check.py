"""Verify the numerical ingredients of a level-nine counterexample over Q.
All polynomial, rational-point, residue-field and norm calculations use exact arithmetic.
"""
from fractions import Fraction
from itertools import product
from math import gcd
import json

lam=153
D=lam*(lam-1)
B=16*D**2
base=(Fraction(4*D),Fraction(4*D*(2*lam-1)))
torsion=(Fraction(0),Fraction(4*D))
points=[(Fraction(-608),Fraction(91808)),(Fraction(46816,9),Fraction(10436320,27))]
triples=[(88111029703,76753427212,329984267455),(202476100971439,-173413315779794,1272950673012775)]

def plus(P,Q,p=None):
    if P is None:return Q
    if Q is None:return P
    x,y=P;z,w=Q
    if x==z:
        if ((y+w)%p if p else y+w)==0:return None
        a,b=3*x*x,2*y
    else:a,b=w-y,z-x
    slope=(a*pow(b,-1,p))%p if p else a/b
    u=slope*slope-x-z
    v=slope*(x-u)-y
    return (u%p,v%p) if p else (u,v)

def times_three(P,p=None):return plus(P,plus(P,P,p),p)

def residual(q,p):
    q=Fraction(q)
    return q.numerator*pow(q.denominator,-1,p)%p

def fp(P,p):return tuple(residual(v,p) for v in P)

def divpol(x0):
    """Monic degree-nine polynomial of abscissae of the thirds."""
    return [64*B**3,0,-144*x0*B*B,48*B*B,0,-72*x0*B,-96*B,0,-9*x0,1]

def pell(p):
    sq={}
    for y in range(p):sq.setdefault(y*y%p,[]).append(y)
    return {None}|{(x,y) for x in range(p) for y in sq.get((x*x*x+B)%p,[])}

def verify_basis():
    pending=set(product(range(3),repeat=3));models=[]
    for p in (5,7,11):
        curve=pell(p); triples_mod={times_three(P,p) for P in curve}
        tables=[[None,Q,plus(Q,Q,p)] for Q in map(lambda P:fp(P,p),points+[torsion])]
        surviving={i for i in pending if plus(plus(tables[0][i[0]],tables[1][i[1]],p),tables[2][i[2]],p) in triples_mod}
        models.append(dict(p=p,order=len(curve),triple_image=len(triples_mod),surviving_coefficients=sorted(surviving)))
        pending=surviving
    assert pending=={(0,0,0)}
    return models

def verify_selmer():
    def chi3(n):return next(j for j in range(3) if n%9 in (2**j,9-2**j))
    chi19={pow(2,j,19):j%3 for j in range(18)}
    d=D//8
    assert d==3**2*17*19 and len(chi19)==18
    b=chi3(d//9)
    psi=[v for v in product(range(3),repeat=3)
         if (v[0]*chi19[3]+v[1]*chi19[17]-v[2]*chi19[(d//19)%19])%3==0
         and (v[1]*chi3(17)+v[2]*chi3(19)+b*v[0])%3==0]
    phi=[(h,k) for h,k in product(range(3),repeat=2)
         if (h*chi3(17)+k*chi19[17])%3==0
         and (h*chi3(19)-k*chi19[(d//19)%19])%3==0
         and (k*chi19[3]+b*h)%3==0]
    assert len(psi)==9 and len(phi)==3
    return dict(cube_free_D=d,psi=psi,phi=phi)

def valuations_and_evaluations():
    all_points=points+[base,torsion]
    assert all(y*y==x*x*x+B for x,y in all_points)
    assert times_three(torsion) is None
    negbase=(base[0],-base[1])
    targets=[plus(negbase,(torsion[0],-torsion[1])),negbase,plus(negbase,torsion)]
    assert targets==[(-608,-91808),(93024,-28372320),(612,94248)]
    output=[]
    for P,(U,V,W) in zip(points,triples):
        u,v=Fraction(U,W),Fraction(V,W);x,y=plus(times_three(P),base)
        assert gcd(U,V)==gcd(U,W)==gcd(V,W)==1
        assert lam*U**3-(lam-1)*V**3==W**3
        assert x==4*D*u*v and y==4*D*(lam*u**3+(lam-1)*v**3)
        assert all(t%17!=0 and t%3!=0 for t in (U,V,W))
        assert all(pow(t,6,19)==1 for t in (U,W))
        assert U%2==W%2==1
        output.append(dict(point=list(map(str,P)),third_plus_base=list(map(str,(x,y))),primitive_coordinates=(U,V,W),
                           units_mod9=[t%9 for t in (U,V,W)],units_mod19=[t%19 for t in (U,V,W)]))
    assert output[0]['units_mod9']==[4,1,1] and output[1]['units_mod9']==[1,1,1]
    f0=divpol(-608);norm=-sum(c*(-3)**i for i,c in enumerate(f0))//3**9
    assert -sum(c*(-3)**i for i,c in enumerate(f0))==3**9*norm
    assert norm==-2106974885296764679602538271 and norm%9==4
    # K1 has a local factor of degree one at 19 by a simple root.
    g=divpol(612)
    assert sum(a*17**i for i,a in enumerate(g))%19==0
    assert sum(i*a*17**(i-1) for i,a in enumerate(g[1:],1))%19!=0
    # At 2 the good integral model V²+D0 V=U³ puts this target at the origin.
    assert Fraction(612,16).denominator%2==0 and (D//8)%2==1
    return targets,output,norm

def tensor_mult(u,v,g):
    """Multiply two power-basis coordinate vectors in Z[t]/g."""
    n=len(g)-1;w=[0]*(2*n-1)
    for i,a in enumerate(u):
        for j,b in enumerate(v):w[i+j]+=a*b
    for i in range(len(w)-1,n-1,-1):
        for j in range(n):w[i-n+j]-=w[i]*g[j]
    return w[:n]

def mm(a,b):
    bt=list(zip(*b));return [[sum(x*y for x,y in zip(u,v)) for v in bt] for u in a]

def charpoly(m):
    n=len(m);power=m;coeff=[1];traces=[]
    for j in range(1,n+1):
        traces.append(sum(power[i][i] for i in range(n)))
        total=-sum(coeff[j-i]*traces[i-1] for i in range(1,j+1))
        assert total%j==0
        coeff.append(total//j)
        if j<n:power=mm(power,m)
    return coeff

def local_at_three():
    g=[-1728132,-1398681,-1023498,-282987,35028,12294,-1254,-99,0,1]
    assert all(v%3==0 for v in g[:-1]) and g[0]%9!=0
    denominator=3057137978656324868
    p=[4*13976858157964547662071,27167161689112065958971,22182574642954672871745,
       2*366196226367829507887,-2*664570224338355352215,4*21942776845682644938,
       2*3981165556792915641,251938528493858295,-87949843491677577]
    basis=[[int(i==j) for i in range(9)] for j in range(9)]
    def multmap(v):return list(map(list,zip(*(tensor_mult(b,v,g) for b in basis))))
    c=charpoly(multmap(p))
    assert c==[u*denominator**j for j,u in enumerate(reversed(divpol(612)))]
    t=basis[1];power=basis[0];unit_norms=[]
    for j in range(1,18):
        power=tensor_mult(power,t,g)
        unit=power.copy();unit[0]+=1
        unit_norms.append(-charpoly(multmap(unit))[-1]%9)
    assert unit_norms==[1]*17 and (-g[0]//3)%9==8
    return dict(eisenstein_polynomial_low_to_high=g,abscissa_numerator_low_to_high=p,
                abscissa_denominator=denominator,uniformizer_norm=-g[0],
                norm_of_one_plus_uniformizer_to_j_mod9=unit_norms)

def frobenius_and_witness(targets):
    # For the 3-component the torsion cocycle is (a²+c,−a), linear image (ay,0).
    count=0
    for a,c in product(range(3),(1,2)):
        for y in range(3):
            assert ((a*a+c)%3,(-a)%3)!=((a*y)%3,0)
            count+=1
    data=[]
    for p,P,Q in zip((97,43,7),((61,14),(4,26),(1,3)),targets):
        assert P in pell(p) and times_three(P,p)==fp(Q,p)
        assert p%9==7
        data.append(dict(prime=p,third=P,target=fp(Q,p)))
    a,b=Fraction(97,43),Fraction(7,43)
    assert residual(a,9)==residual(b,9)==1 and pow(residual(a,19),6,19)==1
    return dict(local_thirds=data,excluded_torsion_equations=count,
                cube_roots=list(map(str,(a,b))),affine_input=list(map(str,(lam*a**3,(1-lam)*b**3))),
                forbidden_unit_mod9=[7,2])

if __name__=='__main__':
    targets,coordinates,norm=valuations_and_evaluations()
    evidence=dict(mod_three=verify_basis(),selmer_matrices=verify_selmer(),basis_evaluations=coordinates,
                  norm_at_three=norm,local_K1=local_at_three(),explicit_counterexample=frobenius_and_witness(targets))
    print(json.dumps(evidence,indent=2))
