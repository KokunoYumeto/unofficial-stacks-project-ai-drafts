"""Finite arithmetic checks of outward operator cutoffs, not a test of actual Hopf groups."""
from math import comb
from collections import Counter
from json import dumps

def normal_x(i,p,L):
    h=p**L
    return i if i < p*h else h+(i-h)%((p-1)*h)

def reduce_monomial(i,j,p,L,q):
    quotient,residue=divmod(j,p**q)
    return normal_x(i+quotient*p**L,p,L),residue

def check(p,q,L,w,b):
    m=p*p-1
    P=p**q
    Q=P//p
    M=lambda n:p**(2*n)-1
    O=lambda n:m*P*sum(p**i for i in range(n))*w
    B=lambda n:m*P*w+(M(n)-m)*Q*w
    assert m*(p**(L-1)*b-Q*w)>O(q-1)
    assert B(1)==O(1)
    for n in range(2,q+3):
        assert O(n)<=B(n)<M(n)*P*w
    for n in range(1,q-1):
        h=q-n
        assert O(n)+(M(n+1)-M(n))*p**h*w==O(n+1)
        last=p**h-1
        assert p**(2*n+2)*last<p**L
    assert reduce_monomial(p**(2*q),0,p,L,q)==(p**(2*q),0)
    assert (reduce_monomial(0,p**(2*q),p,L,q)==reduce_monomial(p**(2*q),0,p,L,q))==(L==2*q)
    for a in range(q-1):
        t1=(p-1)*p**(a+1)
        t2=p**(a+1)
        # Each factor is strictly below the rectangular Y-bound.
        assert max(t1,t2)<P
        assert (comb(p,p-1)//p)%p!=0
    if q==5:
        assert O(4)==(p+1)*(p**9-p**5)*w
    if q==6:
        assert m*P*w-m*w-M(3)*(p**2-1)*w==0

if __name__=='__main__':
    stats=Counter()
    for p in (5,7,11):
        for q in range(2,11):
            for L in (2*q,2*q+1,2*q+3):
                for w,b in ((1,2),(3,4),(2,2*p+1)):
                    check(p,q,L,w,b)
                    stats['checked_parameter_tuples']+=1
                    if q in (5,6):stats['q5_q6_tuples']+=1
                    if L==2*q:stats['stable_boundary_tuples']+=1
    print(dumps(dict(stats),indent=2))
