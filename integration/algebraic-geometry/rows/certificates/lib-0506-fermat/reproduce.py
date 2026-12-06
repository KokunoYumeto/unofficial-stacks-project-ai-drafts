"""One-command reproduction: python reproduce.py /path/to/empty-or-existing-output."""
from pathlib import Path
from subprocess import run
from sys import argv,executable
from mpmath import iv

base=Path(__file__).resolve().parent
out=Path(argv[1]).resolve()
out.mkdir(parents=True,exist_ok=True)
if '--reuse-inputs' not in argv:
    run([executable,base/'theta_inputs.py',out],check=True)
run(['c++','-O3','-std=c++17',base/'theta_contract.cpp','-o',out/'contract'],check=True)
iv.prec=192
N=16**6
log2=iv.log(2)
import json
log_T=iv.make_mpf(tuple(tuple(q) for q in json.loads((out/'log_T.json').read_text())))
print('calculated product of 36 even thetanulls, log absolute value',str(log_T))
h_E=-2*iv.log(iv.gamma(iv.mpf(1)/4))+log2+iv.log(iv.pi)/2
c_infty=37*log2/18-3*iv.log(2*iv.pi)-log_T/18
B=(3*h_E+log2/4-c_infty)/7
for precision in [12,17]:
    bounds={}
    for mode in ['grid','boxes']:
        fn=out/f'{mode}-bins-{precision}.txt'
        with fn.open('w') as dst:
            run([out/'contract',mode,out/(mode+'.txt'),str(precision)],check=True,stdout=dst)
        total=iv.mpf(0)
        count=0
        stats=[]
        for s in fn.read_text().splitlines():
            a,b=s.split()
            if a=='A':
                total+=int(b)*log2
                stats.append(int(b))
            elif a.isalpha():
                stats.append(int(b))
            else:
                total+=int(b)*iv.log(int(a))
                count+=int(b)
        assert count==N
        print(mode,precision,count,stats)
        bounds[mode]=total/N
    K=bounds['grid']-4*log2-6*log2/16**2
    H=bounds['boxes']/2
    I=K-2*H+7*log2/2
    A=I/7-log_T/18-10*log2/63
    h=7*(B+A)/2
    for k,v in [('translated log sample mean lower',bounds['grid']),('squared-norm box log sample mean upper',bounds['boxes']),('K lower',K),('H upper',H),('I lower',I),('A-infinity lower',A),('B-finite lower',B),('height lower',h)]:
        print(k,str(v))
    if precision==12:
        assert K>iv.mpf('-4.4782853820') and H<iv.mpf('-0.6702632303')
        assert B>iv.mpf('0.01925408834') and A>iv.mpf('-0.01596298581') and h>iv.mpf('0.01151885')
    else:
        assert h>iv.mpf('0.01159246')

# The Fourier-Hermite argument is independent of the marking, and applies
# to the preceding degree-two pullback on the same square elliptic cover.
# A bin approximates the raw squared modulus; include fixed-point error,
# the bin width and the determinant factor 1/sqrt(2).
from fractions import Fraction
from math import comb
fn=out/'moments-bins.txt'
bits=17
with fn.open('w') as dst:
    run([out/'contract','moments',out/'moments.txt',str(bits)],stdout=dst,check=True)
mom=[0]*10
bmax=0
for line in fn.read_text().splitlines():
    a,b=line.split()
    if a=='error':
        e=int(b)
    elif a.isdecimal():
        a,b=int(a),int(b)
        bmax=max(bmax,a)
        for j in range(10):
            mom[j]+=a**j*b
assert mom[0]==N
scale=2**bits
rad=iv.mpf(e)/2**46
ev=(2*iv.sqrt(iv.mpf(bmax+1)/scale)*rad+rad**2+iv.mpf(1)/scale)/iv.sqrt(2)
M=iv.mpf('1.01')
assert iv.mpf(bmax)/(scale*iv.sqrt(2))+ev < M
nodes=[Fraction(a,100) for a in (4,20,43,67,87)]
A=[]
y=[]
def interval(x):
    return iv.mpf(x.numerator)/x.denominator
for t in nodes:
    A.extend([[t**j for j in range(10)],[0]+[j*t**(j-1) for j in range(1,10)]])
    y.extend([iv.log(interval(t))/2,1/(2*interval(t))])
mat=[r+[Fraction(i==j) for j in range(10)] for i,r in enumerate(A)]
for j in range(10):
    p=next(i for i in range(j,10) if mat[i][j])
    mat[j],mat[p]=mat[p],mat[j]
    pivot=mat[j][j]
    mat[j]=[v/pivot for v in mat[j]]
    for i in range(10):
        if i!=j:
            coeff=mat[i][j]
            mat[i]=[v-coeff*w for v,w in zip(mat[i],mat[j])]
P=[iv.fsum(interval(c)*v for c,v in zip(row[10:],y)) for row in mat]
for k in range(9):
    bern=iv.fsum((j+1)*P[j+1]*comb(k,j)*M**j/comb(8,j) for j in range(k+1))
    assert abs(bern)<110
sample=iv.fsum(P[j]*mom[j]/N/(scale*iv.sqrt(2))**j for j in range(10))
alias=iv.mpf(0)
for j in range(1,10):
    rr=iv.exp(-iv.pi*16**2/(4*j))
    ep=(1+2*rr/(1-rr))**6-1
    assert ep<1
    alias+=abs(P[j])*ep*M**j/(1-ep)
HU=sample+110*ev+alias
hU=7*(B+(K-2*HU+7*log2/2)/7-log_T/18-10*log2/63)/2
print('Hermite same grid',N,'largest bin',bmax,'fixed-point error',e,'bins',scale)
for k,v in [('bin polynomial mean',sample),('bin correction upper',110*ev),('alias correction upper',alias),('H Hermite upper',HU),('height Hermite lower',hU)]:
    print(k,str(v))
assert hU>iv.mpf('0.01629')
