"""Independent finite BCH and symbolic repeated-root computations, using Python and SymPy."""
from itertools import product
import json
from sympy import Matrix, symbols, cancel, factor


def finite_bch(p):
    half=pow(2,-1,p)
    # H coordinates are two odd classes x,y, one even class t and their central z.
    # gamma sends z to u^2 z, and the equivariant-section defect on t is t.
    u,alpha=2,3
    def multiply(a,b):
        x,y,t,z=a
        X,Y,T,Z=b
        return tuple(i%p for i in (x+X,y+Y,t+T,z+Z+half*(x*Y-y*X)))
    def gamma(a):
        x,y,t,z=a
        return tuple(i%p for i in (u*x,u*y,alpha*t,u*u*z+t))
    def k(a):
        x,y,t,z=a
        return (-half*x*y-z)%p
    # Exhaust every odd pair and even coordinate independently: the two central
    # coordinates cancel identically in the first coboundary; include all later.
    checks=0
    for x,y,X,Y in product(range(p),repeat=4):
        a=(x,y,0,0)
        b=(X,Y,0,0)
        assert (k(a)+k(b)-k(multiply(a,b))-x*Y)%p==0
        checks+=1
    for a in product(range(p),repeat=4):
        assert (k(gamma(a))-u*u*k(a)+a[2])%p==0
        checks+=1
    return {'p':p,'BCH_and_section_identities':checks}


def repeated_poles():
    alpha,beta,z=symbols('alpha beta z')
    # A single Jordan block, including multiplicities >1.
    sizes=[]
    for size in (1,2,3,4):
        from sympy import eye
        J=alpha*eye(size)
        for j in range(size-1):
            J[j,j+1]=1
        v=eye(size)[:,-1]
        eigen=(J-alpha*eye(size))**(size-1)*v
        assert eigen==eye(size)[:,0] and (J-alpha*eye(size))*eigen==Matrix.zeros(size,1)
        sizes.append(size)
    a,b,c,d,S,T,U,V=symbols('a b c d S T U V')
    # Disjoint selected edges (1,2),(3,4). The competing middle edge is a
    # unit in the fraction field of the unpaired variables after specialization.
    q=lambda i,j,r: (1+i)*(1+j)-r
    sub={b:(alpha+S)/(1+a)-1,d:(beta+T)/(1+c)-1}
    assert cancel(q(a,b,alpha).subs(sub)-S)==0
    assert cancel(q(c,d,beta).subs(sub)-T)==0
    middle=factor(q(b,c,alpha).subs(sub).subs({S:0,T:0}))
    assert middle!=0
    residue=cancel(((a-b)*(c-d)).subs(sub).subs({S:0,T:0}))
    assert residue!=0
    return {'jordan_block_sizes':sizes,'middle_edge_on_intersection':str(middle),
            'nonzero_double_principal_coefficient':str(factor(residue))}


if __name__=='__main__':
    print(json.dumps({'finite_cup':[finite_bch(p) for p in (3,5,7,11)],'pole_test':repeated_poles()},indent=2))
