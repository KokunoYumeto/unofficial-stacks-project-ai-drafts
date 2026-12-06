"""Verify lattice distance against independently accumulated reflection spinors."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from random import Random
import json

def transpose(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def identity(n):return [[Q(int(i==j)) for j in range(n)] for i in range(n)]
def valuation(x,p):
    if not x:return float('inf')
    x=Q(x);a=abs(x.numerator);b=x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return k
def reflection(B,v):
    n=len(B);bv=[sum(B[i][j]*v[j] for j in range(n)) for i in range(n)]
    norm=Q(sum(x*y for x,y in zip(v,bv)),2)
    if not norm:return None
    return [[Q(int(i==j))-v[i]*bv[j]/norm for j in range(n)] for i in range(n)],norm
def distance(A,p):
    # Products have determinant ±1; 3-minors have the opposite-transposed inverse entries as cofactors.
    def det(M):
        if len(M)==1:return M[0][0]
        return sum((-1)**j*v*det([row[:j]+row[j+1:] for row in M[1:]]) for j,v in enumerate(M[0]) if v)
    mn=0
    for k in (1,2,3):
        ix=list(combinations(range(4),k))
        for i,j in product(ix,repeat=2):mn=min(mn,valuation(det([[A[r][s] for s in j] for r in i]),p))
    return -mn
def check_reflections():
    rng=Random(314159);done=0
    for p in (2,3,5,7):
        for typ in (0,1):
            B=[[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]]
            if typ:B[0][:2]=[2,-1];B[1][:2]=[-1,2]
            if typ and p==3:continue # the second lattice has discriminant -3
            for trial in range(18):
                A=identity(4);vsum=0
                for step in range(1+trial%5):
                    point=None
                    while not point:
                        v=[rng.randint(-6,6) for _ in range(4)]
                        if any(t%p for t in v):point=reflection(B,v)
                    R,q=point;A=mul(R,A);vsum+=valuation(q,p)
                assert mul(transpose(A),mul(B,A))==B
                assert distance(A,p)%2==vsum%2
                done+=1
    return done
def quadratic_subgroups(m,p):
    vectors=[(a,b) for a in range(m) for b in range(m) if (a*b)%m==0]
    initial=frozenset([(0,0)]);q=[initial];found={initial};maximal=[]
    while q:
        H=q.pop()
        if len(H)==m:maximal.append(H);continue
        for a,b in vectors:
            if (a,b) in H or any((a*y+b*x)%m for x,y in H):continue
            K=frozenset(((x+j*a)%m,(y+j*b)%m) for x,y in H for j in range(m))
            if K not in found:found.add(K);q.append(K)
    lengths=lambda H:valuation(len(H),p)
    num=0;not_free=0
    for H in maximal:
        not_free+=int(not any((x%p or y%p) for x,y in H))
    for A,B,C in product(maximal,repeat=3):
        assert (3*valuation(m,p)-lengths(A&B)-lengths(A&C)-lengths(B&C))%2==0;num+=1
    return {'Lagrangians':len(maximal),'noncyclic':not_free,'ordered_triples':num}
if __name__=='__main__':
    finite={str(m):quadratic_subgroups(m,p) for p,m in [(2,4),(2,8),(2,16),(3,9),(3,27)]}
    print(json.dumps({'orthogonal_matrix_products':check_reflections(),'finite_quadratic_modules':finite},sort_keys=True,indent=2))
