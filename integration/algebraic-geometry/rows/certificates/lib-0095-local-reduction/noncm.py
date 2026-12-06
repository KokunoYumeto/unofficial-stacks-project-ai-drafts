"""Verify the 598 printed models and basis coordinates, and four octic units from the primary TeX; cypari required."""
import argparse
import json
import re
from collections import Counter
from math import isqrt
from pathlib import Path
from fractions import Fraction as Q

from cypari import pari
from sympy import Matrix, factorint


def positive_sqrt(r):
    n,d=isqrt(r.numerator),isqrt(r.denominator)
    assert n*n==r.numerator and d*d==r.denominator
    return Q(n,d)


def model(j):
    k=27*j/(4*(1728-j))
    v={int(p):int(e) for p,e in factorint(abs(k.numerator)).items()}
    for p,e in factorint(k.denominator).items():v[int(p)]=-int(e)
    s=Q(1)
    for p,e in v.items():s*=Q(p)**min(3*e//4,4*e//6)
    a,b=k**3/s**4,k**4/s**6
    assert a.denominator==b.denominator==1
    return int(a),int(b)


def value(z):
    return Q(z.replace('$','').replace(r'\allowbreak{}','').replace(r'^{\ast}','').strip())


def printed_models(paper):
    tab=paper.split('label{tab-selmer-s6-leading-data}',1)[1].split(r'\end{longtable}',1)[0]
    counts=Counter();limits=Counter();stars=[];points=0
    for line in tab.splitlines():
        if not re.match(r'^\$-?\d+',line):continue
        jcol,n,r,v,cols=line.split('&')
        j=value(jcol);N,rank,near=int(n),int(r),int(v)
        A,B=model(j)
        E=pari.ellinit([0,0,0,A,B])
        red=pari.ellglobalred(E)
        assert int(red[0])==N and int(red[1][0])==1 and int(pari.ellrootno(E))==(-1)**rank
        assert Q(1728*4*A**3,4*A**3+27*B**2)==j
        xs=[value(z) for z in re.findall(r'\$([^$]+)\$',cols)]
        assert len(xs)==rank
        ps=[]
        for x in xs:
            y=positive_sqrt(x**3+A*x+B)
            P=[pari(str(x)),pari(str(y))]
            assert pari.ellisoncurve(E,P) and pari.ellorder(E,P)==0
            points+=1;ps.append(P)
        assert pari.matdet(pari.ellheightmatrix(E,ps))>0
        counts[rank,near]+=1;limits[rank,N>3*10**10]+=1
        if r'\ast' in jcol:stars.append(str(j))
    assert sum(counts.values())==598 and len(stars)==31
    return {'basis_points':points,'starred':stars,'rank_and_analytic_centre':{str(k):v for k,v in sorted(counts.items())},'rank_and_conductor_over_30_billion':{str(k):v for k,v in sorted(limits.items())},'height_check':'The determinants of PARI real height matrices were positive. These floating checks supplement the separate rigorous source enclosures.'}


def octic(paper):
    tab=paper.split('label{tab-selmer-noncm3-units}',1)[1].split(r'\end{longtable}',1)[0]
    raw={}; lab=None
    for line in tab.replace(r'\allowbreak{}','').splitlines():
        if '&' not in line or not line.strip().endswith(r'\\'):continue
        label,desc,num=[k.strip().strip('$') for k in line.split(r'\\',1)[0].split('&')]
        if desc=='d':
            lab=label;raw[lab]=[int(num),[]]
        elif desc.startswith('n_'):raw[lab][1].append(int(num))
    x=pari('x');f=x**8+1058*x**6+312984*x**4-8163248688
    pari.set_real_precision(650)
    b=pari.bnfinit(f,1);g=pari.Mod(x,f)
    rows=[];characters=[]
    for i in range(1,5):
        den,nums=raw['u_{'+str(i)+'}']
        t=sum(int(n)*g**j for j,n in enumerate(nums))/den
        assert abs(pari.norm(t))==1
        vec=list(pari.bnfisunit(b,t));assert len(vec)==5
        rows.append([int(z) for z in vec[:4]])
        chis=[]
        for q,r,h in [(61,25,2),(61,36,2),(73,21,5),(157,19,5)]:
            u=sum(n*pow(r,j,q) for j,n in enumerate(nums))*pow(den,-1,q)%q
            residues=[pow(h,(q-1)//3*j,q) for j in range(3)]
            chis.append(residues.index(pow(u,(q-1)//3,q)))
        characters.append(chis)
    mat=Matrix(characters).T;assert mat.det()%3==2
    assert abs(Matrix(rows).det())==1
    return {'polynomial':str(f),'PARI_class_invariants':[int(s) for s in b.bnf_get_cyc()],'unit_basis_coordinates':rows,'unit_determinant':int(Matrix(rows).det()),'cubic_character_matrix':mat.tolist().__str__(),'certification_scope':'The relation and unit computation gives the stated PARI class and unit data. This program does not replace the unconditional class-bound proof. The independent character matrix detects 3-saturation unconditionally.'}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path)
    source=p.parse_args().source.read_text()
    print(json.dumps({'leading':printed_models(source),'octic':octic(source)},indent=2))
