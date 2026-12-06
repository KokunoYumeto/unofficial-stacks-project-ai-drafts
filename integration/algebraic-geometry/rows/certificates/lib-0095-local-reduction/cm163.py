"""Exact finite-field, tensor, residue-character and interval checks at discriminant -163."""
from cypari import pari
from pathlib import Path
import re,json
import numpy as np
import sympy as sp
from mpmath import iv

tex=(Path(__file__).resolve().parents[3]/'units/sources/lib-0095/SER_SELMER_OGG_selmer.tex').read_text()
x,y,z=sp.symbols('x y z')
variables=(x,y,z)
def hessian(f):return sp.expand(-sp.hessian(f,variables).det()/2)
def emit(*a): print(json.dumps(a,separators=(',',':')))
A=-75065352465446420;B=7916029533155605844266842
coeff=[0,0,1,A,B];mark=[0,-2813543945482];E=pari.ellinit(coeff)
c4=-48*A;c6=-216*(4*B+1);c=-67525054691556
forms = [[141,-4091,1075,570,-20602,-1325,181,11120,91079,-8520],[5066,10939,15283,-7672,1702,-1433,-9110,3483,11639,-6643],[-166,-3123,18441,-1587,11100,-601,3871,-23045,-3357,-96],[126,-1902,1385,-3917,-32790,-13242,-1545,-14193,82565,21566]]
mon=[x**3,x*x*y,x*x*z,x*y*y,x*y*z,x*z*z,y**3,y*y*z,y*z*z,z**3]
for i,f in enumerate([sum(a*m for a,m in zip(row,mon)) for row in forms]+[y*y*z+y*z*z-x**3-A*x*z*z-B*z**3],1):
    h=hessian(f)
    assert sp.expand(hessian(h)-3*c4**2*f+2*c6*h)==0
    skew=sp.Matrix([[0,z,-y],[-z,0,x],[y,-x,0]])
    for sign in [-1,1]:
        assert sp.expand((sp.hessian(h,variables)+sign*c*skew).det()+6*c4**2*f)==0
    emit('tensor',i,c4,c6,(c4**3-c6**2)//1728)
section=tex.split('The following table gives, for each such prime')[1].split('\\bottomrule')[0]
rows=re.findall(r'^(\d+)&(\d+)&(\d+)&\((\d+),(\d+)\)',section,re.M)
assert [int(row[0]) for row in rows]==list(map(int,pari.primes([2,169])))
for l,p,n,X,Y in rows:
    l,p,n,X,Y=map(int,[l,p,n,X,Y]);local=pari.ellinit(coeff,p)
    assert int(pari.ellcard(local))==n
    assert all(v==w for v,w in zip(pari.ellmul(local,mark,n//l),(X,Y),strict=True))
emit('all_saturation_primes',len(rows),rows[-1])
for p in [3,47,199,211,227,821,877]:
    inv=list(map(int,pari.ellgroup(pari.ellinit(coeff,p))))
    assert 212%inv[0]==0
    emit('annihilator',p,inv)
for t in (185801,-3*185801):
    ec=pari.ellinit([0,0,1,-2174420*t*t,(4936546769*t**3-1)//4])
    red=pari.ellglobalred(ec)
    emit('global',t,int(red[0]),int(red[2]),int(pari.ellrootno(ec)))
# Sturm root exclusion and rigorous finite local-height sum, using interval arithmetic throughout.
b2,b4,b6,b8=(-12000000000,5849869295069107160,-3668074472005591896622932631,2448980723668692506943277843109183600)
R=10**9
X=sp.symbols('X')
Z=1-sp.Rational(b4,R**2)*X**2-sp.Rational(2*b6,R**3)*X**3-sp.Rational(b8,R**4)*X**4
assert sp.Poly(Z-sp.Rational(1,10**20),X).count_roots(0,sp.Rational(3,2))==0
assert sum(abs(z)*sp.Rational(3,2)**i for i,z in enumerate(reversed(sp.Poly(Z,X).all_coeffs())))<100
assert [int(v) for v in pari.ellmul(E,mark,2)]==[177955600,439616241481]
from math import gcd
assert gcd(2*439616241481+1,163*185801)==1
iv.dps=2500
XX=iv.mpf(R+177955600);height=iv.log(XX)
for i in range(56):
    gg=XX**4-b4*XX**2-2*b6*XX-b8;ff=4*XX**3+b2*XX**2+2*b4*XX+b6
    height+=iv.log(gg/XX**4)/4**(i+1)
    XX=gg/ff
height=height/4 + iv.mpf([-47,47])/(12*4**56)
lo='4.330978493592122154211940488984003';hi='4.330978493592122154211940488984005'
assert iv.mpf(lo)<height and height<iv.mpf(hi)
emit('canonical_height_enclosure_H',lo,hi,56)
# Precompute the periodic residue symbol; work in disjoint bounded-memory blocks.
f=185801;M=163*f
signs=np.ones(f,dtype='int64');r=np.arange(f)
for p in (7,11,19,127):
    square={x*x%p for x in range(1,p)}
    chi=np.array([0]+[1 if n in square else -1 for n in range(1,p)],dtype='int64')
    signs*=chi[r%p]
powers=np.array([pow(n,121,163) for n in range(163)],dtype='int64')
total=count=0
for start in range(M//2+1,M,200000):
    a=np.arange(start,min(M,start+200000))
    products=signs[a%f]*powers[a%163]
    total+=int(sum(products));count+=int(np.count_nonzero(products))
assert (total,count,total%163)==(110786,11022480,109)
emit('stickelberger',total,count,total%163)
