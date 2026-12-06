"""Replay the printed 62 cubic and 59 quartic tables and all 3,859 archived rank-one local cokernels."""
import argparse
import hashlib
import json
import re
from collections import Counter
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
from zipfile import ZipFile

from cypari import pari
from mpmath import iv
from sympy import factorint
from height_box import selmer_spaces


def rows(paper, label):
    table = paper.split('label{tab-selmer-'+label+'}',1)[1].split(r'\end{longtable}',1)[0]
    return {int(cols[0]):cols[1:] for cols in [line.split(r'\\')[0].split('&') for line in table.splitlines() if re.match(r'^-?\d+&',line)]}


def val(n,p):
    return int(pari.valuation(n,p))


def verify_cutoff(N,M,target):
    c=2*iv.pi/iv.sqrt(N)
    assert (c*(M-1)).b<target and (c*M).a>=target


def printed(paper):
    iv.dps=50
    inputs=rows(paper,'cubic62-inputs')
    analytic=rows(paper,'cubic62-analytic')
    saturation=rows(paper,'cubic62-saturation')
    groups=rows(paper,'cubic62-two-descent')
    assert len(inputs)==62 and set(inputs)==set(analytic)==set(saturation)==set(groups)
    quotient_sizes=Counter();height_bounds=Counter()
    for D,entry in inputs.items():
        xx,yy,q,m,J=map(int,entry);a=D%2
        E=pari.ellinit([0,0,a,0,(D*D-a)//4]);P=[xx,yy]
        assert pari.ellisoncurve(E,P) and pari.ellorder(E,P)==0
        u,v=xx,1
        for _ in range(4):
            u,v=u**4-2*D*D*u*v**3,4*u**3*v+D*D*v**4
            g=gcd(u,v);u//=g;v//=g
        b=max(abs(u),abs(v)).bit_length()
        c=max(1+2*D*D,4+D*D).bit_length()
        U=(b+Q(c,3))*Q(693147181,256000000000)
        mu=Q(2*((D*D//8).bit_length()-1),9)
        assert m*m*U/mu<J<=19
        height_bounds[J]+=1
        prime,rr,ss,det=saturation[D];rr,ss,det=map(int,(rr,ss,det))
        if prime.isdigit():
            p=int(prime)
            F=pari.ellinit([0,0,a,0,(D*D-a)//4],p)
            n=int(pari.ellcard(F))
            assert n%2==0 and len(pari.ellmul(F,P,n//2))==2
        else:assert J<=4
        delta=8*yy+4*a-4*D
        assert (val(D,rr)*val(delta,ss)-val(D,ss)*val(delta,rr))%3==det!=0
        N,M,eps=map(int,analytic[D]);verify_cutoff(N,M,50)
        assert eps<=126
        K=pari('x')**3+16*D*D
        assert pari.polisirreducible(K) and abs(pari.nfdisc(K))==int(groups[D][0])
        A=pari.ellglobalred(pari.ellinit([0,0,0,0,16*D*D]))
        C=pari.ellglobalred(pari.ellinit([0,0,0,0,-432*D*D]))
        assert int(A[0])==int(C[0])==N
        cf=C[1][0]/A[1][0]
        qc=A[2]/(cf*C[2]);assert qc in (9,81)
        quotient_sizes[int(qc)]+=1
    quart=rows(paper,'quartic59-generators')
    an=rows(paper,'quartic59-analytic')
    assert set(quart)==set(an) and len(quart)==59
    for D,entry in quart.items():
        X,Y=map(Q,entry[:2]);ce,cg,ug=map(int,entry[2:])
        assert Y**2==X**3-D*X
        N,M=int(an[D][0]),int(an[D][1])
        verify_cutoff(N,M,18)
        assert Q(an[D][2])>0 and Q(an[D][3])<Q('0.079')
        for k,c,u in [(-D,ce,1),(4*D,cg,ug)]:
            E=pari.ellinit([0,0,0,k,0])
            R=pari.ellglobalred(E)
            assert (int(R[0]),int(R[1][0]),int(R[2]),int(pari.ellrootno(E)))==(N,u,c,-1)
    return {'cubic_bounds_J':dict(height_bounds),'companion_quotient_if_base_is_9':dict(quotient_sizes),'quartic_rows':len(quart)}


def cokernels(z):
    (path,)=[p for p in z.namelist() if p.endswith('/cubic_rank1_height_upper_inputs.txt')]
    data=z.read(path);counts=Counter();sharp=Counter()
    for line in data.decode().splitlines():
        name,*v=line.split(); D=int(name[2:]);coeff=list(map(int,v[:5]))
        _,x,y,den=map(int,v[5:]);G=[pari(x)/den,pari(y)/den]
        E=pari.ellinit(coeff);assert pari.ellisoncurve(E,G)
        c=int(pari.elllocalred(E,3)[3]); H=pari.ellmul(E,G,3*c)
        X,Y=4*H[0],8*H[1]+4*(D%2)
        order=3**(val(-X/Y,3)-2)
        assert order in (1,3,9,27)
        counts[order]+=1
        _,A,_,B=selmer_spaces(D,{int(p):int(e) for p,e in factorint(D).items()})
        if len(A)+len(B)==2:sharp[order]+=1
    assert list(sorted(counts.values()))==[30,77,328,3424]
    return {'full':dict(counts),'sharp':dict(sharp),'input_sha256':hashlib.sha256(data).hexdigest()}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('december_paper',type=Path)
    parser.add_argument('runA_workbench_zip',type=Path)
    args=parser.parse_args()
    answer=printed(args.december_paper.read_text())
    with ZipFile(args.runA_workbench_zip) as z: answer['rank_one_localization']=cokernels(z)
    print(json.dumps(answer,sort_keys=True,indent=2))
