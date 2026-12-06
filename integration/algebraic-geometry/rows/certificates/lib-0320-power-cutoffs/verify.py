"""Finite direction oracle, independent brute-force merger, and primary cap comparisons."""
from bisect import bisect_left
from itertools import combinations,product
import json

def gate_weight(p,a,K,s):
    d=p**a
    return min((p-1)*d*s,K-(d-1)*s)
def best(p,a,K,data):
    # Positive integer positions. The two affine bounds meet at K/(p^(a+1)-1).
    denominator=p**(a+1)-1
    pos=bisect_left([s*denominator for s in data],K)
    adjacent=[i for i in (pos-1,pos) if 0<=i<len(data)]
    return max(gate_weight(p,a,K,data[i]) for i in adjacent)
def sample(p,q,v,g,E,w,b):
    A=(p*p-1)*p**q*E; n=v+g-1;D=(p+1)*E-b
    H=(p-1)*p**(2*n)*D
    x=[p**(2*j+1)*D-b for j in range(n)]
    y=[(p**(2*h)-1)*w for h in range(1,n+1)]
    k=(p-1)*x[-1]
    out=[]
    for a,orig in ((1,p*(p-1)*(p**(2*n-4)-1)*w-1),(2,p*p*(p-1)*(p**(2*n-7)*D-b)-1)):
        f=lambda s:gate_weight(p,a,k,s)
        X,Y=best(p,a,k,x),best(p,a,k,y)
        assert X==max(map(f,x)) and Y==max(map(f,y))
        cap=min(k-A,X,Y)
        # Check all simultaneous lower usable caps by Cartesian enumeration.
        assert cap==max(min(k-A,f(s),f(t)) for s,t in product(x,y))
        assert cap>=orig+1>A>A-(p*p-1)*p**a*b>0 and A+cap<H
        J0=A-(p*p-1)*p**a*b
        step=A+(p-1)*p**a*(p+1)*(p*E-b)
        steps=(cap-J0+step-1)//step
        assert J0+steps*step>=cap and J0+(steps-1)*step<cap
        out.append(dict(reindexed_power=a,printed_cap=orig,admissible_cap=cap,
                        noncanonical_index=max(range(n),key=lambda j:f(x[j])),
                        canonical_index=1+max(range(n),key=lambda h:f(y[h]))))
        k=cap
    return out
count=0
for p,q,vgap,g in product((5,7,11),range(5,9),range(3),range(3,6)):
    v=q+vgap
    for E in (p-1,2*(p-1),3*(p-1)):
        choices=sorted(set(s for s in (E+1,E+2,2*E-1,2*E+1,3*E+1,p*E-2,p*E-1) if s%p and E<s<p*E))
        for w,b in combinations(choices,2):
            sample(p,q,v,g,E,w,b)
            count+=1
print(json.dumps(dict(parameter_sets=count,checked_stages=2*count,
    example=dict(p=5,q=5,v=5,g=3,E=4,w=7,b=9,
          cutoffs=sample(5,5,5,3,4,7,9))),indent=2))
