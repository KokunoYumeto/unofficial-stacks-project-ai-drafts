"""All exact modular-symbol central tests and monotone Mellin enclosures for order two."""
from pathlib import Path
import json, math
from fractions import Fraction as Q
import numpy as np
try:from cypari import pari as g
except ImportError:
 from cypari2 import Pari
 g=Pari()
out=Path(__file__).resolve().parent
cases=[(11,-47,[0,-1,1,-22826,2411880],[63,1104],[3,5]),(17,-39,[1,-1,1,-1046,825166],[-68,794],[5,7,11]),(19,-23,[0,1,1,-4937,140415],[15,264],[3,7])]
res={}
def reverse(a):return np.cumsum(a[::-1],dtype=np.float64)[::-1]
for p,dt,E,P,tests in cases:
 g(f'E=ellinit({E});P={P};B=ellminimalmodel(elltwist(E,{dt}));M=msinit({p},2,-1);L=mslattice(M,mscuspidal(M));v=L[,1]')
 assert int(g('ellglobalred(B)[1]'))==p and int(g('ellisoncurve(E,P)'))==1
 points=[int(g(f'ellcard(E,{q})')) for q in tests];four=str(g('ellmul(E,P,4)[1]'));assert (math.gcd(*points)==1 or Q(four).denominator>1)
 res[p]={'counterexample':{'class_number':int(g.qfbclassno(dt)),'good_reduction_orders':points,'four_times_x':four},'rows':{}}
 vals=list(map(int,g('ellan(B,30000)')));z=0
 for d in range(-2000,-2):
  if int(g.isfundamental(d))!=1 or int(g.kronecker(d,p))!=-1:continue
  a=abs(d)
  g(f'd={d};w=sum(a=1,-d,kronecker(d,a)*mseval(M,v,[a/(-d),oo]))')
  w=str(g('w'));r={'central_symbol':w};res[p]['rows'][d]=r
  if Q(w):continue
  z+=1;c=2*math.pi/(a*math.sqrt(p));N=math.ceil(20/c);J=32;K=N*J
  # Integer-indexed grid. Round each exponential on the conservative input scale.
  bits=np.arange(1,K+1,dtype=np.float64);arg=bits*(c/J)
  ep=np.exp(-arg);lo=np.maximum(0,ep-5e-14);hi=ep+5e-14
  # E1 and K2 use strictly decreasing integrands in the variable u, so the two
  # one-sided rectangle rules give rigorous brackets. Both tails use the
  # explicit exponentially decaying bound at K.
  def half(low,high,last):
   vl=reverse(low/bits);vu=reverse(high/bits)
   return np.maximum(0,vl-low/bits-2e-9), vu+last+2e-9
  L,U=half(lo,hi,hi[-1]/(c*N-1e-10))
  KL,KU=half(L,U,hi[-1]/(c*N-1e-10)**2)
  ns=np.arange(1,N+1);wt=(KL[J-1::J]+KU[J-1::J])/2;we=(KU[J-1::J]-KL[J-1::J])/2
  ch=np.array(list(map(int,g(f'vector({N},n,kronecker(d,n))'))))
  aco=2*np.array(vals[:N])*ch/ns
  mid=float(aco@wt);rad=float(np.abs(aco)@we)+4*hi[-1]/((c*N-1e-10)**2*(1-math.exp(-c)-1e-13))+1e-7
  assert mid-rad>0,(p,d,mid,rad)
  r['second_leading_enclosure']=[mid-rad,mid+rad]
 print(p,len(res[p]['rows']),z,flush=True)
assert sum(len(x['rows']) for x in res.values())==852 and sum('second_leading_enclosure' in t for x in res.values() for t in x['rows'].values())==122
(out/'inert_elliptic.json').write_text(json.dumps(res,indent=1)+'\n')
