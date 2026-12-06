"""Reconcile November source keys with the complete December cubic / rank-one S6 certificates.
Rechecks the geometric group law, exact finite quotient arithmetic, and all class counts.
Original input archives are required as positional arguments and excluded from this evidence.
"""
import ast, collections, functools, gzip, hashlib, itertools, json, math, re, sys, zipfile
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
Z=zipfile.ZipFile(sys.argv[1]); P=zipfile.ZipFile(sys.argv[2]); dest=Path(__file__).parent
S='audits/selmer/SER_SELMER_OGG_'; M='audits/murmuration/SER_SELMER_OGG_'
members={}
def contents(z,n):
 b=z.read(n);members[n]=dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest());return b
def iterrows(pre,n):
 name=pre+n;f=P.open(name);f=gzip.GzipFile(fileobj=f) if name.endswith('.gz') else f
 yield from map(json.loads,f)
def get(pre,n):
 b=contents(P,pre+n);return json.loads(gzip.decompress(b) if n.endswith('.gz') else b)
def keyed(name):
 return {r['D']:r for r in iterrows(S,name)}
def pt(a):
 if isinstance(a,str):a=[x.strip() for x in a.strip('[]()').split(',')]
 return tuple(map(F,a)) if len(a)==2 else None
def plus(P,Q,A,p=0):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and ((y+v)%p==0 if p else y==-v):return None
 n,d=((3*x*x+A,2*y) if x==u else (v-y,u-x))
 m=n*pow(d%p,-1,p)%p if p else F(n,d)
 a=m*m-x-u;a=a%p if p else a;b=m*(x-a)-y;return (a,b%p if p else b)
def mul(k,P,A,p=0):
 if k<0:return mul(-k,(P[0],-P[1]) if P else None,A,p)
 Q=None
 while k:
  if k&1:Q=plus(P,Q,A,p)
  P=plus(P,P,A,p);k//=2
 return Q
def oncurve(P,A,B):
 return P is not None and P[1]**2==P[0]**3+A*P[0]+B
def fp(P,p):
 if P is None or P[0].denominator%p==0:return None
 return tuple(x.numerator*pow(x.denominator,-1,p)%p for x in P)
def pf(x):return all(x%v for v in range(2,math.isqrt(x)+1)) and x>=2
@lru_cache(4096)
def points(A,B,p):
 by_square=collections.defaultdict(list)
 for y in range(p):by_square[y*y%p].append(y)
 return [None]+[(x,y) for x in range(p) for y in by_square[(x**3+A*x+B)%p]]
def rankmod(a,p):
 piv={}
 for rr in a:
  row=[v%p for v in rr]
  for t in sorted(piv):
   c=row[t]
   if c:row=[(x-c*y)%p for x,y in zip(row,piv[t])]
  if any(row):
   t=next(i for i,x in enumerate(row) if x);fac=pow(row[t],-1,p);piv[t]=[x*fac%p for x in row]
 return len(piv)
def cubic():
 cls={r['D']:r for r in get(S,'census_classification_clean.json.gz')['rows']}
 miss={2088988,3611932,4227894,4851146,9065428,10299654,10425962,10438454,11541132}
 K=set(cls)-miss;assert len(K)==11529
 u=keyed('cubic_unpointed_rows.jsonl.gz');assert set(u)==set(cls)
 # Join sorted streams explicitly by D. Different computational tasks can have different row orders.
 data=keyed('height200_spaces.jsonl.gz');pts=keyed('height200_points_certificate.jsonl.gz');assert set(cls)==set(data)==set(pts)
 counted=collections.Counter();rows=0;vclass=0;orbits=0;left=collections.Counter();right=collections.Counter();pri=collections.Counter();nonzero=0
 compact=['D\trank\tphi_kernel_dimension\tpsi_kernel_dimension\tnonzero_oriented\tsign_orbits']
 for d,r in cls.items():
  t=data[d];v=pts[d];a=u[d];phi,psi=r['isogeny_Sha_kernel_dimensions'];assert a['Sha_C_psi_dimension']==psi
  for side,ambient in [('phi',len(t['character_conductors'])),('psi',len(t['primes']))]:
   B=t[side+'_basis'];A=t[side+'_matrix'];s=t['s_'+side]
   assert all(len(w)==ambient for w in B+A);assert all(sum(x*y for x,y in zip(v1,v2))%3==0 for v1 in A for v2 in B)
   assert rankmod(B,3)==len(B)==s==ambient-rankmod(A,3)
  for v1 in v['points']:assert oncurve(pt(v1),0,16*d*d);rows+=1
  # Enumerate the dual-isogeny quotient, certify representative classes independent modulo the rational image.
  A=v['rational_psi_image_basis'];B=v['psi_quotient_basis'];s=r['s_psi'];g=rankmod(A,3)
  assert g==r['rational_psi_dimension'] and len(B)==psi and rankmod(A+B,3)==s and g+psi==s
  assert all(len(w)==len(t['primes']) and all(sum(i*j for i,j in zip(w,row))%3==0 for row in t['psi_matrix']) for w in A+B)
  factors=[math.prod(q**e for q,e in zip(t['primes'],b)) for b in B]
  assert factors==v['psi_quotient_classes']
  reps=set(itertools.product(range(3),repeat=psi));zero=(0,)*psi;reps.remove(zero)
  signs={min(x,tuple((-y)%3 for y in x)) for x in reps}
  assert len(reps)==2*len(signs)==2*a['nonzero_unpointed_classes']
  if d in miss:assert r['rank']==2 and phi==psi==0;continue
  compact.append('\t'.join(map(str,[d,r['rank'],phi,psi,len(reps),len(signs)])))
  counted[r['rank']]+=1;vclass+=len(reps);orbits+=len(signs);nonzero+=bool(reps)
  left[phi]+=1;right[psi]+=1;pri[str((r['Sha_A_3primary_invariants'],r['Sha_C_3primary_invariants']))]+=1
 del data,pts,u
 assert counted=={0:1,1:3859,2:5460,3:1999,4:202,5:8}
 assert vclass==30684 and orbits==15342 and nonzero==3249 and left=={0:11457,1:46,2:26} and right=={0:8280,1:46,2:3134,4:69}
 basiskeys=set();bpoints=0
 for row in iterrows(S,'cubic_generators_certificate.jsonl.gz'):
  d=row['D'];assert cls[d]['rank']==1 and d in K and d not in basiskeys;basiskeys.add(d)
  for k,B in [('generator_A',16*d*d),('generator_C',-432*d*d)]:assert oncurve(pt(row[k]),0,B);bpoints+=1
  assert row['strict_index_bound']>=1 and row['rank']==1
 for row in iterrows(S,'cubic_higher_bases_certificate.jsonl.gz'):
  d=row['D'];rk=cls[d]['rank'];assert rk==row['rank'] and d not in basiskeys
  if d in miss:continue
  basiskeys.add(d)
  for k,B in [('full_basis_A',16*d*d),('full_basis_C',-432*d*d)]:
   assert len(row[k])==rk and all(oncurve(pt(w),0,B) for w in row[k]);bpoints+=rk
  assert F(row['height_minimum_exact'])>0 and F(row['index_square_upper_exact'])<row['strict_index_bound']**2
  assert row['full_regulator_A'][0]>0 and row['full_regulator_C'][0]>0
 assert basiskeys==K-{2}
 (dest/'cubic-cohort.tsv.gz').write_bytes(gzip.compress(('\n'.join(compact)+'\n').encode(),mtime=0))
 return dict(exact_models=len(K),rank_counts=counted,full_paired_nonzero_bases=len(basiskeys),exact_basis_point_substitutions=bpoints,point_certificate_substitutions=rows,phi_known=dict(left),phi_whole={**left,0:left[0]+len(miss)},psi_known=right,sha_primary_on_original_ranked_models=pri,unresolved_november_ids=sorted(miss),oriented_nonzero=vclass,underlying_curves=orbits,positive_kernel_models=nonzero)
def s6():
 def original_keys(n):
  return {str(F(int(a),int(b))) for a,b in re.findall(rb'j_(-?\d+)_(\d+)',contents(Z,n))}
 n=next(n for n in Z.namelist() if n.endswith('s6_noncm_exact_height_upper.txt'));first=original_keys(n);assert len(first)==4298
 more=set()
 for n in Z.namelist():
  if 's6_analytic_rank1/batch_' in n and n.endswith('exact_height_upper.txt'):more.update(x for x in original_keys(n) if max(abs(F(x).numerator),F(x).denominator)<=100)
 assert len(more)==29
 rn=next(n for n in Z.namelist() if n.endswith('s6_refinement_cp15_paused_summary.json'))
 latest=set(json.loads(contents(Z,rn))['new_analytic_rank_one_cases']);extra=latest-first-more;assert extra=={'29/55','39/11'}
 exact=first|more|extra
 v={r['j']:r for r in iterrows(M,'s6_basis_fresh_run/all_verified.jsonl.gz') if r['rank']==1}
 assert set(v)==exact and len(v)==4329
 compact=['j\tmarked_free_index\ttorsion_order\tstrict_bound\tprime_tests']
 idx=collections.Counter();tors=collections.Counter();pkts=0;tests=0;bad=[];tlist=[];seen=set()
 for r in iterrows(M,'s6_full_basis_frozen_inputs.jsonl.gz'):
  if r['rank']!=1:continue
  j=r['j'];seen.add(j);li=v[j]; A,B=r['model'][-2:];fr=F(j);kappa=27*fr/(4*(1728-fr));assert F(A**3,B**2)==kappa
  assert math.isqrt(B)**2==B and r['model'][:3]==[0,0,0] and li['model']==r['model']
  G=pt(r['free_basis'][0]);ts=[pt(x) for x in r['torsion_generators']];assert oncurve(G,A,B) and all(oncurve(x,A,B) for x in ts)
  assert plus(mul(r['signed_marked_multiple'],G,A),pt(r['marked_torsion_translate']),A)==(0,math.isqrt(B))
  assert li['marked']['index']==abs(r['signed_marked_multiple'])==r['marked_free_index'] and li['passed']
  assert F(li['determinant']['lower'])>0 and F(li['index_gap']['lower'])>0
  idx[r['marked_free_index']]+=1;tors[r['torsion_order']]+=1
  if r['marked_free_index']!=1:bad.append(j)
  if r['torsion_order']==2:assert len(ts)==1 and ts[0][1]==0;tlist.append(j)
  ds=0
  for q,N,g in li['torsion_reductions']:
   assert q>2 and pf(q) and (4*A**3+27*B**2)%q and N==len(points(A%q,B%q,q))
   ds=math.gcd(ds,N);assert ds==g
  assert ds==r['torsion_order'] or li['torsion_exclusions']
  K=r['strict_index_bound'];refs=r['finite_quotient_certificates'];assert all(str(p) in refs for p in range(2,K) if pf(p))
  compact.append('\t'.join(map(str,[j,r['marked_free_index'],r['torsion_order'],K,sum(pf(ell) for ell in range(2,K))])))
  for ell in range(2,K):
   if not pf(ell):continue
   basis=[G]+(ts if ell==2 else []);remain=set(itertools.product(range(ell),repeat=len(basis)));remain.discard((0,)*len(basis))
   for block in refs[str(ell)]:
    q=block['q'];assert pf(q) and q>2 and (4*A**3+27*B**2)%q
    rows=points(A%q,B%q,q);assert len(rows)==block['group_order'] and len(rows)%ell==0
    multiples={mul(ell,x,A,q) for x in rows}
    bp=[fp(x,q) for x in basis]
    def combine(t):
     tot=None
     for e,x in zip(t,bp):tot=plus(tot,mul(e,x,A,q),A,q)
     return tot
    remain={t for t in remain if combine(t) in multiples};pkts+=1
   assert not remain,(j,ell);tests+=1
 assert seen==exact and sorted(bad)==['-18/25','-98/33'] and tors=={1:4321,2:8}
 (dest/'s6-cohort.tsv.gz').write_bytes(gzip.compress(('\n'.join(compact)+'\n').encode(),mtime=0))
 return dict(models=len(seen),rank_one_original_source_cover=[len(first),len(more),sorted(extra)],marked_indices=idx,index_two=sorted(bad),torsion_distribution=tors,torsion_nontrivial=sorted(tlist),fresh_index_prime_checks=tests,finite_group_quotient_witnesses=pkts)
if __name__=='__main__':
 stats={'cubic':cubic(),'s6_rank_one':s6()}
 for n in ['cubic_unpointed_rows.jsonl.gz','cubic_generators_certificate.jsonl.gz','cubic_higher_bases_certificate.jsonl.gz','height200_spaces.jsonl.gz','height200_points_certificate.jsonl.gz']:contents(P,S+n)
 for n in ['s6_basis_fresh_run/all_verified.jsonl.gz','s6_full_basis_frozen_inputs.jsonl.gz']:contents(P,M+n)
 stats['sources']=members
 (dest/'independent-replay.json').write_text(json.dumps(stats,indent=2)+'\n')
 print({k:{p:v for p,v in z.items() if p!='sha_primary_on_original_ranked_models'} for k,z in stats.items() if k!='sources'})
