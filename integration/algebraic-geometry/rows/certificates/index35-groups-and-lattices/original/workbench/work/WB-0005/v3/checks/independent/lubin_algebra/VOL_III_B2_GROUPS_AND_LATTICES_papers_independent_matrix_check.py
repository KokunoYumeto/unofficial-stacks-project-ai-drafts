#!/usr/bin/env python3
"""Independent companion-matrix check of the relative elementary exponents.
No external packages or input files. Run with Python 3; writes JSON in cwd.
Matrices are constructed from multiplication in V[t]/E, not from the predicted exponents.
The symbol P=ell**e is a distinguished element of valuation e for these algebra tests.
It is not asserted to be a rational prime. Arithmetic applicability is proved in the note.
"""
from fractions import Fraction as F
import random,time,json
from pathlib import Path

def val(x,l):
 if not x:return 10**9
 a,b=x.numerator,x.denominator
 z=0
 while a%l==0:a//=l;z+=1
 while b%l==0:b//=l;z-=1
 return z

def smith_vals(M,l):
 A=[r[:] for r in M];n=len(A);out=[]
 for k in range(n):
  vv,i,j=min((val(A[i][j],l),i,j) for i in range(k,n) for j in range(k,n))
  if vv==10**9:return out+[None]*(n-k)
  A[k],A[i]=A[i],A[k]
  for r in A:r[k],r[j]=r[j],r[k]
  a=A[k][k];out.append(vv)
  for i in range(k+1,n):
   if not A[i][k]:continue
   q=A[i][k]/a
   for j in range(k+1,n):A[i][j]-=q*A[k][j]
   A[i][k]=F(0)
 return out

def g_matrix(l,e,bs,units,coeffs):
 P=l**e
 # E=t^e + P sum coeffs[k] t^k, constant coefficient a0 is a unit times P.
 a=[F(P*c) for c in coeffs]
 ti=[F(-a[k+1]/a[0]) for k in range(e-1)]+[F(-1/a[0])]
 G=[[F(int(i==j)) for j in range(e)] for i in range(e)]
 for v,u in zip(bs,units):
  c=F(u*l**v)
  # (I-c T^{-1})G: T^{-1} col acts by shift plus outer product.
  G=[[G[i][j]-c*(ti[i]*G[0][j]+(G[i+1][j] if i+1<e else 0)) for j in range(e)] for i in range(e)]
 return G

def predicted(e,bs):
 s=0;ds=[]
 for b in bs:
  j=len(ds)+1
  ds.append(max(0,e-s-j*b));s+=b
 nz=[d for d in ds if d]
 return sorted([-d for d in nz]+[d for d in nz]+[0]*(e-2*len(nz)))

if __name__=='__main__':
 rng=random.Random(261200023);rows=[];start=time.time()
 for l in [2,3,5]:
  for e in range(1,27):
   choices=[list(range(2,e)),[b for b in range(2,e) if rng.randrange(2)],[b for b in [2,4,8,16] if b<e]]
   for trial,bs in enumerate(choices):
    cs=[1]+[rng.randint(-3,3) for _ in range(e-1)]
    units=[rng.choice([u for u in range(1,9) if u%l]) for _ in bs]
    actual=smith_vals(g_matrix(l,e,bs,units,cs),l);want=predicted(e,bs)
    row={'l':l,'e':e,'bs':bs,'units':units,'coefficients':cs,'actual':actual,'predicted':want,'ok':actual==want}
    rows.append(row)
    if actual!=want:
     print('FAIL',json.dumps(row),flush=True);break
   if rows[-1]['ok'] is False:break
  if rows[-1]['ok'] is False:break
 controls=[]
 for l,e,bs,units,coeff in [(2,5,[1],[1],[-1,0,0,0,0]),(2,5,[2,2],[1,-1],[-1,0,0,0,0]),(3,5,[2,2],[1,-1],[-1,0,0,0,0])]:
  actual=smith_vals(g_matrix(l,e,bs,units,coeff),l)
  naive=predicted(e,bs)
  controls.append({'residue_prime':l,'e':e,'valuations':bs,'units':units,'actual':actual,'naive_prediction':naive,'false_claim_rejected':actual!=naive})
 summary={'positive_cases':len(rows),'all_positive_cases_pass':all(r['ok'] for r in rows),'negative_controls':len(controls),'all_false_claims_rejected':all(r['false_claim_rejected'] for r in controls)}
 print(json.dumps(summary,sort_keys=True),flush=True)
 Path('VOL_III_B2_GROUPS_AND_LATTICES_papers_independent_matrix_results.json').write_text(json.dumps({'summary':summary,'cases':rows,'controls':controls},indent=2)+'\n')
 if not summary['all_positive_cases_pass'] or not summary['all_false_claims_rejected']:raise SystemExit(1)
