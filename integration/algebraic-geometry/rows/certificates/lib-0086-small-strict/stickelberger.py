"""Compute primitive conductors and all 18 integral floor-sum witnesses in F_25."""
import json, math
from sympy import kronecker_symbol, divisors
z_powers=[(1,0),(0,1),(4,4)]
discrete_log={pow(3,j,7):j for j in range(6)}
expected={(0,0):[(1,0),(4,4),(0,1)],(21,1):[(3,0),(2,2),(0,3)],(6,1):[(2,0),(4,4),(0,1)],(14,1):[(3,0),(2,3),(4,2)]}
out=[]
for rad,disc in [(21,21),(6,24),(14,56)]:
 for a in range(3):
  for b in range(2):
   f=math.lcm(5,7 if a else 1,disc if b else 1)
   units=[x for x in range(1,f) if math.gcd(x,f)==1]
   def inverse_char(n):
    scalar=pow(n%5,-1,5)*int(kronecker_symbol(disc,n))**b
    j=(-a*discrete_log[n%7])%3 if a else 0
    return tuple(scalar*c%5 for c in z_powers[j])
   conductor=next(d for d in divisors(f) if all(inverse_char(n)==(1,0) for n in units if n%d==1%d))
   assert conductor==f
   c=2 if b==0 or rad==21 else 3 if rad==14 else (7 if a==0 else 11)
   witness=tuple(sum((c*n//f)*inverse_char(n)[i] for n in units)%5 for i in [0,1])
   assert witness==expected[rad if b else 0,b][a] and witness!=(0,0)
   out.append(dict(D=rad,a=a,b=b,conductor=f,c=c,scalar=witness))
print(json.dumps(out,indent=2))
