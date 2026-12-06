"""Test the determinant identity on rational planes and nonsemisimple hyperbolic blocks."""
import json
from fractions import Fraction
from math import isqrt
from itertools import permutations

def transpose(m): return [list(v) for v in zip(*m)]
def mul(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def det(m):
    n=len(m); a=[[Fraction(v) for v in row] for row in m];out=1
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None:return 0
        if k!=i:a[i],a[k]=a[k],a[i];out=-out
        val=a[i][i];out*=val
        for j in range(i+1,n):
            r=a[j][i]/val
            for k in range(i,n):a[j][k]-=r*a[i][k]
    return out
def difference(a,b): return [[x-y for x,y in zip(p,q)] for p,q in zip(a,b)]
def shift(t,x): return [[x*(i==j)-v for j,v in enumerate(row)] for i,row in enumerate(t)]
def check(t,ti,b):
    n=len(t); Id=[[int(i==j) for j in range(n)] for i in range(n)]
    assert mul(t,ti)==Id and mul(transpose(t),mul(b,t))==b
    skew=mul(b,difference(t,ti));assert all(skew[i][j]==-skew[j][i] for i in range(n) for j in range(n))
    q=det(skew);assert q and q>0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator
    q2=det(b)*det(shift(t,1))*det(shift(t,-1))
    assert q==q2
def main():
    planes=jordan=0
    for d in range(-13,14):
        for t in range(1,11):
            h=1+d*t*t
            if d==0 or h==0:continue
            a=Fraction(1-d*t*t,h);v=Fraction(2*t,h);w=-d*v
            check([[a,w],[v,a]],[[a,-w],[-v,a]],[[1,0],[0,d]]);planes+=1
    for u in range(-20,21):
        if abs(u)<2:continue
        f=Fraction(1,u); h=Fraction(-1,u*u)
        t=[[u,1,0,0],[0,u,0,0],[0,0,f,0],[0,0,h,f]]
        ti=[[f,h,0,0],[0,f,0,0],[0,0,u,0],[0,0,1,u]]
        b=[[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]]
        check(t,ti,b);jordan+=1
    print(json.dumps(dict(rational_planes=planes,nonsemisimple_rational_examples=jordan)))
if __name__=='__main__':main()
