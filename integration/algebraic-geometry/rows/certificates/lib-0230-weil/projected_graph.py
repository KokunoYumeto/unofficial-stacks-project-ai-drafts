"""Independent reduction of signed graph comparisons to exact modular arithmetic.

From integration/: python rows/certificates/lib-0230-weil/projected_graph.py
Requires NumPy and a C++17 compiler. Exterior classes are evaluated on four
fixed integral vectors, with their values taken modulo 2^64. Genuine equality
would survive both operations. A disjointness result is therefore conclusive;
a collision would make this certificate fail.
"""
from itertools import combinations, permutations, product
import argparse
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, numpy as np
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--seed',type=int,default=7320306)
rng=np.random.default_rng(parser.parse_args().seed)
vectors=rng.bit_generator.random_raw((4,2,4))
D=defaultdict(set)
Z=defaultdict(set)
mask=(1<<64)-1
def mul(z,w):
    a,b=z; c,d=w
    return a*c-b*d,a*d+b*c-b*d
def neg(z):return -z[0],-z[1]
def conjugate(z):return z[0]-z[1],-z[1]
def norm(z):return z[0]**2-z[0]*z[1]+z[1]**2
def subtract(z,w):return z[0]-w[0],z[1]-w[1]
def det(z):return subtract(mul(z[0],z[3]),mul(z[1],z[2]))
def pair(i,a,b):
    u,v=vectors[i]
    return (a*u-b*v,b*u+(a-b)*v)
def exterior(rows):
    ans=0
    for perm in permutations(range(4)):
        v=rows[0][...,perm[0]]*rows[1][...,perm[1]]*rows[2][...,perm[2]]*rows[3][...,perm[3]]
        parity=sum(perm[i]>perm[j] for i,j in combinations(range(4),2))
        ans=ans-v if parity%2 else ans+v
    return ans
def graph_chart(I,H):
    # Evaluate the class represented by the two equations y=Hx.
    J=sorted(set(range(4))-set(I)); rows=[]
    for j,y in enumerate(J):
        a,b=H[2*j],H[2*j+1]
        left=pair(I[0],a[0],a[1]);right=pair(I[1],b[0],b[1])
        rows.extend(vectors[y][k]-left[k]-right[k] for k in range(2))
    return exterior(rows)
def catalogue():
    elements=sorted((a,b) for a,b in product(range(-3,4),repeat=2) if norm((a,b))<=9)
    elem=np.array(elements,dtype=np.int64)
    norms=np.array([norm(z) for z in elements])
    perms=np.array(list(product(range(len(elem)),repeat=4)),dtype='int16')
    total=norms[perms].sum(axis=1)
    keep=total<=9
    perm=perms[keep];total=total[keep]
    u,v=elem[perm].transpose(2,1,0)
    H=list(zip(u,v));d=det(H);delta=norm(d)
    half=1+delta+total
    n=len(perm)
    idmatrix=[(np.ones(n,dtype=int),np.zeros(n,dtype=int)),(np.zeros(n,dtype=int),np.zeros(n,dtype=int)),
              (np.zeros(n,dtype=int),np.zeros(n,dtype=int)),(np.ones(n,dtype=int),np.zeros(n,dtype=int))]
    for I in combinations(range(4),2):
        J=sorted(set(range(4))-set(I)); M=[None]*4
        for j,i in enumerate(I):M[i]=idmatrix[2*j:2*j+2]
        for j,i in enumerate(J):M[i]=H[2*j:2*j+2]
        z=mul(det(M[0]+M[1]),conjugate(det(M[2]+M[3])))
        zero=(norm(z)==0)&(half<=7)
        nonzero=(norm(z)>0)&(half<=11)&np.isin(delta,[1,3,4])&(I in [(0,1),(2,3)])
        if I==(2,3):nonzero &= delta!=1
        select=zero|nonzero
        hh=[(a[select,None].astype('uint64'),b[select,None].astype('uint64')) for a,b in H]
        val=graph_chart(I,hh)
        for degree,x,y,h in zip(half[select],z[0][select],z[1][select],val):
            if x or y:D[int(degree),int(x),int(y)].add(int(h))
            else:Z[int(degree)].add(int(h))
    line=[z for z in elements if norm(z) in [3,4]]
    for j,k in combinations(range(4),2):
        for ell in set(range(4))-{j,k}:
            for a,b in product(line,repeat=2):
                if norm(a)==norm(b):continue
                y=pair(j,*[np.uint64(t%2**64) for t in b])
                x=pair(k,*[np.uint64(t%2**64) for t in a])
                Z[7].add(int(exterior([*vectors[ell],y[0]-x[0],y[1]-x[1]])))
    assert [len(Z[d]) for d in range(1,8)]==[6,72,288,180,1440,864,1440]
def diag(a,b):
    h=[a,(0,0),(0,0),b]; h=[tuple(np.uint64(v%2**64) for v in z) for z in h]
    return int(graph_chart((0,1),h))
if __name__=='__main__':
    with np.errstate(over='ignore'):
        catalogue()
        one=(1,0);om=(0,1);om2=(-1,-1)
        target=(diag(one,neg(om))+diag(one,neg(om2))+diag(om,neg(one))
                -diag(neg(om),neg(om))-diag(neg(om2),neg(one))-diag(neg(om2),neg(om2)))&mask
    with TemporaryDirectory() as tmp:
        f=Path(tmp)/'catalogue'
        with open(f,'w') as out:
            print(target,file=out)
            for d,vs in Z.items():
                for w in vs:print(d,0,0,w,file=out)
            for (d,x,y),vs in D.items():
                for w in vs:print(d,x,y,w,file=out)
        bin=Path(tmp)/'check'
        subprocess.run(['c++','-std=c++17','-O2',str(Path(__file__).with_name('projected_graph.cpp')),'-o',str(bin)],check=True)
        with open(f) as inp:subprocess.run([str(bin)],stdin=inp,check=True)
