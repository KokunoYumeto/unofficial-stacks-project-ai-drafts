"""Recompute every reduction and its saturation rank from the printed coordinates.
Usage: python finite_bases.py /path/to/integration/units/sources/lib-0244
"""
import itertools,json,math,re,sys
from fractions import Fraction as F
from pathlib import Path
from sympy import factorint, Matrix
S=Path(sys.argv[1])
def curve_add(P,Q,A,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and (y+v)%p==0:return None
    s=((3*x*x+A)*pow(2*y,-1,p) if P==Q else (v-y)*pow(u-x,-1,p))%p
    h=(s*s-x-u)%p
    return h,(s*(x-h)-y)%p
def multiple(k,P,A,p):
    Q=None
    while k:
        if k&1:Q=curve_add(Q,P,A,p)
        k//=2;P=curve_add(P,P,A,p)
    return Q
def red(P,p):
    if any(t.denominator%p==0 for t in P):return None
    return tuple(t.numerator*pow(t.denominator,-1,p)%p for t in P)
def rank(M,p):
    n=len(M[0])
    for rows in itertools.combinations(M,n):
        if int(Matrix(rows).det())%p:return n
    raise ArithmeticError((M,p))
def check(D,A,B,P,Q,t,tord,primes):
    P,Q,t=[tuple(map(F,R)) for R in [P,Q,t]]
    assert all(y*y==x*x*x+A*x+B for x,y in [P,Q,t]),D
    data={}
    for ell,places in primes.items():
        M=[];total=[]
        for q in places:
            assert (4*A**3+27*B**2)%q
            N=q+1+sum(0 if not (v:=(x**3+A*x+B)%q) else 1 if pow(v,(q-1)//2,q)==1 else -1 for x in range(q))
            assert N%ell==0 and N%(ell**2)!=0,(D,ell,q,N)
            imgs=[multiple(N//ell,red(T,q),A,q) for T in ([P,Q,t] if tord==ell else [P,Q])]
            g=next(R for R in imgs if R is not None)
            logs={multiple(j,g,A,q):j for j in range(ell)}
            M.append([logs[R] for R in imgs])
            total.append(N)
        data[ell]={'primes':places,'orders':total,'characters':M,'rank':rank(M,ell)}
    return data
cases={}
for name in ['local_cover_refinements','local_cover_refinements_cp9','local_cover_refinements_cp10']:
    txt=(S/(name+'.tex')).read_text()
    first={int(d):(int(x),int(y)) for d,x,y in re.findall(r'\$(\d+)\$&\$\((-?\d+),(-?\d+)\)\$',txt)}
    second={int(d):tuple(map(int,[a,b,z])) for d,a,b,z in re.findall(r'\$(\d+)\$&\$\\begin\{aligned\}a_D&=(-?\d+),.*?b_D&=(-?\d+),.*?d_D&=(\d+)',txt,re.S)}
    assert len(first)==len(second) in [4,5]
    for D,(a,b,z) in second.items():
        cubic=D in (102243,3576796);A,B=(0,16*D**2) if cubic else (-D,0)
        line=re.search('(?m)^'+str(D)+r'&([\d,]+)&([\d,]+)&([\d,]+)&([\d,]+)',txt)
        primes={ell:list(map(int,v.split(','))) for ell,v in zip([2,3,5,7],line.groups())}
        cases[D]=check(D,A,B,first[D],(F(a,z*z),F(b,z**3)),(0,4*D if cubic else 0),3 if cubic else 2,primes)
extra=[
(9635978,(-113032,6442824),(15010514020200947271670750173177272,1846829379087551471611538976357348438693293977287912,163783403470387),{2:[5,17],3:[5,7,23],5:[29,59],7:[41,83]}),
(3849042,(-61832,803816),(95971606844244251996957950700908297,29775963554893708967276646611503755564771397057221733,473066201872138),{2:[5,17],3:[5,11,19],5:[29,89],7:[31,41]}),
(70132,(-1068,-3382),(-44672399853903754586572718753436,-98207412860562957768500277397731073421331010238,207727025760725),{2:[17,29],3:[11,13,19],5:[29,179],7:[31,41],11:[131,593]})]
for D,P,(x,y,z),primes in extra:
    mult=1 if D==70132 else 2
    P=(F(P[0],mult**2),F(P[1],mult**3))
    Q=(F(x,(z*mult)**2),F(y,(z*mult)**3))
    cases[D]=check(D,0,D**2//4,P,Q,(0,D//2),3,primes)
assert len(cases)==16
print(json.dumps(cases,indent=2))
