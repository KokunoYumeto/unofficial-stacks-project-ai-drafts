"""Compute the relation of the first two nonzero Pollack brackets over Z."""
from collections import defaultdict
from math import gcd
import json

def clean(poly):
    return {w:c for w,c in poly.items() if c}
def add(p,q,k=1):
    r=defaultdict(int,p)
    for w,c in q.items():r[w]+=k*c
    return clean(r)
def mul(p,q):
    r=defaultdict(int)
    for u,a in p.items():
        for v,b in q.items():r[u+v]+=a*b
    return clean(r)
def bracket(p,q):
    return add(mul(p,q),mul(q,p),-1)
A=[{'b':1}]
for i in range(10): A.append(bracket({'a':1},A[-1]))
def eps(k):
    v={}
    for j in range(k//2):
        v=add(v,bracket(A[j],A[k-1-j]),(-1)**j)
    return {'a':A[k],'b':v}
def deriv(e,poly):
    r=defaultdict(int)
    for word,c in poly.items():
        for i,letter in enumerate(word):
            for v,b in e[letter].items():
                r[word[:i]+v+word[i+1:]]+=c*b
    return clean(r)
def comm(e,f,x):
    return add(deriv(e,f[x]),deriv(f,e[x]),-1)
report={}
for x in 'ab':
    left=comm(eps(4),eps(10),x);right=comm(eps(6),eps(8),x)
    assert left=={w:3*c for w,c in right.items()}
    report[x]={'terms':len(right),'contents':[gcd(*left.values()),gcd(*right.values())]}
assert [report[x]['terms'] for x in 'ab']==[93,403] and all(report[x]['contents']==[3,1] for x in 'ab')
print(json.dumps(report,indent=2))
