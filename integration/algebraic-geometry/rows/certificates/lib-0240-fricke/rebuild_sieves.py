"""Reconstruct Fricke sieve intersections from the equations and printed primes.

Usage: python rebuild_sieves.py WORKBENCH LEVEL TWIST OUTPUT_JSON
The input files contain the curves and the four Kummer generators. No saved
sieve masks, candidate chains or lists of surviving tuples are read.
"""
import itertools
import json
import math
import sys
from pathlib import Path
from cypari import pari

work = Path(sys.argv[1]) / 'research/ogg'
level,twist = map(int,sys.argv[2:4])
output = Path(sys.argv[4])
# The first column is the coefficient modulus; the last is the expected final count.
schedule = {
    (23,161): [(64,'order',[5,11,31,59,67,97,109,599,607,883],0)],
    (23,385): [(64,'order',[13,17,29,59,67,83],32),(256,'order',[83],0)],
    (31,93): [(64,'order',[5,7,11,67,349],160),(128,'order',[349,653,857,1523,4127],96),
              (512,'order',[6053,8297,9059,15439,19391],192),
              (512,'exponent',[6053,8297,9059,15439,61483],12),
              (2048,'exponent',[8297,12323,61483],8),(2048,'exponent',[1049],0)]}
models=json.loads((work/'ogg_cubic_field_elliptic_quotients_scaled.json').read_text())
base=next(c for c in models['base_models'] if c['level']==level)
case=next(c for c in models['cases'] if (c['level'],c['D'])==(level,twist))['quotient_classes']
assert len(case)==1
case=case[0]
gen=json.loads((work/f'cubic_{level}_{twist}_mod_two_generation.json').read_text())
sextic=next(c['F_coefficients'] for c in json.loads((work/'cover_equations.json').read_text()) if c['p']==level)
sextic=list(map(int,sextic))
polynomial=pari(base['field_polynomial'])
def element(s): return pari.Mod(pari(str(s).replace('a','y')),polynomial)
roots=list(map(element,case['scaled_split_roots']))
delta=element(case['twist'])
rho=delta*element(base['jacobian_two_torsion_x'])
Q=pari.Polrev([delta*element(c) for c in base['quartic_coefficients']],'x')
dq=Q.deriv('x');ddq=dq.deriv('x');dddq=ddq.deriv('x')
H=4*Q*ddq-3*dq*dq
T=4*Q*Q*dddq-6*Q*dq*ddq+3*dq**3
assert H.poldegree()<=4 and T.poldegree()<=6
# The covariant identity clears all denominators, including those at a branch.
nx=-3*H-4*rho*Q
assert 81*T*T==nx*(nx-36*Q*roots[1])*(nx-36*Q*roots[2])
raw_points=[list(map(element,r['point'])) for r in gen['records'] if r['kind']=='free_candidate']


def projective_key(point):
    if len(point)==1:
        return None
    return tuple(str(z) for z in point)


def scan_prime(prime,modulus,mode,cosets):
    factors=pari.factormod(polynomial,prime)
    # Ordinary integers are enough for the common rational base parameter.
    allowed=[u for u in range(prime) if pow(sum(c*pow(u,i,prime) for i,c in enumerate(sextic))*pow(twist,-1,prime)%prime,(prime-1)//2,prime) in (0,1)]
    if pow(sextic[-1]*pow(twist,-1,prime)%prime,(prime-1)//2,prime) in (0,1):
        allowed.append(None)
    shared={u:(1<<len(cosets))-1 for u in allowed}
    records=[]
    for i in range(factors.nrows()):
        factor=factors[i,0];assert factors[i,1]==1
        degree=int(factor.poldegree())
        alpha=-factor.polcoef(0)/factor.polcoef(1) if degree==1 else pari.ffgen(factor,'a')
        def specialize(z):return pari.subst(z.lift(),'y',alpha) + 0*alpha
        def down(poly,limit):
            return pari.Polrev([specialize(poly.polcoef(j)) for j in range(limit+1)],'x')
        e1,e2=map(specialize,roots[1:])
        curve=pari.ellinit([0,-e1-e2,0,e1*e2,0],alpha)
        group_order=int(pari.ellcard(curve))
        exponent=int(pari.ellgroup(curve)[0])
        if mode=='order':
            multiplier=group_order//math.gcd(group_order,modulus)
        else:
            odd_part=group_order//(group_order & -group_order)
            two_exponent=exponent & -exponent
            multiplier=odd_part*(two_exponent//math.gcd(two_exponent,modulus))
        assert multiplier*modulus % exponent == 0
        q,h,t=down(Q,4),down(H,4),down(T,6)
        rr=specialize(rho)
        point1,point2=[pari.ellmul(curve,list(map(specialize,point)),multiplier) for point in raw_points]
        infinity=pari('[0]')
        torsion=[pari.ellmul(curve,point,multiplier) for point in (infinity,[0,0],[e1,0],[e2,0])]
        left={a:pari.ellmul(curve,point1,a) for a in {x[0] for x in cosets}}
        right={b:pari.ellmul(curve,point2,b) for b in {x[1] for x in cosets}}
        translated={(b,k):pari.elladd(curve,right[b],torsion[k]) for b,k in {(r[1],r[2]) for r in cosets}}
        index={}
        for j,(a,b,k) in enumerate(cosets):
            key=projective_key(pari.elladd(curve,left[a],translated[b,k]))
            index[key]=index.get(key,0) | (1<<j)
        for u in list(shared):
            if u is None: value,hv,tv=q.polcoef(4),h.polcoef(4),t.polcoef(6)
            else: value,hv,tv=q(u),h(u),t(u)
            mask=0
            if not value:
                mask=index.get(None,0)
            elif value.issquare():
                z=value.sqrt()
                x=(-3*hv/(4*value)-rr)/9
                y=tv/(24*z**3)
                assert pari.ellisoncurve(curve,[x,y])
                image=pari.ellmul(curve,[x,y],multiplier)
                mask=index.get(projective_key(image),0)|index.get(projective_key(pari.ellneg(curve,image)),0)
            shared[u] &= mask
            if not shared[u]:del shared[u]
        records.append(dict(degree=degree,order=group_order,exponent=exponent,multiplier=multiplier))
    permitted=0
    for v in shared.values():permitted|=v
    return [c for i,c in enumerate(cosets) if permitted>>i&1],records


cosets=[(0,0,k) for k in range(4)]
previous_modulus=1
report=[]
for modulus,mode,primes,expected in schedule[level,twist]:
    scale=modulus//previous_modulus
    cosets=[(a+i*previous_modulus,b+j*previous_modulus,k)
            for a,b,k in cosets for i,j in itertools.product(range(scale),repeat=2)]
    previous_modulus=modulus
    assert len(cosets)==len(set(cosets))
    stage=dict(modulus=modulus,mode=mode,initial=len(cosets),primes=[])
    for prime in primes:
        before=len(cosets)
        cosets,components=scan_prime(prime,modulus,mode,cosets)
        stage['primes'].append(dict(prime=prime,before=before,after=len(cosets),components=components))
        print(level,twist,modulus,mode,prime,before,len(cosets),flush=True)
    assert len(cosets)==expected, (level,twist,modulus,expected,len(cosets))
    report.append(stage)
assert not cosets
output.write_text(json.dumps(dict(level=level,twist=twist,remaining=0,stages=report,
                    condition='Assumes the covering exhaustion and independent global Selmer upper bound.'),indent=2)+'\n')
