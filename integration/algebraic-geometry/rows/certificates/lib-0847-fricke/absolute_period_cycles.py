"""Exact rank-zero quotient determinants and level-71 integral comparison, via PARI."""
from pathlib import Path
from fractions import Fraction as Q
import json,sys
try:from cypari import pari as gp
except ImportError:
 from cypari2 import Pari
 gp=Pari()
out=Path(__file__).resolve().parent;odd=json.loads((out/'odd_tamagawa.json').read_text());records={}
for p in [23,29,31,41,47,59,71]:
 gp(f'p={p};M=msinit(p,2);L=mslattice(M,mscuspidal(M));h=matsize(L)[2]/2;T=matinverseimage(L,mshecke(M,2)*L);S=matinverseimage(L,msstar(M)*L)~;Hplus=mathnf(1+S);Hminus=mathnf(1-S);T3=matinverseimage(L,mshecke(M,3)*L);T5=matinverseimage(L,mshecke(M,5)*L)')
 gp('Ps=vector(h,j,T^(j-1));As=[matid(2*h),T,T3,T^2-2,T5,T*T3];for(j=1,2*h,B=matconcat(vector(h,k,Ps[k][,j]));if(matrank(B)==h,V=matconcat(vector(h,k,As[k][,j]));U=matinverseimage(B,V);break))')
 du=abs(Q(str(gp('matdet(U)'))));cases={};g=int(gp('h'));assert int(gp('abs(matdet(matconcat([Hplus,Hminus])))'))==2**g
 for d in [1,-3,-4,-7,-8,-11,-19,-43,-67,-163]:
  gp(f'd={d};v=vector(2*h,j,if(d==1,mseval(M,L[,j],[0,oo]),sum(a=1,abs(d),kronecker(d,a)*mseval(M,L[,j],[a/abs(d),oo]))))~;C=matconcat(vector(h,j,(T~)^(j-1)*v));H=if(d==1,Hplus,Hminus);R=matinverseimage(H,C)')
  det=abs(Q(str(gp('matdet(R)'))));r=du*det
  cases[d]={'Gauss_determinant':str(det),'normalized_L_value':str(r)}
  if d==1:base=r;continue
  from math import gcd
  tors=2 if p==41 else 1;split=int(gp('kronecker(d,p)'))==1
  if d in [-4,-8]:
   cf=({29:4,41:8,59:4}.get(p,1))*((p-1)//gcd(p-1,12) if split else gcd((p-1)//gcd(p-1,12),2))
  else:cf=odd[str(p)][str(-d)]['product']
  if p==59 and d==-8: r/=8
  if not split:
   cases[d]['analytic_order']=str(r*tors**2/cf)
  else:
   units={-3:3,-4:2}.get(d,1);val=du**2*tors**2/(2**g*units**(2*g)*base*cf);val/=8 if p==59 and d==-8 else 1
   cases[d]['Hecke_quotient']=str(val)
  if p==71:
   gp('KA=matkerint(T^3-5*T+3);KB=matkerint(T^3+T^2-4*T-3)')
   for f in ['A','B']:
    gp(f'K=K{f};tf=matinverseimage(K,T*K)~;sf=matinverseimage(K,S~*K)~;hf=mathnf(1-sf);vf=K~*v;rf=matinverseimage(hf,matconcat([vf,tf*vf,tf^2*vf]))')
    cases[d][f+'_Gauss_determinant']=str(abs(Q(str(gp('matdet(rf)')))))
 records[p]={'coefficient_determinant':str(du),'cases':cases}
 if p==71:
  gp('E=matrix(71,12,i,j,mseval(M,L[,j],[if(i==1,oo,-1/(i-1)),0]));D=matrix(71,71,i,j,if((i-j)%71==1,1,if((i-j)%71==70,-1,0)));C=-E~*D*E/6')
  rep={'pairing_integrality':int(gp('denominator(C)')),'determinant':int(gp('matdet(C)')),'gluing':list(map(int,gp('matsnf(matconcat([KA,KB]))')))}
  for f in ['A','B']:
   gp(f'K=K{f};H=matkerint(if("{f}"=="A",T~^3-5*T~+3,T~^3+T~^2-4*T~-3));tf=matinverseimage(K,T*K)~;u=(6-tf-tf^2)^(-1)*K~*H')
   rep[f]={'restricted_smith':list(map(int,gp('matsnf(K~*C*K)'))),'polarization_denominator':int(gp('denominator(u)')),'polarization_determinant':int(gp('matdet(u)'))}
  records[p]['integral_comparison']=rep
(out/'absolute_period_cycles.json').write_text(json.dumps(records,indent=1)+'\n')
for p,r in records.items():print(p,r['coefficient_determinant'],[(d,t['analytic_order']) for d,t in r['cases'].items() if 'analytic_order' in t])
