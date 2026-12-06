"""Integral checks for the sextic CM example at lib-0868, 868.5."""
import sympy as s
x, y = s.symbols('x y')
g = lambda a: a**3 - 6*a**2 + 8*a - 2
f = x**6 - 3*x**5 + 9*x**4 - 13*x**3 + 14*x**2 - 8*x + 2
def rem(a):
    return s.rem(a, f, x).expand()
def norm(a):
    return s.resultant(f, a, x)
def char(a):
    return s.resultant(f, y-a, x).expand()
z=x*(1-x)
assert (f + g(z)).expand()==0
assert s.discriminant(f,x)==-503792 and s.factorint(503792)=={2:4,23:1,37:2}
assert [s.sign(g(a)) for a in (s.Rational(1,4),s.Rational(1,2),1,2,4,5)]==[-1,1,1,-1,-1,1]
expected={5:[2,4],7:[],11:[],13:[],17:[],19:[6,14]}
assert {p:[a for a in range(p) if f.subs(x,a)%p==0] for p in expected}==expected
assert s.Poly(f-(x**3+x**2+x+2)*(x**3+2*x**2+1),x,modulus=3).is_zero
assert all(s.Poly(t,x,modulus=3).is_irreducible for t in [x**3+x**2+x+2,x**3+2*x**2+1])
u=13*z**2-74*z+81
assert rem(u*z**3)==2 and rem(u**3-59*u**2+39*u-1)==0
a5=x**5-3*x**4+8*x**3-11*x**2+9*x-3
a19=-x**3+2*x**2-5*x+3
assert [norm(a) for a in (x,1-x,a5,a19)]==[2,2,5,19]
assert [a5.subs(x,a)%5 for a in (4,2)]==[0,4]
assert [a19.subs(x,a)%19 for a in (6,14)]==[0,13]
pi=-x**5+3*x**4-9*x**3+12*x**2-13*x+5
pi_bar=pi.subs(x,1-x)
assert rem(pi*pi_bar)==3 and norm(pi)==27
assert char(pi)==y**6-2*y**5+5*y**4-8*y**3+15*y**2-18*y+27
assert char(3*pi_bar)==y**6-6*y**5+45*y**4-216*y**3+1215*y**2-4374*y+19683
print("All sextic discriminant, congruence, norm, root, unit and characteristic-polynomial checks passed.")
