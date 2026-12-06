"""Finite crosschecks of the type A orbit count and two exceptional root witnesses."""
from math import gcd
from sympy import factorint

def fixed_free_involution(a,b,n):
    return a*a%n==1 and (a+1)*b%n==0 and b%gcd(a-1,n)!=0
def paired_affine_count(n):
    count=0
    for a in range(n):
        if gcd(a,n)!=1:continue
        inv=pow(a,-1,n)
        left=sum(fixed_free_involution(a,b,n) for b in range(n))
        right=sum(fixed_free_involution(-inv,-d,n) for d in range(n))
        count+=left*right
    return count
def orbit(r, word):
    edges={(1,3),(2,4),(3,4),(4,5),(5,6)}
    if r==7:edges.add((6,7))
    def reflection(w,j):
        u=list(w);t=w[j-1];u[j-1]=-t
        for (x,y) in edges:
            if j==x:u[y-1]+=t
            if j==y:u[x-1]+=t
        return tuple(u)
    w=tuple(int(i==(1 if r==6 else 7)) for i in range(1,r+1))
    for j in word:w=reflection(w,j)
    o=[];start=w
    while w not in o:
        o.append(w)
        for j in reversed(range(1,r+1)):w=reflection(w,j)
    assert w==start
    return o
if __name__=='__main__':
    for n in range(2,129,2):
        u=n
        while u%2==0:u//=2
        expected=(u if n%4==2 else n)*2**len(factorint(u))
        assert paired_affine_count(n)==expected,n
    for r,word,size in [(6,[1,3,4,2,5,4],3),(7,[7,6,5,4,2,3,1,4,3,5,4,6],2)]:
        cycle=orbit(r,word);assert len(cycle)==size
        print('E'+str(r),cycle)
    print('64 even full residue rings checked through 128')
