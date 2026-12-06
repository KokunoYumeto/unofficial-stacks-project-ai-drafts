"""Exact Pfaffian identities in Q(sqrt(-3)), and higher moment dimensions."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial,prod
import json

class E(tuple):
    def __new__(cls,a=0,b=0):return tuple.__new__(cls,(Q(a),Q(b)))
    def __add__(a,b):return E(a[0]+b[0],a[1]+b[1])
    def __neg__(a):return E(-a[0],-a[1])
    def __sub__(a,b):return a+-b
    def __mul__(a,b):return E(a[0]*b[0]-3*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def bar(a):return E(a[0],-a[1])
    def inv(a):
        b=a.bar();n=(a*b)[0];return E(b[0]/n,b[1]/n)

def trans(X):return list(map(list,zip(*X)))
def bar(X):return [[a.bar() for a in row] for row in X]
def mm(A,B):return [[sum((x*y for x,y in zip(row,col)),E()) for col in zip(*B)] for row in A]
def minus(A,B):return [[x-y for x,y in zip(row,col)] for row,col in zip(A,B)]
def identity(n):return [[E(i==j) for j in range(n)] for i in range(n)]
def determinant(X):
    n=len(X);s=E()
    for p in permutations(range(n)):
        parity=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        v=E((-1)**parity)
        for i,j in enumerate(p):v=v*X[i][j]
        s=s+v
    return s
def inv2(A):
    d=determinant(A).inv()
    return [[d*A[1][1],-d*A[0][1]],[-d*A[1][0],d*A[0][0]]]
def pf_checks():
    count=0
    for t in (Q(1,4),Q(2,3),Q(1),Q(2),Q(4)):
        x=Q(1-t*t,1+t*t);y=Q(2*t,1+t*t);B=[[E(x),E(-y)],[E(y),E(x)]]
        for a in (E(1),E(1,1),E(2,-3)):
            for u in (E(-1),E(Q(-1,2),Q(1,2)),E(Q(1,2),Q(1,2))):
                for sign in (-1,1):
                    P=[[a,E(2,-1)],[E(),E(1)]]
                    A=mm(mm(inv2(P),[[u*z for z in row] for row in B]),bar(P))
                    J=mm(trans(P),[[E(sign)*z for z in row] for row in bar(P)])
                    C=mm(A,bar(A));U=minus(identity(2),inv2(C));L=mm(mm(J,bar(A)),U)
                    assert L[0][0]==L[1][1]==E() and L[0][1]==-L[1][0]
                    assert mm(mm(trans(A),L),A)==bar(L)
                    z=L[0][1]
                    assert z.bar()==determinant(A)*z
                    assert z*z.bar()==determinant(J)*determinant(U)
                    assert determinant(U)[1]==0 and determinant(U)[0]>0
                    count+=1
    return count

def matching(seq):
    if not seq:return 1
    return sum(matching(seq[1:j]+seq[j+1:]) for j in range(1,len(seq)))
def main():
    m=[matching(list(range(2*i))) for i in range(7)]
    assert m==[prod(range(1,2*i,2)) for i in range(7)]
    p=[sum(1 for _ in permutations(range(i))) for i in range(9)]
    assert p==[factorial(i) for i in range(9)]
    print(json.dumps(dict(eisenstein_pfaffian_checks=pf_checks(),independent_orthogonal_matching_counts=m,
                          independent_general_linear_permutation_counts=p,orthogonal_eighth=m[4],linear_eighth=p[4],
                          mixed_eighth_product=m[4]*p[4]),sort_keys=True,indent=2))
if __name__=='__main__':main()
