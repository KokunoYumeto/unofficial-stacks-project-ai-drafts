"""Compute over F2. Every elimination uses only row addition and unit pivots."""
from itertools import product
import json

def primitive_line(v):
    return min(v,tuple(-t%4 for t in v))

points=sorted({primitive_line((a,b)) for a,b in product(range(4),repeat=2) if (a%2 or b%2)})
assert len(points)==6
# V is the quotient by the sum of the six peripheral classes. Drop its last coordinate.
def bit(i):
    return 1<<i if i<5 else 31
def apply(matrix,value):
    result=0
    for j,col in enumerate(matrix):
        if value>>j&1:result^=col
    return result
def product_m(a,b):
    return tuple(apply(a,col) for col in b)
def basis_action(matrix):
    a,b,c,d=matrix
    image=lambda u,v:primitive_line(((a*u+b*v)%4,(c*u+d*v)%4))
    cols=tuple(bit(points.index(image(*pt))) for pt in points)
    assert apply(cols[:5],31)==cols[5]
    return cols[:5]
I=tuple(1<<j for j in range(5))
R=basis_action((0,1,-1,1)); S=basis_action((0,-1,1,0))
E=[]
for i,pt in enumerate(points):
    pair=[j for j,qt in enumerate(points) if tuple((a-b)%2 for a,b in zip(pt,qt))==(0,0)]
    assert len(pair)==2
    E.append(bit(pair[0])^bit(pair[1]))
assert apply(E[:5],31)==E[5]
E=tuple(E[:5]);assert product_m(E,E)==(0,)*5
def rref(rows):
    work=[int(x) for x in rows if x];piv=[]
    for j in range(max((x.bit_length() for x in work),default=0)):
        pos=next((i for i in range(len(piv),len(work)) if work[i]>>j&1),None)
        if pos is None:continue
        h=len(piv);work[pos],work[h]=work[h],work[pos]
        for i in range(len(work)):
            if i!=h and work[i]>>j&1:work[i]^=work[h]
        piv.append(j)
    return work[:len(piv)],piv
def transpose(cols,nrows):
    return [sum(((a>>i)&1)<<j for j,a in enumerate(cols)) for i in range(nrows)]
def commutators(j):
    a=tuple((1<<(j%5) if i==j//5 else 0) for i in range(5));out=0
    for m in (R,S):
        for b,c in zip(product_m(a,m),product_m(m,a)):out=(out<<5)|(b^c)
    return out
cent,_=rref(transpose([commutators(i) for i in range(25)],50))
assert len(cent)==23
assert all(product_m(M,E)==product_m(E,M) for M in (R,S)) and E!=I and any(E)

# alpha=d(r), beta=d(s); q=f(1)-1, v=g(1). Each is an unknown scalar or vector.
cusp=bit(points.index(primitive_line((1,0))))
def eqs(j):
    alpha=(1<<j if j<5 else 0);beta=(1<<(j-5) if 5<=j<10 else 0)
    q=int(j==10);v=int(j==11)
    def coboundary(word):
        delta=0;matrix=I
        for letter in word:
            u,M=(alpha,R) if letter=='r' else (beta,S)
            delta^=apply(matrix,u);matrix=product_m(matrix,M)
        return delta
    a=coboundary('rrr')^coboundary('ss')
    b=coboundary('ssss')
    c=coboundary('sr'*4)^(cusp if q else 0)^(apply(E,cusp) if v else 0)
    return a | (b<<5) | (c<<10)
rows=transpose([eqs(j) for j in range(12)],15)
red,piv=rref(rows)
assert 1<<10 in red
def feasible(value):
    # last two coordinates specialized; test consistency with ten unknowns
    coeff=[((r&1023)|(((r>>10)&value).bit_count()%2)<<10) for r in rows]
    return 1024 not in rref(coeff)[0]
assert [feasible(v) for v in range(4)]==[True,False,True,False]
rank=len(rref([r&1023 for r in rows])[0])
assert rank==4
def enumerate_solutions(q,v):
    return [x for x in range(1024) if all((r&(x|(q<<10)|(v<<11))).bit_count()%2==0 for r in rows)]
one=enumerate_solutions(0,1);assert len(one)==64
out={'cusps_mod_plusminus':points,'r_columns':R,'s_columns':S,'E_columns':E,'cusp_generator':cusp,
     'centralizer_constraint_rank_25':len(cent),'labeled_coordinate_constraint_rank_10':rank,
     'joint_rref_bitmasks':red,'joint_pivots':piv,'labeled_dimension':10-rank,
     'particular_for_g1_equal_one':{'d_r':one[0]&31,'d_s':one[0]>>5},
     'admissible_f1_minus1_g1_pairs_over_F2':[(q,v) for q,v in product(range(2),repeat=2) if feasible(q+2*v)]}
print(json.dumps(out,indent=2))
