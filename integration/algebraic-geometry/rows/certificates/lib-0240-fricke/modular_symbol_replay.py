"""Recover exact twisted-central-value indicators from Manin symbols for Γ₀(p).
Usage: python modular_symbol_replay.py /path/to/research/ogg output.tsv
Requires sympy and a C++17 compiler. Output uses independently chosen coordinates.
"""
import collections,json,math,pathlib,subprocess,sys,tempfile
from fractions import Fraction as Fr
import sympy as S
base=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);x=S.Symbol('x'); loads=lambda f:json.loads((base/f).read_text()); raw=loads('modular_symbol_bases.json'); summary=loads('exact_central_values_summary.json')
ps=[11,17,19,23,29,31,41,47,59,71];D=lambda n: n and (n%4==1 and all(n%(a*a) for a in range(2,math.isqrt(abs(n))+1)) or n%4==0 and (n//4)%4 in (2,3) and all((n//4)%(a*a) for a in range(2,math.isqrt(abs(n//4))+1)))
def coords(p):
 def label(c,d):return c*pow(d,-1,p)%p if d%p else p
 def vec_path(a,b): # oriented infinity to a/b
  v=S.zeros(p+1,1)
  if not b:return v
  z=Fr(a,b);u,w=z.numerator,z.denominator;b0,b1=1,0;sig=-1
  while w:
   q,r=divmod(u,w);nb=q*b1+b0;v[label(sig*nb,b1)]+=1;b0,b1=b1,nb;sig=-sig;u,w=w,r
  return v
 rel=[]; imgs=[]
 for j in range(p+1):
  c,d=(j,1) if j<p else (1,0)
  for L in [[(c,d),(d,-c)],[(c,d),(d,-c-d),(-c-d,c)]]:
   v=[0]*(p+1)
   for z in L:v[label(*z)]+=1
   rel.append(v)
  s,t=((0,1),(1,c)) if j<p else ((1,0),(0,1)); col=S.zeros(p+1,1)
  for (a,b),sgn in [(s,-1),(t,1)]:
   col+=sgn*(vec_path(2*a,b)+vec_path(a,2*b)+vec_path(a+b,2*b))
  imgs.append(col)
 r,piv=S.Matrix(rel).rref();free=[i for i in range(p+1) if i not in piv];Q=S.zeros(len(free),p+1)
 for k,i in enumerate(free):Q[k,i]=1
 for j,i in enumerate(piv):
  for k,f in enumerate(free):Q[k,i]=-r[j,f]
 H=S.Matrix.hstack(*(Q*imgs[f] for f in free)); assert H*Q==Q*S.Matrix.hstack(*imgs)
 pols=[S.Poly(t['hecke_charpolys']['2'].replace('^','**'),x) for t in raw if t['level']==p and t['sign']==1]; cp=S.Poly(H.charpoly(x).as_expr(),x); assert cp==S.Poly(x-3,x)*math.prod(t*t for t in pols)
 def at(poly):
  t=S.zeros(H.rows)
  for c in poly.all_coeffs():t=t*H+c*S.eye(H.rows)
  return t
 return [at(S.Poly(x-3,x)*math.prod(o for o in pols if o!=pol))*Q for pol in pols]
keys=[(p,d) for p in ps for n in [2000 if p<20 else 500] for d in range(-n,n+1) if D(d)]
with tempfile.TemporaryDirectory() as tmp:
 path=pathlib.Path(tmp)/'paths';src=pathlib.Path(__file__).with_name('manin_paths.cpp');subprocess.run(['g++','-O2','-std=c++17',str(src),'-o',str(path)],check=True);lines=subprocess.check_output([str(path)],input=''.join(f'{p} {d}\n' for p,d in keys),text=True).splitlines()
count=collections.Counter();factors=collections.Counter();scan=[]
for p in ps:
 projs=coords(p)
 for l in lines:
  v=list(map(int,l.split()));lv,d=v[:2]
  if lv!=p:continue
  if v[2:]==[0]*(p+1):im=[[0]*t.rows for t in projs]
  else:im=[list(t*S.Matrix(v[2:])) for t in projs]
  nz=[any(t) for t in im];count[p]+=all(nz)
  for j,b in enumerate(nz,1):factors[p,j]+=b
  scan.append(f'{p}\t{d}\t{int(all(nz))}\t'+ '|'.join(','.join(map(str,t)) for t in im)+'\n')
 for j,g in enumerate(projs,1):assert factors[p,j]==summary['by_level'][str(p)]['orbit_nonvanishing_counts'][str(j)],(p,j,factors[p,j]);
 assert count[p]==summary['by_level'][str(p)]['all_central_values_nonzero'],(p,count[p])
assert len(scan)==5806;out.write_text('level\tdiscriminant\tall_central_values_nonzero\tprojected_Manin_coordinates_by_orbit\n'+''.join(scan)); print(dict(count))
