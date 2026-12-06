"""Verify the peripheral obstruction in the central product of SL2(5) and SL2(3)."""
from itertools import product
from functools import lru_cache
import json
one=(1,0,0,1)


def special_linear(p):
    return {m for m in product(range(p),repeat=4) if (m[0]*m[3]-m[1]*m[2])%p==1}


@lru_cache(None)
def multiply(p,a,b):
    i,j,k,l=a
    r,s,t,u=b
    return tuple(v%p for v in (i*r+j*t,i*s+j*u,k*r+l*t,k*s+l*u))


def inverse(p,a):
    return (a[3],-a[1]%p,-a[2]%p,a[0])


def minus(p,a):
    return tuple(-v%p for v in a)


def generate(identity,generators,mul):
    seen={identity}
    todo=[identity]
    for g in todo:
        for s in generators:
            x=mul(g,s)
            if x not in seen:
                seen.add(x)
                todo.append(x)
    return seen


def cls(p,G,a):
    return {multiply(p,multiply(p,g,a),inverse(p,g)) for g in G}


def coset(a,b):
    return min((a,b),(minus(5,a),minus(3,b)))


def gm(a,b):
    return coset(multiply(5,a[0],b[0]),multiply(3,a[1],b[1]))


def main():
    S,E=special_linear(5),special_linear(3)
    A,B=(0,1,4,1),(0,1,4,3)
    C=inverse(5,multiply(5,A,B))
    assert C==(2,2,1,4)
    i,j,t=(0,1,2,0),(1,1,1,2),(1,1,0,1)
    Q=generate(one,(i,j),lambda a,b:multiply(3,a,b))
    G={coset(a,b) for a,b in product(S,E)}
    N={coset(a,b) for a,b in product(S,Q)}
    D={coset(a,one) for a in S}
    assert [len(v) for v in (G,N,D)]==[1440,480,120]
    g1,g2=coset(A,i),coset(B,t)
    h1=coset(minus(5,A),i)
    assert generate(coset(one,one),(g1,g2),gm)==G==generate(coset(one,one),(h1,g2),gm)
    assert multiply(3,multiply(3,j,i),inverse(3,j))==minus(3,i)
    classes=[cls(5,S,a) for a in (A,B,C)]
    products={multiply(5,multiply(5,u,v),w) for u,v,w in product(*classes)}
    assert one in products and minus(5,one) not in products
    # [N,N] contains [S,S].  Its second coordinates lie in [Q,Q]={±I}.
    comms={multiply(5,multiply(5,x,y),multiply(5,inverse(5,x),inverse(5,y))) for x,y in product(S,repeat=2)}
    assert generate(one,comms,lambda a,b:multiply(5,a,b))==S
    qcomms={multiply(3,multiply(3,x,y),multiply(3,inverse(3,x),inverse(3,y))) for x,y in product(Q,repeat=2)}
    assert qcomms=={one,minus(3,one)}
    return {'G_N_D':[len(G),len(N),len(D)],'D_conjugacy_class_sizes':[len(a) for a in classes],
            'distinct_products_in_SL2_5':len(products),'identity_present':one in products,
            'opposite_sign_present':minus(5,one) in products,'original_and_twisted_generating_pairs':True}


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
