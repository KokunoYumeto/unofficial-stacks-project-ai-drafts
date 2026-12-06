"""Recheck Run A's explicit rational point pairs against the November theorem.
Needs cypari (PARI/GP), python-flint, sympy; pass quartic_rank2_inputs.tsv.
"""
import csv,itertools,json,sys
from functools import lru_cache
from pathlib import Path
from flint import arb,ctx
from sympy import factorint
from cypari import pari
ctx.prec=192
@lru_cache(None)
def powers(b):
    factors=factorint(abs(b));b=(-1 if b<0 else 1)
    for p,e in factors.items():b*=p**(e%4)
    return b
squares={i*i%2048 for i in range(2048)};fourth={pow(i,4,2048) for i in range(2048)}
def dim(b):
    b=powers(b);primes=list(factorint(abs(b)));allowed=[]
    for choices in itertools.product((0,1),repeat=len(primes)+1):
        a=(-1)**choices[0]
        for p,e in zip(primes,choices[1:]):a*=p**e
        c=b//a
        if max(a,c)<0:continue
        if not any((a+c*t)%2048 in squares or (c+a*t)%2048 in squares for t in fourth):continue
        good=True
        for p in primes:
            if p==2:continue
            u,v=a,c;alpha=beta=0
            while u%p==0:u//=p;alpha+=1
            while v%p==0:v//=p;beta+=1
            sq=lambda x: pow(x%p,(p-1)//2,p)==1
            if not alpha:ok=sq(u) or beta==2 and sq(v)
            elif beta!=1:ok=sq(v)
            else:ok=pow(-v*pow(u,-1,p)%p,(p-1)//__import__('math').gcd(4,p-1),p)==1
            if not ok:good=False;break
        if good:allowed.append(a)
    l=len(allowed);assert l and l&(l-1)==0
    return l.bit_length()-1
def height(E,P,C):
    x=pari.ellmul(E,P,16)[0];n=max(abs(int(x.numerator())),int(x.denominator()))
    return (arb(n).log()+arb(0,C))/256
def regulator(E,V,C):
    p,q=V;a=height(E,p,C);d=height(E,q,C)
    b=(height(E,pari.elladd(E,p,q),C)-a-d)/2
    return a*d-b*b
def check(r):
    D=int(r['D']);E=pari.ellinit([0,0,0,-D,0]);V=pari('[['+r['Px']+','+r['Py']+'],['+r['Qx']+','+r['Qy']+']]')
    assert all(pari.ellisoncurve(E,x) for x in V)
    l,h=dim(-D),dim(4*D);assert l+h==4
    L=arb(abs(D)).log()/8-arb(2).log()/4
    C=arb(abs(D)).log()/2+arb(2).log()*3/4+1/arb(abs(D)).sqrt()
    reg=regulator(E,V,C);assert reg>0
    bound=(4*reg/(3*L*L)).sqrt();B=int(float(bound))+2;assert arb(B)>bound
    W=pari.ellsaturation(E,V,B+1);wreg=regulator(E,W,C)
    assert wreg>0 and reg/wreg<4
    return dict(D=D,points=[[r['Px'],r['Py']],[r['Qx'],r['Qy']]],selmer_dimensions=[l,h],regulator=str(reg),index_bound=str(bound),saturation_prime_limit=B,full_lattice_regulator=str(wreg),index=1)
if __name__=='__main__':
    out=[check(r) for r in csv.DictReader(open(sys.argv[1]),delimiter='\t')]
    assert len(out)==len({r['D'] for r in out})==132
    print(json.dumps(out,indent=2))
