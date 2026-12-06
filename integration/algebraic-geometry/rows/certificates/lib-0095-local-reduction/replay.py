"""Recheck 0095.22/.23 and parse the two wild tables of 0095.25 from their TeX.

Requires cypari. The output records exact Kodaira codes, conductor exponents,
component counts and the minimal discriminant valuation for the Mordell rows.
"""
from cypari import pari
from pathlib import Path
import json,re

p=Path(__file__).resolve().parents[3]/'units/sources/lib-0095/SER_SELMER_OGG_selmer.tex'
if not p.is_file():p=Path(__file__).resolve().parents[2]/'units/sources/lib-0095/SER_SELMER_OGG_selmer.tex'
source=p.read_text()

def invariants(a,b,p):
 E=pari.ellinit([0,0,0,a,b]);red=pari.elllocalred(E,p);delta=-16*(4*a**3+27*b*b)
 return [int(red[0]),int(red[1]),int(red[3]),int(pari.valuation(delta,p)-12*pari.valuation(red[2][0],p))]

for p,units,name in [(2,[1,3,5,7],'two'),(3,[1,2,4,5,7,8],'three')]:
 stop=source.index(r'\label{tab-selmer-mordell-local-'+name+'}');start=source.rindex(r'\midrule',0,stop);table=source[start:stop]
 symbols={'I_0':1,'II':2,'III':3,'IV':4,'I_0^{*}':-1,'II^{*}':-2,'III^{*}':-3,'IV^{*}':-4}
 for e in range(6):
  line=next(r for r in table.splitlines() if r.startswith(str(e)+' &'))
  a=re.findall(r'\$\((\d+),\\mathrm\{(.*?)\},(\d+),(\d+)\)\$',line);assert len(a)==len(units),(e,a)
  for u,(f,k,c,v) in zip(units,a):
   x=invariants(0,p**e*u,p);assert x==[int(f),symbols[k],int(c),int(v)],(e,u,x,k)
   print(json.dumps(["Mordell",p,e,u,*x]))
for p in [2,3]:
 for e in range(3):
  for b in range(3 if p==3 else 1):
   d=p**e*(2**b);z=[invariants(0,k*d*d,p)[:3] for k in (16,-432)]
   if p==2:expected=[[[0,1,1],[0,1,1]],[[2,4,3],[2,4,1]],[[2,-4,3],[2,-4,1]]][e]
   elif e==0: expected=[[[3,2,1],[3,-4,3]],[[2,3,2],[2,-3,2]],[[3,2,1],[3,-4,1]]][b]
   elif e==1:expected=[[5,4,3],[5,-2,1]]
   else:expected=[[5,-4,3],[5,2,1]]
   assert z==expected,(p,e,b,z,expected);print(json.dumps(['cubic pair',p,e,b,*z]))
for e in range(4):
 for u in range(1,16,2):
  z=invariants(-2**e*u,0,2)[:3]
  if e==0:a=[5,3,2] if u%4==1 else [6,2,1]
  elif e==1:a=[8,3,2]
  elif e==3:a=[8,-3,2]
  else:a=[6,-6,4 if u in (1,9) else 2] if u%4==1 else [5,-7,4 if u in (3,15) else 2]
  assert a==z,(e,u,a,z);print(json.dumps(['quartic',2,e,u,*z]))
