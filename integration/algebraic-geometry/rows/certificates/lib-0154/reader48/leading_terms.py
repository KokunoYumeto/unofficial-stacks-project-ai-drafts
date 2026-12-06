"""Compute rational metabelian image ranks in weights five and nine."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from sympy import QQ
from sympy.polys.matrices import DomainMatrix

def sub(a, b):
    result = defaultdict(int, a)
    for word, coefficient in b.items():
        result[word] -= coefficient
    return {w:c for w,c in result.items() if c}

def mul(a, b):
    result = defaultdict(int)
    for p, u in a.items():
        for q, v in b.items():
            result[p + q] += u*v
    return {w:c for w,c in result.items() if c}

def bracket(a, b):
    return sub(mul(a,b), mul(b,a))

def lyndon(w):
    return all(w<w[i:] for i in range(1,len(w)))

@lru_cache(None)
def expansion(w):
    if len(w)==1:
        return {w:1}
    i=next(i for i in range(1,len(w)) if lyndon(w[i:]))
    return bracket(expansion(w[:i]),expansion(w[i:]))

@lru_cache(None)
def transform_word(w):
    if not w:
        return {'':1}
    a={'x':-1,'y':-1} if w[-1]=='x' else {'y':1}
    return mul(transform_word(w[:-1]), a)

def transform(a):
    result=defaultdict(int)
    for w,c in a.items():
        for k,d in transform_word(w).items():
            result[k]+=c*d
    return dict(result)

def image_ranks(n):
    basis=[expansion(''.join(w)) for w in product('xy',repeat=n) if lyndon(''.join(w))]
    x,y,xy={'x':1},{'y':1},{'x':1,'y':1}
    systems=[defaultdict(dict) for _ in range(3)]
    def append(system, identifier, expression, column):
        for w,c in expression.items():
            if c: systems[system][(identifier,w)][column]=QQ(c)
    for i,f in enumerate(basis):
        append(0,0,bracket(f,y),i)
        append(0,0,bracket(xy,f),i+len(basis))
        swapped={w.translate(str.maketrans('xy','yx')):-c for w,c in f.items()}
        append(1,1,sub(f,swapped),i)
        append(1,2,sub(bracket(x,f),bracket(xy,transform(f))),i)
        upper=defaultdict(int)
        for w,c in f.items():
            if w[-1]=='x': upper[w.count('y')]+=c
        append(2,3,upper,i)
    def rank(kinds):
        records=[r for k in kinds for r in systems[k].values()]
        return DomainMatrix.from_dod(dict(enumerate(records)),(len(records),2*len(basis)),QQ).rank()
    return rank([0,2])-rank([0]), rank([0,1,2])-rank([0,1])

if __name__=='__main__':
    for n,expected in [(5,(3,1)),(9,(7,2))]:
        actual=image_ranks(n)
        assert actual==expected,(n,actual)
        print(n,actual)
