"""Recompute rational torsion in the height-100 varying-invariant family; compare the three rank-three selections."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import gcd
import json,re,sys
from sympy import primerange
from cypari import pari
src=Path(sys.argv[1])
groups={}
for name,n in [('s6_rank_three_full_bases479',479),('s6_rank_three_factor2_150',150),('s6_rank_three_nonsingular51',51)]:
    chunk=(src/(name+'.tex')).read_text().split(r'\endhead',1)[1].split(r'\bottomrule',1)[0]
    if n==51:values=re.findall(r'\$(-?\d+(?:/\d+)?)\$',chunk)
    else:values=re.findall(r'-?\d+(?:/\d+)?',chunk)
    g=set(map(F,values));assert len(g)==len(values)==n;groups[name]=g
assert len(set.union(*groups.values()))==680
@lru_cache(None)
def order(q,k):
    return q+1+sum(0 if (t:=(x**3+k**3*x+k**4)%q)==0 else 1 if pow(t,(q-1)//2,q)==1 else -1 for x in range(q))
nontrivial={};checked=0;pari_checks=0
qs=list(primerange(5,75))
for b in range(1,101):
  for a in range(-100,101):
    if not a or gcd(a,b)!=1:continue
    j=F(a,b);k=27*j/(4*(1728-j));g=0;checked+=1
    for q in qs:
        if k.denominator%q==0:continue
        t=k.numerator*pow(k.denominator,-1,q)%q
        if (t*(4*t+27))%q==0:continue
        g=gcd(g,order(q,t))
        if g==1:break
    if g!=1:
        E=pari.ellinit([0,0,0,pari(str(k**3)),pari(str(k**4))]);t=int(pari.elltors(E)[0]);pari_checks+=1
        assert g%t==0
        if t>1:nontrivial[str(j)]=t
for name,params in groups.items():
    assert {str(j) for j in params if str(j) in nontrivial}==({'-16/99','-27/13'} if len(params)==479 else set())
specials='-64 -64/25 -64/45 64/9 -32/81 -16/3 27/19 32/49 64/3 64/63 1/17 16/5 -4/7 4/9 -1/15'.split()
roots='3/4 3/13 3/16 -3/11 3/25 3/10 -1/6 -3/23 -3/8 -3/20 -3/50 -3/14 3/22 -3/26 3/46'.split()
for j,s in zip(specials,roots):
    k=27*F(j)/(4*(1728-F(j)));s=F(s);assert s**3+k*s+k==0 and nontrivial[j]==2
assert checked==12174
print(json.dumps({'all_parameters':checked,'direct_torsion_after_remaining_gcd':pari_checks,'nontrivial':nontrivial,'known_rank_one_two_torsion_coordinates_checked':len(specials),'disjoint_historical_rank3_subsets':{k:len(v) for k,v in groups.items()},'rank_three_torsion_exceptions':['-16/99','-27/13']},indent=2))
