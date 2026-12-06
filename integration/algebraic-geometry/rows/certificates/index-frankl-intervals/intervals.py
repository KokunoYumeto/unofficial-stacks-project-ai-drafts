"""Outward-rounded independent proofs for four scalar boxes at three activities.

Inputs are rational. Decimal.ln and Decimal.exp are correctly rounded to nearest
at the specified precision; one adjacent decimal on either side encloses each
value. Subsequent interval operations use arbitrary-precision integers.
"""
from decimal import Decimal, getcontext, ROUND_FLOOR, ROUND_CEILING
from functools import lru_cache
import json

getcontext().prec=60
scale=10**16
def up(a,b): return -((-a)//b)
class I(tuple):
    def __new__(cls,a,b=None): return super().__new__(cls,(a,a if b is None else b))
    def __add__(self,y):return I(self[0]+y[0],self[1]+y[1])
    def __neg__(self):return I(-self[1],-self[0])
    def __sub__(self,y):return self+-y
    def __mul__(self,y):
        cs=[v*w for v in self for w in y]
        return I(min(cs)//scale,up(max(cs),scale))
def rat(a,b=1):return I(a*scale//b,up(a*scale,b))
def rounded(v):
    lo=int((v.next_minus()*scale).to_integral_value(rounding=ROUND_FLOOR))
    hi=int((v.next_plus()*scale).to_integral_value(rounding=ROUND_CEILING))
    return I(lo,hi)
def ln(q):return I(rounded((Decimal(q[0])/scale).ln())[0],rounded((Decimal(q[1])/scale).ln())[1])
one=rat(1)
zero=rat(0)
half=rat(1,2)
log2=ln(rat(2))
rec_e=rounded(Decimal(-1).exp())
@lru_cache(maxsize=None)
def entropy_atom(n):
    if n in (0,scale):return zero
    x=I(n)
    return -x*ln(x)
def U(x):
    a,b=map(entropy_atom,x)
    return I(min(a[0],b[0]),max(a[1],b[1],rec_e[1] if x[0]<=rec_e[1] and x[1]>=rec_e[0] else 0))
def h(x):
    a,b=[entropy_atom(n)+entropy_atom(scale-n) for n in x]
    return I(min(a[0],b[0]),max(a[1],b[1],log2[1] if x[0]<=half[0]<=x[1] else 0))
def S(x):
    a=I(x[0])-entropy_atom(scale-x[0])
    b=I(x[1])-entropy_atom(scale-x[1])
    return I(a[0],b[1])
def minimum(a,b):return I(min(a[0],b[0]),min(a[1],b[1]))
def maximum(a,b):return I(max(a[0],b[0]),max(a[1],b[1]))
def activity(A,B,theta,lam,tail_only=False):
    L=ln(rat(A,B));alpha=one-theta;qstar=rat(B,A+B)
    def bound(mode,box):
        if mode==3:
            t,=box;r=one-t;s=one-r*r
            return theta*h(s)-h(t)+theta*L*t*r
        phi=box[0]
        if mode==0:x,y=zero,box[1]
        elif mode==1:x=y=box[1]
        else:x,y=box[1:]
        c=-(one-L)*phi*(one-phi)+phi*S(phi)
        def g(v):return (phi+phi-one)*U(v)+(one-phi)*S(v)-S(phi*v)
        q=maximum(maximum(zero,x+y-one),minimum(qstar,minimum(x,y)))
        k=h(q)-L*q-half*(h(x)+h(y))+L*half*(x+y)
        return theta*(c+half*(g(x)+g(y)))+alpha*k-(lam-phi-phi)*(half*(x+y)-phi)
    answer=[]
    for mode,root in enumerate([(I(scale//2,3*scale//4),I(0,scale)),
                      (I(scale//2,3*scale//4),I(0,scale)),
                      (I(3*scale//4,21*scale//25),I(0,scale),I(0,scale)),
                      (I(scale//1000,4*scale//25),)]):
        if tail_only:
            if mode!=3:continue
            root=(I(scale//1000,7*scale//50),)
        stack=[root];leaves=0;low=None
        while stack:
            box=stack.pop()
            v=bound(mode,box)
            if v[0]>0:
                leaves+=1
                low=v[0] if low is None else min(low,v[0])
                continue
            j=max(range(len(box)),key=lambda i:box[i][1]-box[i][0])
            a,b=box[j];m=(a+b)//2
            if m in (a,b):raise ValueError((mode,box,v))
            stack.extend((box[:j]+(I(a,m),)+box[j+1:],box[:j]+(I(m,b),)+box[j+1:]))
        answer.append(dict(mode=mode,leaves=leaves,lower_numerator=low))
    return dict(activity=[A,B],denominator=scale,domains=answer)
if __name__=='__main__':
    print(json.dumps([activity(33,20,rat(33,50),rat(69,50)),
                      activity(13,8,rat(2,3),rat(139,100)),
                      activity(81,50,rat(2,3),rat(13913,10000)),
                      activity(8,5,rat(13,20),zero,tail_only=True)],indent=2))
