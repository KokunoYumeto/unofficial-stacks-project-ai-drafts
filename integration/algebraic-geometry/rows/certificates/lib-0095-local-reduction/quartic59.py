"""Recover the 59-pair finite input, check minimal arithmetic and certify the Mellin cutoff and tail."""
import json,re,sys
from fractions import Fraction as F
from pathlib import Path
from cypari import pari
from flint import arb,ctx
ctx.prec=192
s=Path(sys.argv[1]).read_text()
def rows(key):
 pos=s.index('\\label{'+key+'}')
 return [r.rstrip('\\').split('&') for r in s[pos:].split('\\end{longtable}',1)[0].splitlines() if re.match(r'^-?\d+&',r)]
inputs=rows('tab-selmer-quartic59-generators');analytic={int(r[0]):r[1:] for r in rows('tab-selmer-quartic59-analytic')}
out=[]
for d,x,y,cE,cG,u in inputs:
 d=int(d);x,y=F(x),F(y);N,M,L,eps=analytic[d]
 E=pari.ellinit([0,0,0,-d,0]);G=pari.ellinit([0,0,0,4*d,0])
 assert y*y==x*x*x-d*x and int(pari.ellrootno(E))==-1
 R=pari.ellglobalred(E);S=pari.ellglobalred(G)
 assert int(R[0])==int(S[0])==int(N) and int(R[2])==int(cE) and int(S[2])==int(cG) and int(S[1][0])==int(u)
 c=2*arb.pi()/arb(int(N)).sqrt();t=int(M);assert c*(t-1)<18 and c*t>=18
 tail=4*(-c*(t+1)).exp()/(c*(t+1)*(1-(-c).exp()));assert tail<arb(L)
 out.append(dict(D=d,P=[str(x),str(y)],conductor=N,cutoff=t,exact_Tamagawa_products=[int(cE),int(cG)],analytic_derivative_lower_bound_from_source=L,analytic_BSD_error_from_source=eps,independent_tail=str(tail)))
assert len(out)==len(analytic)==59
print(json.dumps(out,indent=2))
