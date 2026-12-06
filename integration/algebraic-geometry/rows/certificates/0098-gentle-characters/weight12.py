"""Verify the weight-twelve functional in the primitive rational Lyndon basis."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations,product
from math import gcd,isqrt,lcm
from pathlib import Path
import numpy as np
from weights import words,lie_word,echelon,ihara

def reconstruct(r,m):
    bound=isqrt(m//2);a,b=m,r;s,t=0,1
    while abs(b)>bound:
        q=a//b;a,b=b,a-q*b;s,t=t,s-q*t
    if not t or abs(t)>bound or gcd(b,t)!=1:return None
    return Fraction(b,t)

@lru_cache(None)
def rational_basis(n):
    W=words(n);b=np.array([lie_word(w) for w in W],dtype=np.int64)
    l=np.array([int(s,2) for s in W]);j=np.array([int(s,2) for s in words(n+1)])
    f=b.copy()
    for k in range(n):
        t=f.reshape(len(b),1<<k,2,1<<(n-k-1));x=t[:,:,0,:].copy()
        t[:,:,0,:]=-x;t[:,:,1,:]-=x
    m=(1<<n)-1
    eq=np.concatenate((b[:,l]+b[:,m-l],(1-(j>>n))*b[:,j&m]-(1-(j&1))*b[:,j>>1]-f[:,j&m]+f[:,j>>1]),axis=1).T
    mod=1;piv=None
    for prime in (101,103,107,109,113,127,131,137,139,149):
        red,_,pc=echelon(eq%prime,prime)
        if piv is not None and piv!=pc:continue
        piv=pc;free=[i for i in range(len(b)) if i not in piv]
        k=np.zeros((len(free),len(b)),dtype=object)
        for v,z in enumerate(free):k[v,z]=1;k[v,pc]=(-red[:len(pc),z].astype(np.int32))%prime
        if mod==1:res=k
        else:res=res+mod*((k-res)*pow(mod,-1,prime)%prime)
        mod*=prime
        sol=[];ok=True
        for row in res:
            vec=[reconstruct(int(x),mod) for x in row]
            if any(x is None for x in vec):ok=False;break
            d=lcm(*(x.denominator for x in vec));ints=[int(d*x) for x in vec]
            if max(map(abs,ints),default=0)>2**25:ok=False;break
            if np.any(eq@np.array(ints,dtype=np.int64)):ok=False;break
            sol.append(ints)
        if ok:
            coef=np.array(sol,dtype=np.int64);assert not np.any(eq@coef.T)
            return b,l,free,coef,coef@b
    raise ValueError(('rational reconstruction failed',n))

def bracket(q,v):
    def D(a,b):
        i,j=a.size.bit_length()-1,b.size.bit_length()-1;y=np.array([0,1])
        dy=np.outer(y,a).ravel()-np.outer(a,y).ravel()
        o=np.zeros(1<<(i+j),dtype=np.int64)
        for k in range(j):
            part=b.reshape(1<<k,2,1<<(j-k-1))[:,1,:]
            o+=(part[:,None,:]*dy[None,:,None]).ravel()
        return o
    return np.outer(q,v).ravel()-np.outer(v,q).ravel()+D(q,v)-D(v,q)

b,l,free,K,assoc=rational_basis(12)
ell=np.array([-4,1,8,-4,-17,14,84],dtype=np.int64)
assert len(K)==7
for i in (3,5):
    for q,v in product(rational_basis(i)[-1],rational_basis(12-i)[-1]):
        z=bracket(q,v);c=[]
        for k,w in enumerate(l):c.append(z[w]);z=z-z[w]*b[k]
        assert not np.any(z)
        xy=[Fraction(int(c[j]),int(K[k,j])) for k,j in enumerate(free)]
        assert sum(a*int(d) for a,d in zip(xy,ell))==0
rows=np.array([[180,-110,-160,296,214,-364,-167700],[-13609,3331,-582,8438,-6239,-1104,-900331],[-2160,1200,840,-960,-1800,2400,1150800],[480,-300,-360,540,540,-840,-394680],[-2702,1870,3472,-6964,-3554,7240,3662710]],dtype=np.int64)
mult=np.array([-192329,472,-26842,-107926,-11870])
assert np.all(mult@rows==698922*ell)
assert 698922%13 and any(ell%13)
print('The primitive functional kills every rational bracket; the five integer rows give exactly 698922 times the functional.')

# Recover the five coefficient rows, without source tables, using the free
# derivation representation. A letter 0,1,2 denotes a,b,c, respectively.
from collections import defaultdict
def operator(edges):
    d=[defaultdict(int) for _ in range(3)]
    for i,j in edges:
        if j==3:
            for v in range(3):d[v][(i,v)]+=1;d[v][(v,i)]-=1
        else:
            for v,k in [(i,j),(j,i)]:d[v][(v,k)]+=1;d[v][(k,v)]-=1
    return [{key:c for key,c in t.items() if c} for t in d]

def apply(data,d,transpose):
    out=defaultdict(int)
    for w,c in data.items():
        for i in range(len(w)-int(transpose)):
            if transpose:
                pair=w[i:i+2]
                for k,t in enumerate(d):
                    if pair in t:out[w[:i]+(k,)+w[i+2:]]+=c*t[pair]
            else:
                for pair,a in d[w[i]].items():out[w[:i]+pair+w[i+1:]]+=c*a
    return {w:c for w,c in out.items() if c}

def middle(start,ops,transposed):
    maps=[{start:1}]
    for n in range(6):
        if transposed:maps=[apply(t,d,True) for t in maps for d in ops]
        else:maps=[apply(t,d,False) for d in ops for t in maps]
    mat=np.zeros((64,3**7),dtype=np.int64)
    for i,t in enumerate(maps):
        for w,c in t.items():mat[i,sum(x*3**j for j,x in enumerate(w))]=c
    return mat

def tested_row(input_letter,output_word):
    P=[(1,[(0,1)],[(1,2)]),(1,[(0,1),(0,2)],[(1,3),(2,3)]),(1,[(1,2)],[(2,3)]),(-1,[(0,1)],[(1,2),(1,3)]),(-1,[(0,2),(1,2)],[(2,3)])]
    coeff=np.zeros((64,64),dtype=np.int64)
    for sign,X,Y in P:
        operators=(operator(X),operator(Y))
        left=middle(tuple('abc'.index(c) for c in output_word),operators,True)
        right=middle(('abc'.index(input_letter),),operators,False)
        coeff+=sign*(left@right.T)
    return assoc@coeff.ravel()
samples=[('a','aaaaaaabcbcbc'),('a','acbaacaaabcba'),('b','aaaabacaacabb'),('b','baaacacbaabac'),('a','abbacbaaacaca')]
for (v,w),row in zip(samples,rows):
    computed=tested_row(v,w);assert np.array_equal(computed,row),(w,computed,row)
print('Each of the 35 entries of the pentagon coefficient matrix is reproduced over the integers.')
