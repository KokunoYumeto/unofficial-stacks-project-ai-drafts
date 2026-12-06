"""Intersection traces and Newton determinants for y²=x³+x over F5."""
from sympy import symbols
from sympy.polys.polytools import invert, rem
from sympy import Poly

q=5
npoints=1+sum((y*y-x**3-x)%q==0 for x in range(q) for y in range(q))
trace=q+1-npoints
t=symbols('t')
ps=[Poly(t-1,t,domain='QQ'),Poly(t*t-trace*t+q,t,domain='QQ'),Poly(t-q,t,domain='QQ')]
total=ps[0]*ps[1]*ps[2]
projectors=[]
for p in ps:
    complementary=total.exquo(p)
    projectors.append(rem(complementary*invert(complementary,p),total))
def graph_trace(r,j):
    if j==0: a=2
    else:
        previous,a=2,trace
        for _ in range(1,j): previous,a=a,trace*a-q*previous
    return 1-2**r*a+4**r*q**j
def degreewise(r):
    return [(-1)**i*sum(c*graph_trace(r,e) for (e,),c in proj.terms()) for i,proj in enumerate(projectors)]
u=degreewise(1);u2=degreewise(2)
assert npoints==4 and u==[1,4,4] and u2==[1,8,16]
det=[u[0],(u[1]**2-u2[1])/2,u[2]]
assert det==[1,4,4] and det[0]*det[1]*det[2]==16
print('F5 points',npoints,'trace',trace,'degreewise traces',u,'degreewise determinants',det)
