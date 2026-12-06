"""Elementary exact lattice routines for the independent theorem-C audit."""
from fractions import Fraction as Q
from math import isqrt
import itertools as it
import sympy as sp

def canon(v):
    v=tuple(v)
    return tuple(-x for x in v) if next((x for x in v if x),0)<0 else v

def matrix_rank(M): return sp.Matrix(M).rank()

def tensor(v):
    return [v[i]*v[j]*(1 if i==j else 2) for i in range(len(v)) for j in range(i,len(v))]

def qnorm(G,v): return sum(v[i]*G[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))

def ldl(G):
    n=len(G);U=[[Q(int(i==j)) for j in range(n)] for i in range(n)];D=[]
    for i in range(n):
        d=Q(G[i][i])-sum(D[k]*U[k][i]**2 for k in range(i));D.append(d)
        if d<=0: raise ValueError('not positive definite')
        for j in range(i+1,n): U[i][j]=(Q(G[i][j])-sum(D[k]*U[k][i]*U[k][j] for k in range(i)))/d
    return U,D

def short_vectors(G,bound):
    U,D=ldl(G);n=len(G);x=[0]*n;result=[];nodes=0
    def visit(k,used):
        nonlocal nodes
        nodes+=1
        if k<0:
            if any(x): result.append(tuple(x))
            return
        c=sum(U[k][j]*x[j] for j in range(k+1,n));r=(Q(bound)-used)/D[k]
        if r<0:return
        h=isqrt((r.numerator*c.denominator*c.denominator)//r.denominator)
        lo=-((h+c.numerator)//c.denominator)
        hi=(h-c.numerator)//c.denominator
        for z in range(lo,hi+1):
            x[k]=z;add=D[k]*(z+c)**2
            if used+add<=bound:visit(k-1,used+add)
        x[k]=0
    visit(n-1,Q(0))
    return result,nodes

def primal_from_gale(B):
    """B is given by columns; find a unit minor and quotient Z^s/rows(B)."""
    s=len(B);n=s-3;M=sp.Matrix(B).T
    for J in it.combinations(range(s),3):
        C=M[:,list(J)]
        if abs(C.det())==1:break
    else:raise ValueError('no unit minor')
    I=[i for i in range(s) if i not in J]
    extra=-(M[:,I].T*C.T.inv())
    V=[None]*s
    for j,i in enumerate(I):V[i]=[int(j==k) for k in range(n)]
    for j,i in enumerate(J):V[i]=list(map(int,extra[:,j]))
    assert sp.Matrix(V).T*M.T==sp.zeros(n,3)
    return V,I,J
