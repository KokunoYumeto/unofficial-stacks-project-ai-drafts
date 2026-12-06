"""Rebuild the five Hurwitz branch certificates.

Requires Python with NumPy and SymPy, C++17, GMP, MPFR and MPFI.
Floating-point Newton iterations only propose centres, which the interval
verifier checks independently. All Rouché tests use 100-bit MPFI intervals.
"""
import argparse
import math
import pathlib
import subprocess
import tempfile
from fractions import Fraction
import numpy as np
from sympy import bernoulli

START = ["14.134725141735", "21.022039638772", "25.010857580146",
         "30.424876125860", "32.935061587739"]
END = [("1.407788040653", "23.327987754559"), ("0.410921753828","31.715410442191"),
       ("1.367688181122","38.419105560643"), ("0.594418197071","42.399454183542"),
       ("0.245270111140","48.772923691752")]

def proposals(a, guess, coeff):
    lns=np.log(np.arange(41, dtype=float)+a)
    for _ in range(8):
        powers=np.exp(-guess*lns)
        inv=1/(guess-1)
        v=(40+a)*inv+0.5
        d=-(40+a)*inv**2
        u,du=1+0j,0j
        for j in range(1,17):
            du=du*(guess+j-1)+u
            u*=guess+j-1
            if j%2:
                alpha=coeff[(j+1)//2-1]*(40+a)**(-j)
                v+=alpha*u
                d+=alpha*du
        f=sum(powers[:-1])+powers[-1]*v
        df=-sum(lns[:-1]*powers[:-1])+powers[-1]*(d-lns[-1]*v)
        delta=f/df
        guess-=delta
        if abs(delta)<1e-13:
            break
    return guess

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--intervals",type=int,default=1024)
    parser.add_argument("--work",type=pathlib.Path)
    args=parser.parse_args()
    n=args.intervals
    if n<2 or n>65536 or n&(n-1):
        raise ValueError("use a power of two from 2 to 65536")
    tmp=tempfile.TemporaryDirectory()
    work=args.work or pathlib.Path(tmp.name)
    work.mkdir(exist_ok=True,parents=True)
    coeff=[Fraction(bernoulli(2*i))/math.factorial(2*i) for i in range(1,17)]
    (work/'bernoulli.txt').write_text(''.join(f'{v.numerator}/{v.denominator}\n' for v in coeff))
    c=list(map(float,coeff))
    with (work/'centres.txt').open('w') as f:
        for k,ht in enumerate(START):
            old=complex(0.5,float(ht))
            for i in range(n):
                mid=proposals(1+(i+0.5)/n,old,c)
                end=proposals(1+(i+1)/n,mid,c)
                r=1.5*max(abs(mid-old),abs(mid-end))+1e-7
                target=('0.5',ht) if i==0 else END[k] if i==n-1 else ('0','0')
                print(k,i,n,old.real,old.imag,mid.real,mid.imag,end.real,end.imag,r,
                      *(str(Fraction(s)) for s in target),file=f)
                old=end
    exe=work/'verify'
    cpp=pathlib.Path(__file__).with_name('hurwitz_verify.cpp')
    subprocess.run(['g++','-std=c++17','-O2',str(cpp),'-Wl,-l:libmpfi.so.0',
                    '-Wl,-l:libmpfr.so.6','-lgmp','-o',str(exe)],check=True)
    subprocess.run([str(exe),str(work/'bernoulli.txt'),str(work/'centres.txt')],check=True)
if __name__=='__main__':
    main()
