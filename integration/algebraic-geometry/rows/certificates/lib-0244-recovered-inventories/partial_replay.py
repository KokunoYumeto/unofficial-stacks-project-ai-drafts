"""Check surviving cells without equating different dated proof scopes."""
import collections,gzip,json,re,sys
from fractions import Fraction as F
from pathlib import Path
import replay as c
def read(pre,name):
 return list(c.iterrows(pre,name))
def count(z):return {str(k):v for k,v in collections.Counter(z).items()}
q=read(c.S,'quartic_height200_classification.jsonl.gz');qd={r['D']:r for r in q}
assert len(qd)==29789
groups=count((tuple(r['Sha_E_2primary']),tuple(r['Sha_G_2primary'])) for r in q if r['primary_groups_proved'])
out={'quartic':{'models':len(qd),'exact_ranks':sum(r['rank'] is not None for r in q),'intervals':count(tuple(r['rank_bounds']) for r in q),'primary':groups}}
possible=[r for r in q if r['rank_bounds']==[1,2]]
for r in possible:assert r['E_full_two']['rank_upper']==r['G_full_two']['rank_upper']==2
out['quartic']['marks_per_unresolved_model']=count(len(r['marked']) for r in possible)
out['quartic']['single_parameter_rank_two_candidates']={r['D']:r['marked'][0]['parameter'] for r in possible if len(r['marked'])==1}
late=[26983817,116492990,219197870,239987090,514170060,686783220,707854220,977593526,1058644730,1297045442,1612685162]
assert all(qd[d]['rank']==2 for d in late);out['quartic']['november_explicit_cp8_to_cp10_models_already_rank_two_in_december']=late
uk=collections.defaultdict(list)
for r in c.iterrows(c.M,'universal_statement_checks.jsonl.gz'):
 a,b=r['a'],r['b'];B=r['B'];u=r['u'];h=a-1728*b;assert -1728*a*a*b*h**3==B*u**6
 mark=c.pt(r['point']);assert mark==(F(a*h,u*u),F(a*h*h,u**3)) and c.oncurve(mark,0,B)
 uk[B].append((str(F(a,b)),mark))
assert len(uk)==48925 and sum(map(len,uk.values()))==48926
ub=read(c.S,'universal_bases_exact.jsonl.gz');assert len(ub)==18066 and len({r['B'] for r in ub})==len(ub)
ue={};tot=collections.Counter();coords=0;block=0;maps=0
for r in ub:
 b=r['B'];G=c.pt(r['basis']);assert c.oncurve(G,0,b) and r['full_basis_proved']
 m=r['signed_multiple'];assert abs(m)==r['marked_index'];t=r['torsion_order'];tot[abs(m)]+=1
 assert all(str(p) in r['saturation'] for p in range(2,r['strict_index_bound']) if c.pf(p));block+=len(r['saturation'])
 for ellstr,witnesses in r['saturation'].items():
  ell=int(ellstr); ordered=[G]
  if t%ell==0:
   if ell==2:
    u=round(b**(1/3));assert u**3==b;ordered.append((F(-u),F(0)))
   else:
    u=c.math.isqrt(b);assert ell==3 and u*u==b;ordered.append((F(0),F(u)))
  remain=set(c.itertools.product(range(ell),repeat=len(ordered)));remain.remove((0,)*len(ordered))
  for w in witnesses:
   q=w['q'];assert c.pf(q) and q>3 and b%q;pts=c.points(0,b%q,q);assert len(pts)==w['order']
   quot={c.mul(ell,h,0,q) for h in pts};reduced=[c.fp(P,q) for P in ordered]
   def combine(vec):
    result=None
    for e,P in zip(vec,reduced):result=c.plus(result,c.mul(e,P,0,q),0,q)
    return result
   remain={v for v in remain if combine(v) in quot};maps+=1
  assert not remain,(b,ell)
 for j,P in uk[b]:
  diff=c.plus(P,c.mul(-m,G,0),0);assert c.mul(t,diff,0) is None,(b,j,m,P,G,diff)
  coords+=1
 if abs(m)!=1:ue[b]={'j':[j for j,p in uk[b]],'index':abs(m)}
assert tot=={1:18058,2:5,3:3}
cnt=0;cp=0;rr=collections.Counter()
for r in c.iterrows(c.S,'universal_points_final.jsonl'):
 b=r['B'];assert b in uk and all(c.oncurve(c.pt(P),0,b) for P in r['points']);cp+=len(r['points']);cnt+=1
 rr[(r['rank_lower'],r['rank_upper'])]+=1
out['universal']={'models_checked':cnt,'rank_exact':sum(v for (a,b),v in rr.items() if a==b),'points_on_curve':cp,'rank_one_models_with_mark_checked':len(ub),'coordinate_identities':coords,'saturation_prime_blocks_replayed':block,'finite_maps_replayed':maps,'marked_indices':tot,'exceptions':ue,'ranks':{str(k):v for k,v in rr.items()}}
v={r['j']:r['rank'] for r in c.iterrows(c.M,'s6_basis_fresh_run/all_verified.jsonl.gz') if r['passed']}
known=collections.defaultdict(set)
for k,i in v.items():known[i].add(k)
oldsets={}
for n in ['s6_bases_partial.jsonl.gz','s6_bases_initial_partial_checkpoint06.jsonl.gz','s6_bases_new_partial_checkpoint06.jsonl.gz']:
 sets=collections.defaultdict(set)
 for r in c.iterrows(c.S,n):
  if r.get('full_basis_proved'):
   sets[r['rank']].add(r['j']);known[r['rank']].add(r['j'])
 oldsets[n]={i:len(x) for i,x in sets.items()}
orig={};dicts=json.loads(c.P.read(c.S+'s6_rank_dictionary_0031.json'))
for ed,lines,N in [('s6_rank_three_full_bases479.tex',(54,162),479),('s6_rank_three_factor2_150.tex',(34,77),150),('s6_rank_three_nonsingular51.tex',(155,195),51)]:
 n=next(n for n in c.Z.namelist() if n.endswith('/papers/selmer/'+ed));txt=c.Z.read(n).decode().splitlines()[lines[0]-1:lines[1]]
 vals=set()
 for l in txt:
  if '&' not in l:continue
  if N==51:
   vals.update(str(F(v)) for v in re.findall(r'\$(-?\d+(?:/\d+)?)\$',l));continue
  if re.match(r'\s*-?\d+[/ &]',l):
   vals.update(str(F(v)) for v in re.findall(r'(?<![\w/])-?\d+(?:/\d+)?(?![\w/])',l))
 assert len(vals)==N,(N,len(vals))
 orig[str(N)]={'source':n,'rank3_bases_reopened_in_later_population':len(vals&known[3]),'absent_from_later_certified_basis_population':sorted(vals-known[3])}
from collections import Counter
out['s6']={'full_fresh_bases':count(v.values()),'union_all_four_cohorts':{i:len(s) for i,s in known.items()},'other_archived_earlier_bases':oldsets,'rank3_original_keys':orig,'december_intervals':count((r['rank_lower'],r['rank_upper']) for r in dicts.values())}
(c.dest/'partial-replay.json').write_text(json.dumps(out,indent=1)+'\n')
print(out['s6'],{k:v for k,v in out['universal'].items() if k!='ranks'},out['quartic']['marks_per_unresolved_model'])
