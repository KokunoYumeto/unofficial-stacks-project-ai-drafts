"""Usage: python census_replay.py /path/to/workbench/research/ogg.
Recompute the complete Q_v solubility classification from the 10 equations;
recount the archived point/rank records and check explicit divisors and points.
"""
from pathlib import Path
import sys, json, math, csv, itertools
from functools import lru_cache
from collections import Counter
from fractions import Fraction
import sympy as sp
root=Path(sys.argv[1]); read=lambda n: json.loads((root/n).read_text()); models={i['p']:tuple(map(int,i['F_coefficients'])) for i in read('cover_equations.json') if i['genus']>0}
levels=sorted(models); primes=[p for p in range(2,502) if all(p%j for j in range(2,math.isqrt(p)+1))]
def squarefree(n):return all(n%(p*p) for p in primes if p*p<=abs(n))
ds=[d for d in range(-500,501) if d and (d%4==1 and squarefree(d) or d%4==0 and (d//4)%4 in (2,3) and squarefree(d//4))];assert len(ds)==307
def ev(a,t):
 f=0
 for b in reversed(a): f=f*t+b
 return f
def vu(n,p):
 if not n: return 10**6,0
 v=0
 while n%p==0:v+=1;n//=p
 return v,n
def same(u,p):return u%8==1 if p==2 else pow(u%p,(p-1)//2,p)==1
@lru_cache(None)
def bad(poly,p,parity,unit):
 def chart(a,t,k):
  m=p**k;v,u=vu(ev(a,t),p);dv,_=vu(ev(tuple(j*c for j,c in enumerate(a) if j),t),p)
  if u==0 or v>2*dv or v%2==parity and same(u*unit,p):return True
  # The coefficient of h^j in f(t+p^k h) is p^(jk) f^(j)(t)/j!.
  sep=min(j*k+vu(sum(c*math.comb(i,j)*t**(i-j) for i,c in enumerate(a) if i>=j),p)[0] for j in range(1,len(a)))
  if sep>v+(2 if p==2 else 0):return False
  assert k<30,(a,p,parity,unit,t,k)
  return any(chart(a,t+s*m,k+1) for s in range(p))
 return any(chart(poly,t,1) for t in range(p)) or chart(poly[::-1],0,1)
@lru_cache(None)
def good(poly,p,parity,unit):
 # Smooth good reduction; a ramified quadratic twist needs a simple root.
 if parity:return any(ev(poly,t)%p==0 for t in range(p))
 return same(unit*poly[-1],p) or any((z:=unit*ev(poly,t))%p==0 or same(z,p) for t in range(p))
def cls(d,p):
 v,u=vu(d,p);return v%2,u%8 if p==2 else (1 if same(u,p) else next(x for x in range(2,p) if not same(x,p)))
obs={};details=Counter()
for l,pol in models.items():
 g=(len(pol)-3)//2
 for d in ds:
  assert d>0 or pol[0]<0
  failures=[]
  for p in sorted({2,l,*[p for p in primes if p<=4*g*g or d%p==0]}):
   v,u=cls(d,p)
   if not (bad(pol,p,v,u) if p in (2,l) else good(pol,p,v,u)):failures.append(p)
  if failures:obs[l,d]=failures;details[l]+=1
assert [details[l] for l in levels]==[0,254,0,211,260,207,261,225,192,229]
old=list(csv.DictReader((root/'fricke_classification_500.tsv').open(),delimiter='\t'));assert all(((int(x['level']),int(x['fundamental_discriminant'])) not in obs)==(x['everywhere_locally_soluble']=='True') for x in old if int(x['genus'])>0)
E=read('rank_zero_fricke_points_500.json'); H=read('higher_genus_rank_zero_points.json');key=lambda r:(r['level'],r['fundamental_discriminant']); ez=set(map(key,E));hz=set(map(key,H));assert len(ez|hz)==1374 and len(ez&hz)==0
for r in E:
 p,d=key(r); assert all(Fraction(d)*Fraction(z['y'])**2==ev(models[p],Fraction(z['t'])) for z in r['affine_points'])
 assert r['rational_point_count']==len(r['affine_points'])+len(r['points_at_infinity'])
for r in H:
 p,d=key(r)
 if d==1:continue
 h=0
 for s in r['reduction_certificates']:
  assert s['prime']>2 and d*p%s['prime']!=0;h=math.gcd(h,s['order']);assert h==s['gcd']
 assert 0<h<=r['genus']; assert not r['rational_branch_points']
for r in read('level17_fricke_solubility.json'):
 p,d=key(r);z=r['rational_basepoint'];assert d*Fraction(z['y'])**2==ev(models[p],Fraction(z['t']))
# The example in the printed text is the 3-twist, an obstruction mod 3.
assert all(ev(models[17],t)%3 for t in range(3)) and models[17][-1]%3
# Quartic covariant identity in the five generic coefficients without specializing.
t=sp.Symbol('t');a,b,c,e,f=sp.symbols('a b c e f');F=a*t**4+b*t**3+c*t*t+e*t+f;I=12*a*f-3*b*e+c*c;J=72*a*c*f+9*b*c*e-27*a*e*e-27*b*b*f-2*c**3;V=3*sp.diff(F,t)**2-4*F*sp.diff(F,t,2);V1=sp.diff(V,t)*F-V*sp.diff(F,t);assert sp.expand(3*V1**2 - V**3 + 48*I*V*F**2 + 64*J*F**3)==0
# The preceding coefficients follow from U=V/(48F).
q=read('exceptional_genus2_certified.json');x=sp.symbols('x');basis=[];cert_count=0;divisor_count=0
for rec in q:
 p,d=key(rec);fac=d;raw=rec.get('model_y_squared',sum(fac*c*x**i for i,c in enumerate(models[p])));pol=sp.Poly(raw,x,domain=sp.QQ);us=[];divisor_count+=len(rec['mumford_classes'])
 for z in rec['mumford_classes']:
  u=sp.Poly(z['u'],x,domain=sp.QQ);v=sp.Poly(z['v'],x,domain=sp.QQ);assert (v*v-pol).rem(u).is_zero;us.append(u)
 rows=[]
 for z in rec['finite_field_certificates']:
  p=z['prime']; vs=[[int(u.eval(t).p)*pow(int(u.eval(t).q),-1,p)%p for t in z['roots']] for u in us]
  assert vs==z['values'];assert all(pol.eval(t)%p==0 for t in z['roots']);mats=[[int(not same(v[j]*v[-1],p)) for v in vs] for j in range(len(z['roots'])-1)];assert mats==z['binary_rows'];rows+=mats;cert_count+=1
 masks=[sum(a<<j for j,a in enumerate(r)) for r in rows];pivots={}
 for m in masks:
  while m and m.bit_length() in pivots:m^=pivots[m.bit_length()]
  if m:pivots[m.bit_length()]=m
 assert len(pivots)==4;assert rec.get('exact_two_selmer_order',16)==16 and rec['rank_upper_proved']==4;basis.append(rec['full_saturation_proved'])
assert sum(basis)==17
snap=read('etale_sunit_accepted_snapshot.json');ee={tuple(v) for v in snap['new_empty_curve_pairs']};ss={tuple(v) for v in snap['new_sunit_empty_pairs']};assert (len(ee),len(ss))==(81,166) and not ee&ss and not (ee|ss)&(hz|ez|set(obs));assert len(set(obs)-(ez|hz))==945
summ=dict(models=levels,local_obstructions_by_level={str(l):details[l] for l in levels},total_obstructed=len(obs),total_locally_soluble=3070-len(obs),rank_zero_genus_one=len(ez),rank_zero_higher=len(hz),rank_zero_positive_genus=len(ez|hz),genus_two_Mumford_classes=divisor_count,split_prime_character_matrices=cert_count,full_saturation_flags=sum(basis),additional_cover_exclusions=len(ee),additional_product_field_exclusions=len(ss),added_local_obstructions=945,distinct_new_cover_exclusions_by_level=dict(Counter(l for l,d in ee)),distinct_new_product_field_exclusions_by_level=dict(Counter(l for l,d in ss)))
if len(sys.argv)>2:
 with Path(sys.argv[2]).open('w') as out:
  out.write('level\tfundamental_discriminant\tlocal_obstructions\n')
  for l in levels:
   for d in ds:out.write(f'{l}\t{d}\t'+','.join(map(str,obs.get((l,d),())))+'\n')
print(json.dumps(summ,indent=2))
