#!/usr/bin/env python3
"""Separate exact replay of product-field S-unit sieve certificates.

Enumerates binary coefficient vectors instead of affine cosets.  Odd local
Hilbert symbols use the valuation/residue formula.  On an unramified inert
2-adic field with odd polynomial index, a separate characteristic-two trace
formula is used.  The field/unit certification still imports PARI's certified
number-field algorithms; this is not an independent implementation of them.
"""
import argparse, gzip, hashlib, json, math, time, itertools
from fractions import Fraction
from pathlib import Path
import sympy as sy
from cypari2 import Pari

W=Path(__file__).resolve().parent; R=W
ap=argparse.ArgumentParser()
ap.add_argument('--certificates',nargs='*')
ap.add_argument('--output',default='ogg_sunit_six_independent.json')
ap.add_argument('--allow-pari-dyadic',action='store_true')
args=ap.parse_args()
names=args.certificates or [f'etale_sunit_47_{str(d).replace("-","minus")}_Q43.json.gz' for d in (13,-23,29,-31,41,73)]
p=Pari(); p.allocatemem(192000000,768000000,silent=True);p('default(realbitprecision,512)')
x=sy.symbols('x'); cache={}; reports=[]

def rank_mod_two(rows):
    rows=[list(map(lambda z:int(z)%2,row)) for row in rows]
    nr=len(rows); nc=len(rows[0]) if nr else 0; lead=0
    for j in range(nc):
        hit=next((i for i in range(lead,nr) if rows[i][j]),None)
        if hit is None: continue
        rows[lead],rows[hit]=rows[hit],rows[lead]
        for i in range(nr):
            if i!=lead and rows[i][j]:rows[i]=[a^b for a,b in zip(rows[i],rows[lead])]
        lead+=1
    return lead

def bit_rank(rows,n):
    return rank_mod_two([[(r>>j)&1 for j in range(n)] for r in rows])

def parity_image(v,columns):
    z=0
    for j,c in enumerate(columns):
        if (v>>j)&1:z^=c
    return z

def valuation_rational(a,q):
    a=Fraction(a); assert a
    n,d=a.numerator,a.denominator;v=0
    while n%q==0:n//=q;v+=1
    while d%q==0:d//=q;v-=1
    return v,Fraction(n,d)

def residue_rational(a,m):
    a=Fraction(a);return a.numerator*pow(a.denominator,-1,m)%m

def rational_square_local(a,q):
    v,u=valuation_rational(a,q)
    return not(v%2) and (residue_rational(u,8)==1 if q==2 else pow(residue_rational(u,q),(q-1)//2,q)==1)

def norm_mask(v,support):
    v=Fraction(v);out=int(v<0);a=abs(v)
    for j,q in enumerate(support,1):
        k,a=valuation_rational(a,q);out|=(k%2)<<j
    assert a==1
    return out

def mul_poly(a,b,f,mod):
    n=len(f)-1;t=[0]*(2*n-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):t[i+j]=(t[i+j]+u*v)%mod
    for k in range(2*n-2,n-1,-1):
        for j in range(n):t[k-n+j]=(t[k-n+j]-t[k]*f[j])%mod
    return [z%mod for z in t[:n]]

def power_poly(a,k,f,mod):
    y=[1]+[0]*(len(f)-2)
    while k:
        if k&1:y=mul_poly(y,a,f,mod)
        a=mul_poly(a,a,f,mod);k//=2
    return y

def field_data(poly):
    if poly in cache:return cache[poly]
    f=p(poly);B=p.bnfinit(f,1);assert p.bnfcertify(B)==1
    p('VerifyB='+str(B));cn=int(p('VerifyB.no'));sg=list(map(int,p('VerifyB.sign')))
    assert cn==1
    nfdisc=int(p('VerifyB.disc'));degree=int(p.poldegree(f))
    fcoeff=[int(p.polcoef(f,j)) for j in range(degree+1)]
    z={'f':f,'B':B,'degree':degree,'signature':sg,'disc':nfdisc,'fcoeff':fcoeff,'two_cache':{},'odd_cache':{}}
    cache[poly]=z;return z

def features_two(K,g,pr):
    key=str(g)
    if key in K['two_cache']:return K['two_cache'][key]
    deg=K['degree'];assert int(pr[2])==1 and int(pr[3])==deg
    index2=int(p.poldisc(K['f']))//K['disc'];assert index2%2
    v=int(p.nfeltval(K['B'],g,pr));u=g/(p(2)**v)
    coeff=[residue_rational(Fraction(str(p.polcoef(p.lift(u),j))),4) for j in range(deg)]
    w=power_poly(coeff,(1<<deg)-1,K['fcoeff'],4)
    assert all((w[j]-(j==0))%2==0 for j in range(deg))
    a=[((w[j]-(j==0))//2)%2 for j in range(deg)]
    norm=Fraction(str(p.nfeltnorm(K['B'],u)));assert valuation_rational(norm,2)[0]==0
    sign2=int(residue_rational(norm,8) in (3,5))
    z=(v%2,sign2,a);K['two_cache'][key]=z;return z

def trace_two(K,a):
    t=[0]*K['degree'];z=a[:]
    for _ in range(K['degree']):
        t=[u^v for u,v in zip(t,z)];z=mul_poly(z,z,K['fcoeff'],2)
    assert not any(t[1:]);return t[0]

def features_odd(K,g,pr,q):
    key=(str(pr),str(g))
    if key in K['odd_cache']:return K['odd_cache'][key]
    pi=p.nfbasistoalg(K['B'],pr[1]);assert int(p.nfeltval(K['B'],pi,pr))==1
    v=int(p.nfeltval(K['B'],g,pr));u=g/(pi**v)
    mp=p.nfmodprinit(K['B'],pr,'t')
    r=p.nfmodpr(K['B'],u,mp);assert r!=0
    char=r**((q**int(pr[3])-1)//2);assert char in (p(1),p(-1))
    z=(v%2,int(char==p(-1)));K['odd_cache'][key]=z;return z

def hilbert_bit(K,g,h,pr,q):
    if q==2:
        if int(pr[2])!=1 or int(pr[3])!=K['degree']:
            assert args.allow_pari_dyadic, 'Ramified/split dyadic field requires separate norm-form verification or explicit imported-Hilbert scope'
            return int(p.nfhilbert(K['B'],g,h,pr)==-1)
        a,ng,u=features_two(K,g,pr);b,nh,v=features_two(K,h,pr)
        return (a*nh)^(b*ng)^trace_two(K,mul_poly(u,v,K['fcoeff'],2))
    a,u=features_odd(K,g,pr,q);b,v=features_odd(K,h,pr,q)
    return (((q**int(pr[3])-1)//2%2)*a*b)^(u*b)^(v*a)

def solve_binary(columns,target,n):
    """RREF of equations, independently constructed from output-bit rows."""
    rows=[]
    for i in range(max([target.bit_length()]+[c.bit_length() for c in columns])):
        row=sum(((c>>i)&1)<<j for j,c in enumerate(columns))
        rows.append([row,(target>>i)&1])
    pivots=[];k=0
    for j in range(n):
        hit=next((i for i in range(k,len(rows)) if (rows[i][0]>>j)&1),None)
        if hit is None:continue
        rows[k],rows[hit]=rows[hit],rows[k]
        for i in range(len(rows)):
            if i!=k and (rows[i][0]>>j)&1:
                rows[i][0]^=rows[k][0];rows[i][1]^=rows[k][1]
        pivots.append(j);k+=1
    if any(a==0 and b for a,b in rows):return None
    origin=sum(rows[i][1]<<j for i,j in enumerate(pivots));kernel=[]
    for j in range(n):
        if j in pivots:continue
        b=1<<j
        for i,pivot in enumerate(pivots):b|=((rows[i][0]>>j)&1)<<pivot
        kernel.append(b)
    assert parity_image(origin,columns)==target
    assert all(parity_image(b,columns)==0 for b in kernel)
    assert len(kernel)+len(pivots)==n
    return origin,kernel

def eval_int_poly(coeff,t):
    z=0
    for c in reversed(coeff):z=z*t+c
    return z

for name in names:
    start=time.monotonic();src=R/name;raw=src.read_bytes();r=json.loads(gzip.decompress(raw))
    D=r['D'];N=r['number_of_generators'];assert N<=48
    assert all(e==1 for e in sy.factorint(abs(D)).values())
    F=sy.sympify(r['full_polynomial'].replace('^','**'));disc=int(sy.discriminant(F,x))
    assert disc==int(r['full_discriminant'])
    support=sorted({2}|set(map(int,sy.factorint(abs(D*disc)))))
    assert support==r['support']
    curve=next(z for z in json.loads((R/'cover_equations.json').read_text()) if z['p']==r['level'])
    assert sy.expand(F-sum(int(c)*x**i for i,c in enumerate(curve['F_coefficients'])))==0
    fields=[];basis=[None]*N;norms=[None]*N;fieldchecks=[];product=sy.Integer(1)
    for i,fr in enumerate(r['fields']):
        K=field_data(fr['polynomial']);fields.append(K);f=sy.sympify(fr['polynomial'].replace('^','**'));product*=f
        assert K['disc']==int(fr['discriminant']) and str(p(K['signature']))==fr['signature']
        gens=[p.Mod(p(g),K['f']) for g in fr['unit_generators']]
        primes=[pr for q in support for pr in p.idealprimedec(K['B'],q)]
        rank_units=sum(K['signature'])-1;nu=rank_units+1
        assert len(gens)==nu+len(primes)
        vals=[[int(p.nfeltval(K['B'],g,pr)) for g in gens] for pr in primes]
        assert all(all(v==0 for v in row[:nu]) for row in vals)
        assert abs(int(sy.Matrix([row[nu:] for row in vals]).det()))==1
        uc=[]
        for g in gens[:nu]:
            c=list(map(int,p.bnfisunit(K['B'],g)));assert len(c)==nu;uc.append(c)
        assert rank_mod_two(uc)==nu
        for j,g,gs in zip(fr['global_generator_indices'],gens,fr['unit_generators']):
            basis[j]=(i,g)
            gp=sy.Poly(sy.sympify(gs.replace('^','**')),x)
            for coefficient in gp.all_coeffs():
                assert set(map(int,sy.factorint(int(coefficient.q))))<=set(support)
            v=sy.resultant(f,gp.as_expr(),x);assert v.q==1
            norms[j]=int(v);assert norms[j]==int(p.nfeltnorm(K['B'],g))
            norm_mask(norms[j],support)
        fieldchecks.append(dict(component=i,degree=K['degree'],class_number_certified=1,
            S_valuation_determinant=abs(int(sy.Matrix([row[nu:] for row in vals]).det())),unit_squareclass_rank=nu))
    assert sy.expand(product-F)==0 and norms==r['norms'] and all(z is not None for z in basis)
    nc=[norm_mask(z,support) for z in norms];nt=norm_mask(D,support)
    assert nc==r['norm_columns'] and nt==r['norm_target']
    # Reconstruct the leading norm and twist-prime systems by independent
    # row reduction, enumerating every solution only after all these conditions.
    combined=nc[:];width=len(support)+1;targets=[nt];spaces=[]
    initial=solve_binary(combined,nt,N);assert initial is not None
    counts=[dict(stage='norm',actual_candidates=1<<len(initial[1]))]
    leading=[]
    for check in r['local_checks']:
        if check['kind']!='twist-prime-valuations':break
        q=check['q'];assert D%q==0 and disc%q!=0 and q!=2
        primes=[(i,pr) for i,K in enumerate(fields) for pr in p.idealprimedec(K['B'],q)]
        cols=[sum((int(p.nfeltval(fields[i]['B'],g,pr))%2)<<j for j,(k,pr) in enumerate(primes) if i==k) for i,g in basis]
        ram=[(i,int(pr[3]),int(pr[2])) for i,pr in primes]
        assert [list(a) for a in ram]==check['residue_ramification']
        allowed=sorted(1<<j for j,(i,pr) in enumerate(primes) if int(pr[2])==int(pr[3])==1)
        assert allowed==check['allowed'] and cols==check['columns']
        combined=[a|(b<<width) for a,b in zip(combined,cols)]
        targets=[a|(b<<width) for a in targets for b in allowed];width+=len(primes)
        spaces=[z for t in targets if (z:=solve_binary(combined,t,N)) is not None]
        total=sum(1<<len(z[1]) for z in spaces)
        assert total<=check['after_upper']
        counts.append(dict(stage=check['kind'],q=q,actual_candidates=total,reported_upper=check['after_upper']))
        leading.append(check)
    if not leading:spaces=[initial]
    candidates=[]
    for origin,kernel in spaces:
        assert len(kernel)<=24, ('Enumeration too large',len(kernel))
        vs=[origin]
        for b in kernel:vs += [v^b for v in vs]
        candidates.extend(vs)
    assert len(candidates)==len(set(candidates))
    local_verified=[]
    for check in r['local_checks'][len(leading):]:
        q=check['q'];kind=check['kind'];before=len(candidates)
        if kind=='twist-prime-valuations':
            assert D%q==0 and disc%q!=0 and q!=2
            primes=[(i,pr) for i,K in enumerate(fields) for pr in p.idealprimedec(K['B'],q)]
            cols=[sum((int(p.nfeltval(fields[i]['B'],g,pr))%2)<<j for j,(k,pr) in enumerate(primes) if i==k) for i,g in basis]
            ram=[(i,int(pr[3]),int(pr[2])) for i,pr in primes]
            assert [list(a) for a in ram]==check['residue_ramification']
            allowed={1<<j for j,(i,pr) in enumerate(primes) if int(pr[2])==int(pr[3])==1}
            groups={(1<<len(primes))-1:allowed}
            assert sorted(allowed)==check['allowed']
        elif kind=='bad-prime-projective-cells':
            local=[];idx=0
            for i,K in enumerate(fields):
                for pr in p.idealprimedec(K['B'],q):
                    given=check['local_fields'][idx];idx+=1
                    assert given['component']==i and given['e']==int(pr[2]) and given['f']==int(pr[3])
                    tests=[p.Mod(p(t),K['f']) for t in given['tests']]
                    dim=len(tests);assert dim==(int(pr[2])*int(pr[3])+2 if q==2 else 2)
                    gram=[[hilbert_bit(K,g,h,pr,q) for h in tests] for g in tests]
                    assert rank_mod_two(gram)==dim
                    local.append((i,pr,tests,given['character_offset']))
            def image(gs,active=None):
                b=0
                for j,(i,pr,ts,off) in enumerate(local):
                    if active is not None and not active[j]:continue
                    for k,h in enumerate(ts):b|=hilbert_bit(fields[i],gs[i],h,pr,q)<<(off+k)
                return b
            ones=[p.Mod(1,K['f']) for K in fields];cols=[]
            for i,g in basis:
                gs=ones[:];gs[i]=g;cols.append(image(gs))
            units=check['same_rational_unit_representatives']
            assert units==([1,3,5,7] if q==2 else [1,next(v for v in range(2,q) if pow(v,(q-1)//2,q)==q-1)])
            ui=[image([p.Mod(u,K['f']) for K in fields]) for u in units]
            assert ui==check['unit_images']
            depth=check['depth'];mod=q**depth
            expected={('finite',t) for t in range(mod)}|{('infinity',t) for t in range(0,mod,q)}
            assert len(check['cells'])==len(expected)
            groups={};unstable=0;excluded=0;seen=set();fcoef=list(map(int,curve['F_coefficients']))
            for chart,t,storedvals,allstable,storedim,storednorm in check['cells']:
                assert (chart,t) in expected and (chart,t) not in seen;seen.add((chart,t))
                gs=[p(t)-p.Mod(p('x'),K['f']) if chart=='finite' else 1-p(t)*p.Mod(p('x'),K['f']) for K in fields]
                vals=[int(p.nfeltval(fields[i]['B'],gs[i],pr)) for i,pr,ts,off in local]
                assert vals==storedvals
                active=[int(pr[2])*depth>v+(2*int(pr[2]) if q==2 else 0) for (i,pr,ts,off),v in zip(local,vals)]
                assert all(active)==allstable
                norm=eval_int_poly(fcoef if chart=='finite' else fcoef[::-1],t)
                assert norm==storednorm and norm!=0
                if all(active) and not rational_square_local(Fraction(norm,D),q):
                    assert storedim is None;excluded+=1;continue
                im=image(gs,active);assert im==storedim
                mask=sum(((1<<len(ts))-1)<<off for (i,pr,ts,off),ok in zip(local,active) if ok)
                groups.setdefault(mask,set()).update((im^u)&mask for u in ui)
                unstable+=not all(active)
            assert seen==expected and unstable==check['unresolved_cells_retained'] and excluded==check['excluded_stable_norm_cells']
            assert groups=={a['mask']:set(a['allowed']) for a in check['groups']}
            local_verified.append(dict(q=q,cells=len(seen),unstable_retained=unstable,stable_norm_exclusions=excluded,
                hilbert_algorithm='PARI local Hilbert symbols at the split and ramified dyadic places, with separate full cell reconstruction' if q==2 else 'Independent odd residue-character formula'))
        elif kind=='good-prime-residue':
            assert q not in support and disc%q
            factors=check['factors'];factorpolys=[];degrees=[];products=[sy.Integer(1) for K in fields]
            for fr in factors:
                i=fr['component'];cs=fr['coefficients'];assert cs[-1]==1
                fp=sy.Poly(sum(int(a)*x**j for j,a in enumerate(cs)),x,modulus=q)
                assert fp.is_irreducible
                factorpolys.append(fp);degrees.append(fp.degree());products[i]*=fp.as_expr()
            for i,K in enumerate(fields):
                assert sy.Poly(products[i]-sy.sympify(str(K['f']).replace('^','**')),x,modulus=q).is_zero
            def factor_image(polys):
                out=0
                for j,(fr,fp) in enumerate(zip(factors,factorpolys)):
                    gp=sy.Poly(polys[fr['component']],x)
                    cs=[residue_rational(Fraction(a),q) for a in gp.all_coeffs()]
                    gpmod=sy.Poly.from_list(cs,x,modulus=q)
                    # Compute a determinant in F_q[x]/(fp), avoiding a
                    # resultant routine that interchanges odd degrees without sign.
                    d=fp.degree();fc=[int(fp.nth(k))%q for k in range(d+1)]
                    gc=[int(gpmod.nth(k))%q for k in range(gpmod.degree()+1)]
                    matrix=[]
                    for k in range(d):
                        z=[0]*k+gc[:]
                        z += [0]*max(0,d-len(z))
                        for power_index in range(len(z)-1,d-1,-1):
                            for h in range(d):z[power_index-d+h]=(z[power_index-d+h]-z[power_index]*fc[h])%q
                        matrix.append(z[:d])
                    norm=int(sy.Matrix(matrix).det())%q
                    assert norm
                    out|=int(pow(norm,(q-1)//2,q)==q-1)<<j
                return out
            cols=[]
            for i,g in basis:
                gs=[sy.Integer(1) for K in fields];gs[i]=sy.sympify(str(p.lift(g)).replace('^','**'))
                cols.append(factor_image(gs))
            mask=(1<<len(factors))-1;assert mask==check['mask']
            oddmask=sum((d%2)<<j for j,d in enumerate(degrees))
            wanted=int(pow(D%q,(q-1)//2,q)==q-1);allowed=set()
            for t in range(q):
                vals=[int(fp.eval(t))%q for fp in factorpolys]
                zeros=[j for j,a in enumerate(vals) if not a]
                assert len(zeros)<=1
                im=sum(int(a and pow(a,(q-1)//2,q)==q-1)<<j for j,a in enumerate(vals))
                if zeros:
                    j=zeros[0];assert degrees[j]==1
                    if (im.bit_count()%2)!=wanted:im|=1<<j
                elif (im.bit_count()%2)!=wanted:continue
                allowed.update((im,im^oddmask))
            if not wanted:allowed.update((0,oddmask))
            assert allowed==set(check['allowed'])
            groups={mask:allowed}
        else:
            raise NotImplementedError(kind)
        assert cols==check['columns'], (name,kind,q,cols,check['columns'])
        candidates=[v for v in candidates if any((parity_image(v,cols)&m) in a for m,a in groups.items())]
        assert len(candidates)<=check['after_upper'] and before<=check['before']
        counts.append(dict(stage=kind,q=q,actual_candidates=len(candidates),reported_upper=check['after_upper']))
    assert bool(candidates)!=r['empty_necessary_set']
    assert len(candidates)<=r['squareclass_count_upper']
    result=dict(level=r['level'],D=D,certificate=name,certificate_sha256=hashlib.sha256(raw).hexdigest(),
        field_completeness=fieldchecks,counts=counts,local_checks=local_verified,remaining=len(candidates),empty_necessary_set=not candidates,passed=True,
        seconds=time.monotonic()-start)
    reports.append(result);print(json.dumps(result),flush=True)
out=dict(results=reports,all_passed=all(a['passed'] for a in reports),
    scope='Separate binary row reduction and complete solution enumeration, exact resultant norms, field/unit completeness checks, and the odd local Hilbert formula from residue characters, and independently recomputed projective cells. PARI certified BNF, ideal valuations, residue-field reduction and the split/ramified dyadic Hilbert symbols remain imported dependencies.',
    program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(W/args.output).write_text(json.dumps(out,indent=2)+'\n')
