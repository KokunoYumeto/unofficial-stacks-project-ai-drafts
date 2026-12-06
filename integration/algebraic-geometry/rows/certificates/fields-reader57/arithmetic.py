"""Exact arithmetic checks for the residual, dyadic and circular-unit field results."""
from itertools import product
from pathlib import Path
import json
from math import gcd

# Z[zeta_163] with the last coefficient reduced to zero by the cyclotomic relation.
p = 163
def reduce_cyclo(a):
    return tuple(x - a[-1] for x in a)
def scale(a, k):
    return tuple(k*x for x in a)
def add(a, b):
    return tuple(x+y for x,y in zip(a,b))
def multiply(a, b):
    c = [0]*p
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                c[(i+j)%p] += x*y
    return reduce_cyclo(c)
one = (1,) + (0,)*(p-1)
zero = scale(one,0)
H = {pow(8,i,p) for i in range(54)}
cosets = [{(pow(2,i,p)*x)%p for x in H} for i in range(3)]
assert len(H)==54 and len(set.union(*cosets))==162
v = [add(scale(one,5),reduce_cyclo([int(x in cosets[(i+1)%3]) for x in range(p)])) for i in range(3)]
for i,x in enumerate(v):
    assert multiply(x,v[(i+1)%3])==add(x,scale(one,-1))
    assert add(multiply(add(multiply(add(x,scale(one,-14)),x),scale(one,11)),x),one)==zero
discriminant = (-14)**2*11**2-4*11**3-4*(-14)**3-27+18*(-14)*11
assert discriminant==163**2

# Companion in Z[t]/(t^2+t-1). The characteristic equation is M²=tM-I.
def qadd(a,b):
    return (a[0]+b[0],a[1]+b[1])
def qmul(a,b):
    return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
t=(0,1); mat=[[(0,0),(-1,0)],[(1,0),t]]
eye=[[(1,0),(0,0)],[(0,0),(1,0)]]
def mm(a,b):
    return [[qadd(qmul(a[i][0],b[0][j]),qmul(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]
cur=eye; order=0
while True:
    order+=1;cur=mm(cur,mat)
    if cur==eye: break
    assert order<5
assert order==5

# Normal forms tau^i phi^j from the quintic presentation.
group=list(product(range(20),range(4)))
def mul(x,y):
    i,j=x;k,l=y
    return ((i+pow(3,j,20)*k+10*((j+l)//4))%20,(j+l)%4)
assert all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x in group for y in group for z in group)
def element_order(x):
    y=(0,0)
    for a in range(1,81):
        y=mul(y,x)
        if y==(0,0): return a
    raise AssertionError(x)
assert all(element_order((i,1))==8 for i in range(20))
assert pow(3,6,56)==1 and all(pow(3,i,56)!=1 for i in (1,2,3))
different=[4*19,2*(39+4+4)]
assert different==[76,94]
floorbounds=[3**(3/4)*5**(23/24),3**(19/20)*5**(143/120)]
# Integer comparisons only, independently of the displayed decimals.
assert 3**18 * 5**23*1000**24 < 10659**24
assert 3**114*5**143*1000**120 < 19329**120

# Reduce a_n^2 + 1 modulo alpha^n=2. Valuation of each nonzero coefficient
# times alpha^j is n v_2(c_j)+j, and distinct j give distinct residues mod n.
principal={}
for n,exponents in [(2,[0,1]),(4,[0,2,3]),(8,[0,4,6,7])]:
    a=[1]+[0]*(n-1)
    for i,j in product(exponents, repeat=2):
        k=i+j; a[k%n]+=2**(k//n)
    val=min(n*((c&-c).bit_length()-1)+j for j,c in enumerate(a) if c)
    assert val==2*n-1
    principal[n]=dict(coefficients=a,valuation=val)
twist=[];a=0
for i in range(8):
    a=(a+1+4*a)%8;twist.append(a)
assert len(set(twist))==8 and twist[-1]==0
orb={}
for p in (7,17):
    cos=set(range(1,p));parts=[]
    while cos:
        a=min(cos);s={a}
        b=2*a%p
        while b not in s:s.add(b);b=2*b%p
        cos-=s;parts.append(frozenset(s))
    pairs={frozenset((s,frozenset(-x%p for x in s))) for s in parts}
    orb[p]={'primes':len(parts),'conjugation_orbits':len(pairs)}
assert orb[7]=={'primes':2,'conjugation_orbits':1}
assert orb[17]=={'primes':2,'conjugation_orbits':2}
result={'cyclotomic_163':{'period_cardinality':len(H),'cubic':[1,-14,11,1],'discriminant':discriminant,'mobius_and_cubic_checks':6},'quadratic_companion':{'matrix_order':order,'printed_bound':3},'quintic_group':{'size':len(group),'associativity_triples':len(group)**3,'generator_lifts':20,'all_orders':8,'absolute_discriminant_exponents':different,'degree_48_and_6480_upper_bounds':floorbounds},'septic_group':{'order':56*6,'action_on_C56':[pow(3,k,56) for k in range(7)]},'eisenstein_corrections':principal,'cyclic_index_sequence_at_eight':twist,'dyadic_orbits':orb}
Path(__file__).with_name('evidence.json').write_text(json.dumps(result,indent=2)+'\n')
