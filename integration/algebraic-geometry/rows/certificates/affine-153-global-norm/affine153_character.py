"""Decide full affine membership at lambda=153 from its two rational cube-root coordinates.
Example: python affine153_character.py 97/43 7/43
The original input is (153*c^3,-152*e^3). The rational representatives c,e can be taken modulo cubes.
"""
import argparse
from fractions import Fraction
import json
import sys

D=23256
B=16*D**2
TARGETS=((-608,-91808),(612,94248),(93024,-28372320)) # K0,K1,Kinf

def valuations(x):
    out={}
    for sign,n in ((1,abs(x.numerator)),(-1,x.denominator)):
        d=2
        while d*d<=n:
            count=0
            while n%d==0:
                n//=d;count+=1
            if count:out[d]=sign*count
            d=3 if d==2 else d+2
        if n>1:out[n]=sign
    return out

def chi9(unit):
    u=unit%9
    return next(i for i in range(3) if u in (2**i,9-2**i))

def strip(f):
    while f and f[-1]==0:f.pop()
    return f

def remainder(a,b,p):
    a=strip([v%p for v in a]);b=strip([v%p for v in b])
    while len(a)>=len(b):
        factor=a[-1]*pow(b[-1],-1,p)%p
        shift=len(a)-len(b)
        for j,v in enumerate(b):a[shift+j]=(a[shift+j]-factor*v)%p
        strip(a)
    return a

def product_mod(a,b,f,p):
    if not a or not b:return []
    u=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):u[i+j]+=x*y
    return remainder(u,f,p)

def has_root(f,p):
    x=[0,1];power=x;value=[1];n=p
    while n:
        if n%2:value=product_mod(value,power,f,p)
        power=product_mod(power,power,f,p);n//=2
    value+= [0]*(2-len(value));value[1]=(value[1]-1)%p
    a,b=f,strip(value)
    while b:a,b=b,remainder(a,b,p)
    return len(a)>1

def residue_thirds(p):
    if p==2:return [False,True,False]
    if p in (3,17,19):raise ValueError('bad reduction')
    eligible=[]
    for s,y in TARGETS:
        if y%p==0:
            eligible.append(True) # 2-torsion equals its triple
        else:
            f=[64*B**3,0,-144*s*B*B,48*B*B,0,-72*s*B,-96*B,0,-9*s,1]
            eligible.append(has_root(f,p))
    return eligible

def test(c,e):
    c,e=Fraction(c),Fraction(e)
    if not c or not e:raise ValueError('both cube-root coordinates must be nonzero')
    vx,vy=valuations(c),valuations(e)
    n19=vx.get(19,0)
    cunit=c/Fraction(19)**n19
    unit19=cunit.numerator*pow(cunit.denominator,-1,19)%19
    good=[];total=0;ok=pow(unit19,6,19)==1
    for p in sorted((set(vx)|set(vy))-{3,17,19}):
        x,y=vx.get(p,0),vy.get(p,0)
        allowed=residue_thirds(p)
        ts=[t for t in range(3) if all(a or k%3==0 for a,k in zip(allowed,(x+t,y+t,t)))]
        ok=ok and bool(ts)
        term=0 if allowed[2] else y*chi9(p)%3
        total+=term
        good.append(dict(prime=p,v_c=x,v_e=y,rational_thirds=allowed,local_denominator_valuations_mod_three=ts,character_term=term))
    return dict(c=str(c),e=str(e),unit_c_mod_19=unit19,local_at_3_and_17=True,
                local_at_19=pow(unit19,6,19)==1,good_prime_tests=good,
                locally_soluble=ok,global_obstruction=total%3 if ok else None,
                in_full_affine_image=bool(ok and total%3==0))

def rational_cube_root(q):
    q=Fraction(q)
    if not q:return None
    out=[]
    for k in (abs(q.numerator),q.denominator):
        lo,hi=0,1 << ((k.bit_length()+2)//3)
        while lo+1<hi:
            m=(lo+hi)//2
            if m**3<=k:lo=m
            else:hi=m
        a=hi if hi**3==k else lo
        if a**3!=k:return None
        out.append(a)
    return Fraction(out[0] if q>0 else -out[0],out[1])

def affine_test(a,b):
    c,e=rational_cube_root(Fraction(a)/153),rational_cube_root(Fraction(b)/-152)
    if c is None or e is None:
        return dict(first_cube_conditions=False,in_full_affine_image=False)
    return dict(first_cube_conditions=True,**test(c,e))

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('first');ap.add_argument('second')
    ap.add_argument('--affine-input',action='store_true',help='supply a,b in the original coordinates instead of the normalized cube roots')
    # argparse otherwise interprets a negative fraction such as -52136/79507 as an option.
    argv = sys.argv[1:]
    if '-h' in argv or '--help' in argv:
        ap.print_help()
        sys.exit(0)
    flagged = '--affine-input' in argv
    values = [x for x in argv if x not in ('--affine-input', '--')]
    args = ap.parse_args((['--affine-input'] if flagged else []) + ['--'] + values)
    run=affine_test if args.affine_input else test
    print(json.dumps(run(args.first,args.second),indent=2))
