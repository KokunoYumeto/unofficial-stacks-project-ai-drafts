"""Exact geometric integral reductions, twist characters, and all rank-zero projection minors."""
from pathlib import Path
import importlib.util, re, json
from math import comb,prod
from itertools import combinations,product
import numpy as np
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application
try:from cypari import pari as gp
except ImportError:
 from cypari2 import Pari
 gp=Pari()
p=Path(__file__).with_name('finite_cm.py');spec=importlib.util.spec_from_file_location('cm84',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);lines=m.source.splitlines()
x,y,z=sp.symbols('x y z');S=[x,y,z]
def quart(start,end):
 s=''.join(lines[start-1:end]).split('={}',1)[1].split('\\label')[0]
 for s0 in [" ",'\\notag','\\\\','&','. ','.',',','\\end{align*}']:s=s.replace(s0,'')
 return sp.Poly(parse_expr(s.replace('^','**'),dict(zip('xyz',S)),transformations=standard_transformations+(implicit_multiplication_application,)),S,domain=sp.ZZ)
def monos(n):return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]
def macaulay(F):
 M=sp.Matrix([[int(P.coeff_monomial(tuple(r-t for r,t in zip(a,v)))) if all(r>=t for r,t in zip(a,v)) else 0 for P in map(F.diff,S) for v in monos(4)] for a in monos(7)])
 g=gp.matrix(M.rows,M.cols,list(map(int,M)));ds=list(map(int,gp.matsnf(g)));assert len(ds)==36 and ds[-1]!=0
 return ds
models={'A':quart(4768,4772),'B':quart(4773,4777),'AA':quart(5133,5136),'BB':quart(5137,5141),'41':sp.Poly(7*x**4+32*x**3*y-52*x**3*z+10*x*x*y*y-12*x*x*y*z-36*x*x*z*z+4*x*y*y*z-56*x*y*z*z+64*x*z**3-y**4-4*y**3*z+12*y*y*z*z,S)}
def projective(F,q):
 g=sp.lambdify(S,F.as_expr(),modules='math')
 return q+1-(sum(g(i,j,1)%q==0 for i in range(q) for j in range(q))+sum(g(i,1,0)%q==0 for i in range(q))+(g(1,0,0)%q==0))
def traces(level,q,which):
 gp(f'M=msinit({level},2,-1);L=mslattice(M,mscuspidal(M));T=matinverseimage(L,mshecke(M,2)*L);Q=matinverseimage(L,mshecke(M,{q})*L)')
 if level==41:return int(gp('trace(Q)'))
 pol='T^3-5*T+3' if which[0]=='A' else 'T^3+T^2-4*T-3'
 return int(gp(f'K=matkerint({pol});trace(matinverseimage(K,Q*K))'))
cases=[('A',[2,47,71],[3,5,7,11,13],-47),('B',[2,7,11,71],[3,5,13,17,19],77),('AA',[2,7,71],[3,5,11,13],-7),('BB',[2,3,13,71],[5,7,11,17,19,23],-39),('41',[2,41],[3,5,7,11,13],-1)]
report={}
for name,bad,qs,target in cases:
 F=models[name];sn=macaulay(F);ds=[sg*prod(pp) for sg in [1,-1] for k in range(len(bad)+1) for pp in combinations(bad,k)]
 pairs=[]
 for q in qs:
  t=projective(F,q);b=traces(41 if name=='41' else 71,q,name);ds=[d for d in ds if int(gp.kronecker(d,q))*b==t];pairs.append([q,b,t])
 assert ds==[target];assert set(sp.factorint(sn[0]))<=set(bad)
 report[name]={'Macaulay_Smith':sn,'modular_and_actual_projective_traces':pairs,'unique_descent_character':target}
for name,field,coords in [('AA',17,[17+9*sp.sqrt(17),51+15*sp.sqrt(17),34]),('AA',-51,[471+3*sp.sqrt(-51),1329-23*sp.sqrt(-51),494]),('B',1,[-1,3,3])]:
 assert sp.expand(models[name].as_expr().subs(dict(zip(S,coords))))==0
F=[int(m.models[71].nth(i)) for i in range(15)];ans=[]
def minor(q,d,a,b,N,remove):
 cc=F if a is not None else F[::-1];a=a or 0;v=[d*sum(comb(j,i)*cc[j]*a**(j-i) for j in range(i,15))%q for i in range(15)];cs=[b];inv=pow(2*b,-1,q)
 for i in range(1,2*N):cs.append(((v[i] if i<15 else 0)-sum(cs[j]*cs[i-j] for j in range(1,i)))*inv%q)
 mat=np.array([[cs[i-j] for j in range(N-6)] for i in range(N+1,2*N) if i not in remove],dtype=np.int64);det=1
 for i in range(len(mat)):
  pp=np.flatnonzero(mat[i:,i]%q);assert len(pp)>0;k=int(pp[0])+i
  if k!=i:mat[[i,k]]=mat[[k,i]];det=-det
  t=int(mat[i,i]);det=det*t%q
  mat[i+1:,i:]=(mat[i+1:,i:]-mat[i+1:,i,None]*(pow(t,-1,q)*mat[i,i:])[None,:])%q
 return int(det%q)
for q,d,N,rows in [(5,-287,359,[(1,2,[712,713,714,716,717],3),(2,2,[713,714,715,716,717],2),(3,2,[712,714,715,716,717],3),(4,2,[713,714,715,716,717],3)]),(3,-119,45,[(0,1,[84,86,87,88,89],2),(None,1,[85,86,87,88,89],2)]),(3,77,61,[(1,1,[116,117,118,120,121],1),(2,1,[117,118,119,120,121],1)])]:
 for a,b,R,t in rows:assert minor(q,d,a,b,N,R)==t;ans.append([q,d,N,a,R,t])
report['Hasse_obstruction_minors']=ans
p.with_name('plane_models.json').write_text(json.dumps(report,indent=1)+'\n');print([(n,r['unique_descent_character']) for n,r in report.items() if n!='Hasse_obstruction_minors'],len(ans))
