"""Independent finite Galois-affine model and the two conjugate-node computations."""
import itertools,json,sympy as S
from pathlib import Path
mul=lambda g,h:((g[0]+g[1]*h[0])%8,g[1]*h[1]%8)
G={(a,u) for a in range(8) for u in (1,3,5,7) if (-1)**a=={1:1,3:-1,5:-1,7:1}[u]}
inv=lambda g:next(h for h in G if mul(g,h)==(0,1))
assert len(G)==16 and {mul(x,y) for x in G for y in G}==G
tau=(1,3);c=(0,7);gamma=mul(mul(mul(tau,c),inv(tau)),c)
assert gamma==(2,1) and mul(mul(c,gamma),c)==inv(gamma) and inv(gamma)!=gamma
x,t=S.symbols('x t');f=(x**2+1)**2*(x**2-2)+t
disc=S.factor(S.discriminant(f,x)); assert disc==-46656*t**2*(t-2)*(t-4)**2
for b in [S.I,-S.I]:assert S.simplify(S.diff(f,x,2).subs(x,b)/2)==12
print(json.dumps({'degree':len(G),'tau':tau,'c':c,'commutator':gamma,'conjugate_by_c':inv(gamma),'discriminant':str(disc),'node_quadratic_coefficient':[12,12]}))
