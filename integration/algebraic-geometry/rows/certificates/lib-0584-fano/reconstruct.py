"""Rebuild integer equalizers, checking every equation including nonpivot columns."""
from pathlib import Path
from itertools import combinations, permutations, product
from math import gcd
from functools import reduce
from ctypes import CDLL, c_int, c_void_p
import json, numpy as np, scipy.linalg as sla
import os, tempfile, subprocess, argparse
from fractions import Fraction
here=Path(__file__).resolve().parent
shared=Path(tempfile.gettempdir())/'reader90_0584_pivots.so'
subprocess.run(['c++','-std=c++17','-O3','-shared','-fPIC',str(here/'pivots.cpp'),'-o',str(shared)],check=True)
fn=CDLL(str(shared)).pivots
fn.argtypes=[c_int,c_void_p,c_int,c_int,c_void_p]
def pivots(a,p):
    a=np.ascontiguousarray(a,dtype=np.int8)
    idx=np.zeros(min(a.shape),dtype=np.int32)
    count=fn(p,a.ctypes.data,*a.shape,idx.ctypes.data)
    return idx[:count]
def linear(c, x):
    return reduce(int.__xor__,(t for j,t in enumerate(c) if (x>>j)&1),0)
def unique(words):
    return list(dict.fromkeys(words))
def functional(f,x):return (f&x).bit_count()%2
allorders=list(permutations(range(1,8)))
natural=unique(tuple(linear(b,x) for x in range(1,8)) for b in permutations(range(1,8),3) if b[0]^b[1]!=b[2])
orbits=[]; unvisited=set(allorders)
while unvisited:
    o=min(unvisited); orbit={tuple(g[v-1] for v in o) for g in natural}
    assert len(orbit)==168 and orbit<=unvisited
    unvisited-=orbit;orbits.append(o)
assert len(orbits)==30
twice=unique(tuple(t for x in range(1,16) if (t:=linear(c,x))) for c in product(range(8),repeat=4) if len({linear(c,x) for x in range(16)})==8)
assert len(twice)==2520
def planes(o):
    return sorted(q for q in combinations(o,3) if q[0]^q[1]==q[2])
def matrix(o,kind):
    codes={'one':allorders,'two':twice,'natural':natural}[kind];pl=planes(o)
    rows=[]
    for a,b,c in pl:
        if kind=='natural':
            rows.append([tuple(sorted(range(3),key=lambda j:v.index((a,b,c)[j]))) for v in codes])
        else:
            vocab=[functional(i,a)+2*functional(i,b) for i in range(8)]
            rows.append([tuple(vocab[u] for u in v if vocab[u]) for v in codes])
    dictionary={w:j for j,w in enumerate(sorted(set().union(*(set(r) for r in rows))))}
    r=np.array([[dictionary[w] for w in sub] for sub in rows],dtype=np.int32)
    n=len(dictionary); mat=np.zeros((len(codes),6*n+1),dtype=np.int8)
    k=np.arange(len(codes))
    for j in range(6):
        mat[k,j*n+r[j+1]]+=1;mat[k,j*n+r[0]]-=1
    mat[:,-1]=1
    return mat
def solve(A,p,target):
    I=pivots(A,p); J=pivots(A[I,:].T,p)
    assert len(I)==len(J) and J[-1]==A.shape[1]-1
    M=A[np.ix_(I,J)].T
    b=np.zeros(len(J));b[-1]=target
    values=sla.solve(M,b,assume_a='gen')
    coeff=np.rint(values).astype(np.int64)
    verify=coeff @ A[I,:].astype(np.int64)
    if np.any(verify[:-1]) or verify[-1]!=target: raise ArithmeticError((p,target,len(I),max(np.abs(coeff-values)),np.max(abs(verify[:-1]))))
    factor=reduce(gcd,map(int,coeff),target)
    return {'mass':target//factor,'weights':{str(int(k)):int(z)//factor for k,z in zip(I,coeff) if z}}
one=[12,12,12,12,24,12,24,24,60,84,36,48,24,12,24,72,12,36,72,24,24,24,72,24,12,24,12,24,6,6]
two=[784,280,392,224,18200,308000,12320,43960,1960,10528,218680,132608,255136,3584,760760,1568,23548,112,448,784,110768,32032,28952,56,2800,17584,5152,56,3500,56]
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('start',type=int);parser.add_argument('stop',type=int);parser.add_argument('--out',type=Path,default=here/'witnesses');args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for i in range(args.start,args.stop):
        o=orbits[i];rec={'order':o}
        for kind,p,mass in [('one',11,one[i]),('two',3,two[i])]:
            a=matrix(o,kind)
            rec[kind]=solve(a,p,mass)
            if i==8 and kind=='two':rec['extra']=solve(a,5,84)
            if i==9 and kind=='one':
                e=solve(a[::-1],11,12);e['weights']={str(len(a)-1-int(k)):v for k,v in e['weights'].items()};rec['extra']=e
        (args.out/f'{i:02d}.json').write_text(json.dumps(rec,separators=(',',':'))+'\n')
        print(i,[(k,v['mass'],len(v['weights'])) for k,v in rec.items() if k!='order'],flush=True)
