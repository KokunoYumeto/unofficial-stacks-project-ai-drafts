"""Check the three identities of the weight-five coefficient lemma over the integers.
The upper-right entry in a word-specific triangular representation is precisely
the coefficient of that word in the integral noncommutative Magnus expansion.
Run with Python and NumPy. Output is a JSON report; assertions test each column.
"""
import json
from functools import lru_cache
from itertools import product
from math import gcd
import numpy as np

def lyndon(w):
    return all(w<w[j:]+w[:j] for j in range(1,len(w)))

def inverse(a):
    n=len(a); unit=np.eye(n,dtype=object); z=unit-a
    out=unit.copy(); term=unit
    for _ in range(n-1):
        term=term@z
        out+=term
    return out

@lru_cache(None)
def coefficient(w,query,cycle):
    n=len(query)+1
    unit=np.eye(n,dtype=object)
    def transition(letter):
        a=unit.copy()
        for i,c in enumerate(query):
            if c==letter: a[i,i+1]=1
        return a
    X,Y=transition('x'),transition('y')
    Z=inverse(Y)@inverse(X)
    images={'F':(X,Y),'YX':(Y,X),'ZX':(Z,X),'YZ':(Y,Z)}
    left,right=images[cycle]
    @lru_cache(None)
    def evaluate(v):
        if len(v)==1: return left if v=='x' else right
        j=next(i for i in range(1,len(v)) if lyndon(v[i:]))
        a,b=evaluate(v[:j]),evaluate(v[j:])
        return a@b@inverse(a)@inverse(b)
    return int(evaluate(w)[0,n-1])

A1={'xxxxy':36,'xxxyy':-18,'xxyxy':24,'xxxxyy':66,'xxxyxy':24,'xxyyxy':6}
B1={'xxxyy':26,'xxxxxy':66,'xxxyxy':-12}
A2={'xxxxy':-4,'xxxyy':-1,'xxyxy':6,'xxxxyy':5,'xxxyxy':-4,'xxyyxy':-1,'xxxxyyy':8,'xxxyxyy':8,'xxyxxyy':-4,'xxyxyxy':8,'xxxyyxyy':8,'xxyxyyxy':8}
B2={'xxxyy':-5,'xxxxxy':-7,'xxxyxy':-6,'xxyxyy':8,'xxxxxyy':4,'xxxyxxy':4,'xxxyxyy':8,'xxxyyxy':8,'xxxxxyyy':8,'xxxxyxyy':8,'xxxyxyxy':8,'xxyxxyxy':8}
def run():
    out={}
    for n in range(5,10):
        words=[''.join(q) for q in product('xy',repeat=n) if lyndon(''.join(q))]
        last=[]
        for w in words:
            def F(q):return coefficient(w,q,'F') if n<=len(q) else 0
            def I(q):return F(q)+coefficient(w,q,'YX') if n<=len(q) else 0
            def II(q):return F(q)+coefficient(w,q,'ZX')+coefficient(w,q,'YZ') if n<=len(q) else 0
            def combo(a,b):return sum(c*I(q) for q,c in a.items())+sum(c*II(q) for q,c in b.items())
            a,c5,c7,c9=map(F,['xxxxy','xyxyx','xyxyxyx','xyxyxyxyx'])
            assert 3*(c5+2*a)==combo(A1,B1),(w,'c5')
            assert (9*(c7-5*a)-combo(A2,B2))%16==0,(w,'c7')
            assert (int(w in {'xxxyy','xxyxy','xxxyxy'})-I('xxxxyyy')-I('xyxxxyyy')-II('xxyxxy')-II('xyxyyyy'))%2==0,(w,'parity')
            assert (c9-2*int(w in {'xxxxy','xxxyy','xxyxy','xxxyxy'}))%4==0,(w,'c9')
            last.append(c9)
        out[n]={'columns':len(words),'c9_gcd':gcd(*last),'c9_nonzero_mod4':{w:c%4 for w,c in zip(words,last) if c%4}}
        if n<=6:out[n]['c9']=last
    return out

if __name__=='__main__':print(json.dumps(run(),indent=2))
