"""Test both signs of arbitrarily deep cancellation against PARI's local reduction."""
from collections import Counter
from cypari import pari
import json

def nu(x,p):
    assert x
    n=0
    while x%p==0:
        x//=p
        n+=1
    return n

def symbol3(x):return 1 if x%3==1 else -1

def check(p,N,M,want):
    E=pari.ellinit([0,0,0,N**3*M,N**4*M**2])
    f,k,change,c=E.elllocalred(p)
    val=int(E[11].valuation(p))-12*int(change[0].valuation(p))
    got=(int(f),int(k),int(c),val)
    assert got==want,(p,N,M,got,want)

def main():
    trials=Counter()
    for v in list(range(3,65))+[96,128,256,512]:
        for z in [-11,-7,-5,-1,1,5,7,11]:
            for n in [1,2,4,-1]:
                N=27*n
                M=3**(v-3)*z-4*n
                if M%3==0 or not M:continue
                c=symbol3(n*z)
                if v==3: expected=(2,3,2,3) if (n*n*M)**2%9==4 else (3,2,1,3)
                elif v==4: expected=(4,2,1,4)
                elif v==5: expected=(3,4,2+c,5)
                elif v==6: expected=(2,-1,(3-c)//2,6)
                else: expected=(2,-(4+v-6),3+c,v)
                assert nu(4*N+27*M,3)==v
                check(3,N,M,expected)
                trials[3]+=1
        for w in [-7,-5,-3,-1,1,3,5,7]:
            for m in [-3,-1,1,3]:
                # Choose L=2^v*w and M=4m, whence N=2^(v-2)*w-27m is odd.
                N=2**(v-2)*w-27*m
                M=4*m
                unit=w*pow(N,-1,8)%8
                if v==3: expected=(7,-6,4 if unit%4==3 else 2,13)
                elif v in (4,5):expected=(6,-(v+4),4 if unit in (1,7) else 2,v+10)
                else:expected=(6,-(v+4),3+(-1)**v*(1 if unit in (1,3) else -1),v+10)
                assert nu(4*N+27*M,2)==v
                check(2,N,M,expected)
                trials[2]+=1
    return {'countsByPrime':dict(trials),'largestCancellation':512,'valuations':list(range(3,65))+[96,128,256,512]}
if __name__=='__main__':print(json.dumps(main()))
