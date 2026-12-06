"""Recount elementary finite assertions for the November Selmer chapter."""
import argparse,csv,json,math
from fractions import Fraction
from collections import Counter
from pathlib import Path
from sympy import factorint
from hashlib import sha256
from cypari import pari
p=argparse.ArgumentParser();p.add_argument('rank_one_csv',type=Path);args=p.parse_args()
rr=list(csv.DictReader(args.rank_one_csv.open()));hdr=list(rr[0]);print(hdr,flush=True)
q=[(int(o[hdr[4]]),int(o[hdr[5]])) for o in rr]
r1a=Counter(i for i,j in q);r1c=Counter(j for i,j in q)
orbit=set()
for a,b in [(-125,3),(-27,5),(-128,7),(-125,64)]:
 x=Fraction(a,b);orbit.update([x,1-x,1/x,1/(1-x),x/(x-1),(x-1)/x])
assert len(orbit)==24
exceptions={Fraction(int(o[hdr[0]]),int(o[hdr[1]])) for o in rr if int(o[hdr[4]])==2}
assert exceptions==orbit
assert r1a=={1:15558,2:24} and r1c=={1:15498,2:18,3:60,6:6}
quartic=[]
for n in range(2,2001):
 if n%4 in (2,3):
  fs=factorint(n*(n-1))
  if max(fs.values())<4 and sum(1 for p,e in fs.items() if p%4==3 and e==2)%2==1:quartic.append(n)
assert len(quartic)==192 and set([387,495,586,738,775,1306,1602,1639,1954]).issubset(quartic)
pari.allocatemem(256000000,1000000000,silent=True);pari.set_real_precision_bits(640)
pari('eq=[0,0,1,-75065352465446420,7916029533155605844266842]; E=ellinit(eq); P=[0,-2813543945482]')
assert int(pari('ellisoncurve(E,P)'))==1
assert str(pari('ellmul(E,P,2)'))=='[177955600, 439616241481]'
assert int(pari('polisirreducible(elldivpol(E,2))'))==1
pari('ini=ellrankinit(E)')
cl=int(pari('ini[3][1].no')); cert=int(pari('bnfcertify(ini[3][1])'))
er=str(pari('ellrank(ini,0,[P])'))
assert cl==1 and cert==1 and er.startswith('[1, 1, 0,')
result=dict(csv_sha256=sha256(args.rank_one_csv.read_bytes()).hexdigest(),rank_one_parameters=len(rr),indices_A=dict(r1a),indices_C=dict(r1c),distinct_cubic_models=len(set(o[hdr[3]] for o in rr)),index_two_orbits=sorted(str(x) for x in orbit),quartic_selected=quartic,CM163_two_descent=dict(two_division_irreducible=True,class_number=cl,bnfcertify=cert,ellrank=er))
print(json.dumps(result,indent=2))
