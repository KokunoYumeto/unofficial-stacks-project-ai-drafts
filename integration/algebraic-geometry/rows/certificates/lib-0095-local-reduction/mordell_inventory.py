"""Exact normalized inventory, torsion translations of the ten nonprimitive markings, and 598 finite independence certificates."""
import argparse
import json
import re
from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
from pathlib import Path

from cypari import pari
from sympy import factorint,primerange
from noncm import model,value,positive_sqrt


@lru_cache(None)
def factors(n):
    return {int(p):int(e) for p,e in factorint(abs(n)).items()}


def mordell():
    inventory=defaultdict(list);exceptions={}
    div={Q(j):(n,x,y) for j,n,x,y in [('135/8',2,30,180),('47/56',2,282,5076),('189/2',2,7,21),('23/4',2,69,621),('-49/40',2,294,-5292),('-25/2',2,75,-675),('176/5',2,66,594),('128',3,6,-18),('-108/5',3,4,12),('-4/7',3,-12,-36)]}
    for b in range(1,201):
        for a in range(-200,201):
            if a==0 or gcd(a,b)!=1:continue
            c=a-1728*b
            v=Counter()
            for n,mult in [(1728,1),(a,2),(b,1),(c,3)]:
                for p,e in factors(n).items():v[p]+=e*mult
            B,u=1,1
            for p,e in v.items():
                q,r=divmod(e,6);B*=p**r;u*=p**q
            assert B*u**6==-1728*a*a*b*c**3
            x,y=Q(a*c,u*u),Q(a*c*c,u**3)
            assert y*y==x**3+B
            j=Q(a,b);inventory[B].append(str(j))
            if j in div:
                n,g,h=div[j];E=pari.ellinit([0,0,0,0,B]);G=[g,h]
                assert pari.ellisoncurve(E,G)
                difference=pari.ellsub(E,[pari(str(x)),pari(str(y))],pari.ellmul(E,G,n))
                if pari.ellorder(E,difference)==0:
                    difference=pari.elladd(E,[pari(str(x)),pari(str(y))],pari.ellmul(E,G,n))
                t=int(pari.ellorder(E,difference));assert t in (1,2,3,6)
                exceptions[str(j)]=[B,n,g,h,t]
    repeats={k:v for k,v in inventory.items() if len(v)>1}
    assert set(repeats)=={330750} and set(repeats[330750])=={'-189/2','32/49'}
    assert len(inventory)==48925 and len(exceptions)==10
    return {'model_count':len(inventory),'parameter_count':sum(map(len,inventory.values())),'duplicate':repeats,'exceptional_division_identities':exceptions}


def rankmod(rows,ell):
    mat=[[a%ell for a in row] for row in rows]
    if not mat:return 0
    i=0
    for col in range(len(mat[0])):
        pivot=next((k for k in range(i,len(mat)) if mat[k][col]),None)
        if pivot is None:continue
        mat[pivot],mat[i]=mat[i],mat[pivot]
        inv=pow(mat[i][col],-1,ell)
        mat[i]=[(v*inv)%ell for v in mat[i]]
        for k in range(i+1,len(mat)):
            c=mat[k][col];mat[k]=[(u-c*w)%ell for u,w in zip(mat[k],mat[i])]
        i+=1
    return i


def fp_key(P):
    return tuple(int(c) for c in P)


def independence(A,B,points):
    primes=list(primerange(5,1200))
    for ell in (3,5,7):
        rows=[];witness=[];exclude=None;rank=0
        for p in primes:
            if p==ell or (4*A**3+27*B**2)%p==0:continue
            E=pari.ellinit([0,0,0,A,B],p);N=int(pari.ellcard(E))
            if N%ell:
                if exclude is None:exclude=p
            elif rank<len(points) and all(x.denominator%p and y.denominator%p for x,y in points):
                images=[pari.ellmul(E,[pari(str(x)),pari(str(y))],N//ell) for x,y in points]
                gen=next((Q for Q in images if len(Q)>1),None)
                if gen is None:continue
                cyc={fp_key(pari.ellmul(E,gen,i)):i for i in range(ell)}
                if not all(fp_key(P) in cyc for P in images):continue
                row=[cyc[fp_key(P)] for P in images]
                n=rankmod(rows+[row],ell)
                if n>rank:
                    rank=n;rows.append(row);witness.append([p,N,list(fp_key(gen)),row])
            if rank==len(points) and exclude is not None:return [ell,exclude,witness]
    raise AssertionError((A,B,points))


def leading(paper):
    tab=paper.split('label{tab-selmer-s6-leading-data}',1)[1].split(r'\end{longtable}',1)[0]
    out={}
    for line in tab.splitlines():
        if not re.match(r'^\$-?\d+',line):continue
        jcol,n,r,v,cols=line.split('&');j=value(jcol);A,B=model(j)
        points=[]
        for z in re.findall(r'\$([^$]+)\$',cols):
            x=value(z);points.append((x,positive_sqrt(x**3+A*x+B)))
        out[str(j)]=independence(A,B,points)
    assert len(out)==598
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path)
    txt=p.parse_args().source.read_text()
    print(json.dumps({'mordell':mordell(),'finite_witnesses':leading(txt)},separators=(',',':')))
