"""Direct enumeration of the two-generator Klein action, with and without a square root of minus one."""
import itertools,json
from math import prod
from sympy import Matrix


def finite_field(p,degree):
    q=p**degree
    nonresidue=next(n for n in range(2,p) if pow(n,(p-1)//2,p)==p-1)
    def add(a,b):return (a%p+b%p)%p+p*((a//p+b//p)%p)
    def neg(a):return (-a%p)%p+p*((-(a//p))%p)
    def mul(a,b):return ((a%p)*(b%p)+nonresidue*(a//p)*(b//p))%p+p*(((a%p)*(b//p)+(b%p)*(a//p))%p)
    m=[[mul(a,b) for b in range(q)] for a in range(q)];s=[[add(a,b) for b in range(q)] for a in range(q)];inv=[0]+[m[i].index(1) for i in range(1,q)]
    return q,s,m,neg,inv


def count(p,degree):
    q,s,m,neg,inv=finite_field(p,degree)
    def normal(a):
        k=inv[next(v for v in a if v)];return tuple(m[k][v] for v in a)
    def multiply(x,y):
        a,b,c,d=x;e,f,g,h=y
        return normal((s[m[a][e]][m[b][g]],s[m[a][f]][m[b][h]],s[m[c][e]][m[d][g]],s[m[c][f]][m[d][h]]))
    x=(1,0,0,neg(1));y=(0,1,1,0);v={normal(x),normal(y),multiply(x,y)}
    def coords():
        for first in range(4):
            for rest in itertools.product(range(q),repeat=3-first):
                cand=(0,)*first+(1,)+rest;a,b,c,d=cand
                if m[a][d]!=m[b][c]:yield cand
    total=normalizers=centralizers=0
    for h in coords():
        a,b,c,d=h;h_inv=(d,neg(b),neg(c),a);total+=1
        hx=multiply(multiply(h,x),h_inv);hy=multiply(multiply(h,y),h_inv)
        normalizers+=int(hx in v and hy in v);centralizers+=int(hx==normal(x) and hy==normal(y))
    assert total==q*(q*q-1) and centralizers==4 and normalizers in [8,24]
    if q%4==1:assert normalizers==24
    return {'p':p,'degree':degree,'PGL2_order':total,'centralizer':centralizers,'normalizer':normalizers}


if __name__=='__main__':
    counts=[count(p,d) for p,d in [(3,1),(3,2),(5,1),(7,1),(7,2)]]
    points=[(x,y) for x in range(5) for y in range(5) if (y*y-x**3+x)%5==0];assert 1+len(points)==8
    one=Matrix.eye(2);z=Matrix.diag(1,-1);x=Matrix([[0,1],[1,0]]);comm=z*x-x*z
    determinant=Matrix.hstack(*(A.reshape(4,1) for A in [one,z,x,comm])).det();assert abs(determinant)==8
    print(json.dumps({'finite_fields':counts,'affine_points_y2_x3_minus_x_F5':points,'trace':5+1-8,'two_tori_Lie_basis_determinant':int(determinant)},indent=2))
