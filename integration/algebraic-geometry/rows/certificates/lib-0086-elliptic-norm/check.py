"""Check the point-count, a rational 5-torsion witness and the primitive Gauss sums."""
import json
p=269
aff=[(x,y) for x in range(p) for y in range(p) if (y*y-x**3-1)%p==0]
assert len(aff)+1==270
def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P; u,v=Q
    if x==u and (y+v)%p==0:return None
    if x==u:t=3*x*x*pow(2*y,-1,p)%p
    else:t=(v-y)*pow(u-x,-1,p)%p
    w=(t*t-x-u)%p
    return w,(t*(x-w)-y)%p
A=next(a for a in aff if add(add(add(a,a),add(a,a)),a) is None)
a=pow(A[0],3,p)
assert a not in (0,p-1) and (p+1)%5==0
levels=[]
for c in range(1,9):
    n=2**c
    residues=[0]*n
    units=0
    for u in range(n):
        for v in range(n):
            residues[(u*u-u*v+v*v)%n]+=1
            units+=bool((u|v)&1)
    # Quotient by Phi_{2^c}=X^{2^{c-1}}+1.
    reduced=[residues[j]-residues[j+n//2] for j in range(n//2)]
    assert reduced==[(-2)**c]+[0]*(n//2-1)
    assert 6*units==18*4**(c-1)
    levels.append(dict(c=c,gauss=reduced[0],units=units,translated_pole_degree=6*units))
print(json.dumps(dict(EFp=len(aff)+1,point_order_five=A,x_cubed=a,levels=levels),indent=2))
