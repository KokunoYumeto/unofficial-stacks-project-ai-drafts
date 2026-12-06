"""Recalculate branch loci, integral differential models and all signed least twists."""
from pathlib import Path
import csv, gzip, json, re
from sympy import Poly, Symbol, ZZ, GF, gcd, resultant, factor, discriminant, factorint, primerange
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
root=Path(__file__).resolve().parents[3]
source=(root/'units/sources/lib-0847/SER_SELMER_OGG_ogg.tex').read_text()
out=Path(__file__).resolve().parent
x=Symbol('t'); y=Symbol('w')
def tex_polynomial(s):
 s=re.sub(r'\^\{(-?\d+)\}',r'**\1',s).replace('\\\\','').replace('&','').replace(' ','').replace('\n','')
 return Poly(parse_expr(s,{'t':x},transformations=standard_transformations+(implicit_multiplication_application,)),x,domain=ZZ)
models={int(p):tex_polynomial(s) for p,s in re.findall(r'F_\{(\d+)\}\(t\)&=(.*?)\\end\{split\}',source,re.S)}
hp={23:x**3+x+1,29:x**3+x**2+x,31:x**3+x+1,41:x**4+x,47:x**5+x**3+1,59:x**6+1,71:x**7+x**5+x**4+x**3+1}
branch={23:x**3-2*x**2-17*x-25,31:x**3-17*x-27,47:x**5-5*x**3-20*x**2-24*x-19,59:x**3+2*x**2+1,71:x**7-7*x**5-11*x**4+5*x**3+18*x**2+4*x-11}
models_report={}
for p,h in hp.items():
 F=models[p];H=Poly(h,x,domain=ZZ);f=(F-H**2).exquo_ground(4)
 f2=f.set_modulus(2);h2=H.set_modulus(2)
 smooth=gcd(h2,f2.diff()**2+h2.diff()**2*f2);assert smooth.degree()==0
 fpp=F.set_modulus(p);roots=[j for j in range(p) if fpp.eval(j)==0];assert len(roots)*2==F.degree()
 sq=Poly(1,x,domain=GF(p))
 for r in roots:sq*=Poly(x-r,x,domain=GF(p))
 assert sq**2==fpp
 dis=factorint(abs(int(F.discriminant())));assert set(dis)<={2,p}
 if p in branch: assert F.rem(Poly(branch[p],x,domain=ZZ)).is_zero
 models_report[p]={'char2_gcd':str(smooth.as_expr()),'nodes':roots,'discriminant':{str(q):e for q,e in dis.items()},'branch_factor':str(branch.get(p,''))}
F=models[29].as_expr();v=21*x**5+20*x**4-389*x**3-984*x**2-447*x-38
assert Poly(v*v+580*v-4*58**2,x).rem(Poly(F,x)).is_zero
r=-6*x**7-29*x**6+58*x**5+458*x**4+678*x**3+122*x**2-312*x+16
quartic=Poly(resultant(models[41].as_expr(),41*y-r,x)/41**8,y);fac=quartic.factor_list();assert len(fac[1])==1 and fac[1][0][1]==2 and fac[1][0][0].degree()==4
qpolys=[y**3-5*y+3,y**3+y**2-4*y-3]
assert all(discriminant(f,y)==257 for f in qpolys)
res71=int(resultant(*qpolys,y));assert abs(res71)==9
(out/'finite_cm.json').write_text(json.dumps({'levels':models_report,'p29_quadratic_identity':True,'p41_richelot_quartic':str(fac),'level71_resultant':res71},indent=1)+'\n')
def least():
 levels=[2,3,5,7,11,13,17,19,23,29,31,41,47,59,71];limit=7449289
 allowed=bytearray([1])*(limit+1)
 for q in list(primerange(2,int(limit**.5)+1)):
  k=q*q;allowed[k::k]=b'\0'*(limit//k)
 for q in levels:allowed[q::q]=b'\0'*(limit//q)
 tables={p:[int(a not in {i*i%p for i in range(1,p)}) for a in range(p)] for p in levels[1:]}
 first=[None]*65536;count=0
 for n in range(3,limit+1,2):
  if not allowed[n]:continue
  count+=1;d=n if n%4==1 else -n
  idx=(32768 if d<0 else 0)+int(d%8==5)
  for i,q in enumerate(levels[1:],1):idx+=tables[q][d%q]<<i
  if first[idx] is None:first[idx]=d
 assert count==1048684 and None not in first and max(first)==7449289 and min(first)==-5227543 and first[0]==6051049 and first[32768]==-1908191
 with gzip.open(out/'least_twists.tsv.gz','wt') as f:
  f.write('index\tleast_discriminant\n');f.writelines(f'{i}\t{d}\n' for i,d in enumerate(first))
 print(count,len(first),max(first),min(first))
if __name__=='__main__':least()
def odd_factors():
 from math import gcd as plain_gcd
 terms={}
 for p in hp:
  g=models[p].degree()//2-1;n=(p-1)//plain_gcd(12,p-1);terms[p]={}
  for q in [3,7,11,19,43,67,163]:
   F=models[p].set_modulus(q);degrees=[f.degree() for f,e in F.factor_list()[1] for _ in range(e)]
   g2=len(degrees)-2 if any(d%2 for d in degrees) else len(degrees)-(g%2==0)
   two=2**g2;cp=(n if pow((-q)%p,(p-1)//2,p)==1 else plain_gcd(2,n))
   perm=[];a=0
   for d in degrees:
    perm+=[a+(j+1)%d for j in range(d)];a+=d
   full=(1<<a)-1;fixed=0
   for v in range(1<<a):
    if v.bit_count()%2 or v>full^v:continue
    im=sum((1<<j) for i,j in enumerate(perm) if v&(1<<i))
    fixed+=im in (v,full^v)
   assert fixed==two
   terms[p][q]={'factor_degrees':degrees,'ramified_factor':two,'level_factor':cp,'product':cp*two}
 out=(Path(__file__).resolve().parent/'odd_tamagawa.json');out.write_text(json.dumps(terms,indent=1)+'\n')
if __name__=='__main__':odd_factors()
