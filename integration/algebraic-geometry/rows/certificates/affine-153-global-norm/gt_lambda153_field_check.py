"""Independent exact calculation in Q[r]/(r^3-3r-1), without source imports."""
from fractions import Fraction as F
import json
from pathlib import Path

def elt(a=0,b=0,c=0): return (F(a),F(b),F(c))
zero=elt();one=elt(1)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    c=[F(0)]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for n in (4,3):
        c[n-3]+=c[n]
        c[n-2]+=3*c[n]
    return tuple(c[:3])
def inv(a):
    cols=[mul(a,elt(*(int(i==j) for i in range(3)))) for j in range(3)]
    matrix=[[cols[j][i] for j in range(3)]+[F(i==0)] for i in range(3)]
    for j in range(3):
        k=next(k for k in range(j,3) if matrix[k][j])
        matrix[j],matrix[k]=matrix[k],matrix[j]
        t=matrix[j][j];matrix[j]=[x/t for x in matrix[j]]
        for i in range(3):
            if i!=j:
                t=matrix[i][j];matrix[i]=[x-t*y for x,y in zip(matrix[i],matrix[j])]
    return tuple(matrix[i][3] for i in range(3))
def div(a,b):return mul(a,inv(b))
def scale(a,n):return mul(a,elt(n))
def square(a):return mul(a,a)
def cube(a):return mul(square(a),a)
def plus(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and y==neg(v):return None
    slope=div(scale(square(x),3),scale(y,2)) if P==Q else div(sub(v,y),sub(u,x))
    w=sub(sub(square(slope),x),u)
    return w,sub(mul(slope,sub(x,w)),y)

r=elt(0,1)
assert sub(sub(cube(r),scale(r,3)),one)==zero
R=(elt(4,4),elt(-4,8,8))
assert square(R[1])==add(cube(R[0]),elt(16))
three_R=plus(R,plus(R,R))
assert three_R==(zero,elt(4))

# Formal polynomial arithmetic in Z[a,b] for the CM norm congruence.
def p_add(x,y):
    z=x.copy()
    for m,c in y.items():z[m]=z.get(m,0)+c
    return {m:c for m,c in z.items() if c}
def p_neg(x):return {m:-c for m,c in x.items()}
def p_mul(x,y):
    z={}
    for (a,b),c in x.items():
        for (u,v),d in y.items():z[(a+u,b+v)]=z.get((a+u,b+v),0)+c*d
    return {m:c for m,c in z.items() if c}
A={(0,0):1,(1,0):-3,(0,1):6}
B={(1,0):-6,(0,1):3}
norm=p_add(p_add(p_mul(A,A),p_neg(p_mul(A,B))),p_mul(B,B))
assert norm=={(0,0):1,(0,1):9,(2,0):27,(1,1):-27,(0,2):27}
result={'ring':'Q[r]/(r^3-3r-1)','point_R':[[str(z) for z in c] for c in R],
        'triple_R':[[str(z) for z in c] for c in three_R],
        'curve':'y^2=x^3+16 (D=1 after cubic scaling)',
        'cm_norm_identity':'N(1+(1-omega)^3(a+b omega)) = 1+9b+27(a^2-ab+b^2)',
        'all_exact_assertions_passed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
