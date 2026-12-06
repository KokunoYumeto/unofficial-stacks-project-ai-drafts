"""Compute the spectra of SL2(F9) from its class algebra (2.A6)."""
from itertools import product
from collections import Counter
import numpy as np
def add(x,y):
    return (x%3+y%3)%3+3*((x//3+y//3)%3)
def mul(x,y):
    a,b=x%3,x//3;c,d=y%3,y//3
    return (a*c-b*d)%3+3*((a*d+b*c)%3)
def neg(x):return mul(2,x)
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (add(mul(a,e),mul(b,g)),add(mul(a,f),mul(b,h)),add(mul(c,e),mul(d,g)),add(mul(c,f),mul(d,h)))
def inv(A):
    a,b,c,d=A;return d,neg(b),neg(c),a
I=(1,0,0,1);Z=(2,0,0,2)
G={A for A in product(range(9),repeat=4) if add(mul(A[0],A[3]),neg(mul(A[1],A[2])))==1}
assert len(G)==720
classes=[];ix={}
for a in [I,Z,*sorted(G)]:
    if a in ix:continue
    C={mm(mm(g,a),inv(g)) for g in G};ix.update({x:len(classes) for x in C});classes.append(C)
size=np.array(list(map(len,classes)));n=len(classes);assert n==13
M=np.zeros((n,n,n))
for i,C in enumerate(classes):
    for j,D in enumerate(classes):
        counts=Counter(ix[mm(x,y)] for x in C for y in D)
        M[i,:,j]=[counts[k]/size[k] for k in range(n)]
assert np.max(abs(M-np.rint(M)))==0
rng=np.random.default_rng(684390)
_,V=np.linalg.eig(np.tensordot(rng.normal(size=n)+1j*rng.normal(size=n),M,axes=1))
Vinv=np.linalg.inv(V)
ch=[]
for k in range(n):
    eig=np.array([(Vinv@A@V)[k,k] for A in M])
    d=round(np.sqrt(720/sum(abs(eig)**2/size)))
    ch.append(d*eig/size)
ch=np.array(ch)
assert np.max(abs((ch*size)@ch.conj().T/720-np.eye(n)))<1e-8
degrees=[]
for c in ch:
    d=round(c[0].real);negative=abs(c[1]+d)<1e-8
    if negative:degrees.append(d)
    for j,C in enumerate(classes[2:],2):
        a=next(iter(C)); powers=[0];v=a
        while v!=I:powers.append(ix[v]);v=mm(v,a)
        z=np.fft.fft(c[powers])/len(powers)
        m=np.rint(z.real).astype(int)
        assert max(abs(z-m))<1e-8 and min(m)>=0 and sum(m)==d
        if negative:assert 2*max(m)<=d
        elif d>1:assert 5*max(m)<=3*d
print('SL2(9) class algebra',len(G),'elements,',n,'classes; spin degrees',sorted(degrees))
assert sorted(degrees)==[4,4,8,8,10,10]
