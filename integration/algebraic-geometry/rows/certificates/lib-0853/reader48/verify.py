#!/usr/bin/env python3
"""Exact finite Lie calculation. Only Python's standard library is used.

Usage: python verify_finite_normalizers.py INPUT.json OUTPUT.json
All ranks are computed over Q, without consulting the expected dimensions.
Expected data are checked only after constructing the relevant spaces.
"""
import sys, json, itertools, math, hashlib, time
from fractions import Fraction as Q
from functools import lru_cache
from collections import defaultdict

def add(*terms):
    out={}
    for c,p in terms:
        if not c: continue
        for w,a in p.items():
            v=out.get(w,0)+c*a
            if v: out[w]=v
            elif w in out: del out[w]
    return out

def mul(p,q):
    out={}
    for u,a in p.items():
        for v,b in q.items():
            w=u+v; out[w]=out.get(w,0)+a*b
    return {w:a for w,a in out.items() if a}

def br(p,q): return add((1,mul(p,q)),(-1,mul(q,p)))
def letter(x): return {x:1}
def is_lyndon(w): return bool(w) and all(w<w[i:] for i in range(1,len(w)))

@lru_cache(None)
def words(alpha,n):
    return tuple(w for t in itertools.product(alpha,repeat=n)
                 if is_lyndon(w:=''.join(t)))

@lru_cache(None)
def std(w):
    if len(w)==1:return {w:1}
    assert is_lyndon(w)
    i=next(i for i in range(1,len(w)) if is_lyndon(w[i:]))
    return br(std(w[:i]),std(w[i:]))

def coords(p):
    p=p.copy(); out={}
    while p:
        w=min(p); a=p[w]
        assert is_lyndon(w), ('non-Lie remainder',w,a)
        out[w]=a
        for v,b in std(w).items():
            z=p.get(v,0)-a*b
            if z:p[v]=z
            elif v in p:del p[v]
    return out

def poly(c):
    return add(*((a,std(w)) for w,a in c.items()))

def derive(D,p):
    out={}
    for w,c in p.items():
        for i,x in enumerate(w):
            for v,a in D.get(x,{}).items():
                z=w[:i]+v+w[i+1:]
                out[z]=out.get(z,0)+c*a
    return {w:a for w,a in out.items() if a}

def db(D,E):
    return {x:add((1,derive(D,E[x])),(-1,derive(E,D[x]))) for x in D}

def dadd(terms,alpha):
    return {x:add(*((a,D[x]) for a,D in terms)) for x in alpha}

def dc(D):
    return {x+':'+w:a for x,p in D.items() for w,a in coords(p).items()}

def dfrom(v,alpha):
    return {x:poly({k[2:]:a for k,a in v.items() if k[:2]==x+':'}) for x in alpha}

def zeroD(D):return all(not p for p in D.values())
def weightword(w):return w.count('a')-w.count('b')
def weightD(D):
    s={weightword(w)-(1 if x=='a' else -1) for x,p in D.items() for w in p}
    assert len(s)==1, ('not homogeneous weight',s)
    return next(iter(s))

def rational(x):
    x=Q(x)
    return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'

def serial(v):return {str(k):rational(a) for k,a in sorted(v.items()) if a}
def dserial(D):return {x:serial(coords(p)) for x,p in D.items()}

class Span:
    """Column elimination with exact rational reductions and optional relations.

    Insertion-ordered pivots need not be lexicographically increasing. Each new
    row vanishes at all earlier pivot coordinates. Their selected minor is
    triangular after the recorded column operations, with pivots on diagonal.
    """
    def __init__(self):self.rows=[];self.selected=[];self.pivots=[];self.relations=[]
    def reduce(self,v):
        v=v.copy()
        for p,row,_ in self.rows:
            c=v.get(p,0)
            if c:v=add((1,v),(-c,row))
        return v
    def insert(self,v,index=None,track=False):
        if index is None:index=len(self.selected)
        v=v.copy(); comb={index:Q(1)} if track else {}
        for p,row,rc in self.rows:
            c=v.get(p,0)
            if c:
                v=add((1,v),(-c,row))
                if track:comb=add((1,comb),(-c,rc))
        if not v:
            if track:self.relations.append(comb)
            return False
        p=min(v); z=Q(v[p]); v={k:Q(a)/z for k,a in v.items()}
        if track:comb={k:Q(a)/z for k,a in comb.items()}
        self.rows.append((p,v,comb));self.selected.append(index);self.pivots.append(z)
        return True
    def rank(self):return len(self.rows)
    def certificate(self):
        c={'rank':self.rank(),'selected_columns':list(self.selected),
                'pivot_rows':[p for p,_,_ in self.rows],
                'pivot_values':[rational(a) for a in self.pivots],
                'minor_determinant':rational(math.prod(self.pivots))}
        if self.relations:c['kernel_relations']=[serial(r) for r in self.relations]
        return c
    def functional(self,k):
        """Coordinate k after reduction, as a functional of the original input."""
        lam={k:Q(1)}
        for p,row,_ in reversed(self.rows):
            c=sum(a*lam.get(v,0) for v,a in row.items())
            if c:lam=add((1,lam),(-c,{p:1}))
        den=math.lcm(*(a.denominator for a in lam.values()))
        vals={k:int(a*den) for k,a in lam.items()}
        g=math.gcd(*vals.values())
        vals={k:a//g for k,a in vals.items()}
        if vals[min(vals)]<0:vals={k:-a for k,a in vals.items()}
        for _,row,_ in self.rows:assert sum(a*row.get(v,0) for v,a in vals.items())==0
        return vals

def kernel(columns):
    s=Span()
    for i,c in enumerate(columns):s.insert(c,i,True)
    return s.relations,s

def combine(rel,objects,alpha):return dadd([(c,objects[i]) for i,c in rel.items()],alpha)
def check(got,expected,label):assert got==expected,(label,got,expected)

def normalize_vector(v):
    if not v:return v
    den=math.lcm(*(Q(a).denominator for a in v.values()))
    vv={k:int(a*den) for k,a in v.items()};g=math.gcd(*vv.values())
    vv={k:a//g for k,a in vv.items()}
    if vv[min(vv)]<0:vv={k:-a for k,a in vv.items()}
    return vv

def primitiveD(D):return dfrom(normalize_vector(dc(D)),''.join(D))

def eval_lyndon(w,gens):
    if len(w)==1:return gens[w]
    i=next(i for i in range(1,len(w)) if is_lyndon(w[i:]))
    return db(eval_lyndon(w[:i],gens),eval_lyndon(w[i:],gens))

def boundary_spherical_basis(n,alpha):
    basis=[(x,w) for x in alpha for w in words(alpha,n)]
    columns=[coords(br(std(w),letter(x))) for x,w in basis]
    rels,sp=kernel(columns)
    Ds=[];conjs=[]
    for r in rels:
        cc={x:{} for x in alpha}
        for i,a in r.items():
            x,w=basis[i];cc[x]=add((1,cc[x]),(a,std(w)))
        D={x:br(cc[x],letter(x)) for x in alpha}
        assert not add(*((1,p) for p in D.values()))
        Ds.append(D);conjs.append(cc)
    return Ds,conjs,sp

def spherical(inp):
    alpha=inp['alphabet'];maxn=inp['maximum_degree']
    assert alpha=='xyz' and maxn==6
    assert inp['u_conjugators']==['y','x','0']
    assert inp['v_conjugators']==['z','0','x'] and inp['filling_kills']=='x'
    u={'x':br(letter('y'),letter('x')),'y':br(letter('x'),letter('y')),'z':{}}
    v={'x':br(letter('z'),letter('x')),'y':{},'z':br(letter('x'),letter('z'))}
    s={1:[u,v]};conjs={1:[{'x':letter('y'),'y':letter('x'),'z':{}},{'x':letter('z'),'y':{},'z':letter('x')}]}
    ambientcert={}
    for n in range(2,maxn+1):
        s[n],conjs[n],sp=boundary_spherical_basis(n,alpha)
        ambientcert[str(n)]=sp.certificate()
    p={};ps={};pointcert={}
    for n in range(1,maxn+2):
        p[n]=[eval_lyndon(w,{'u':u,'v':v}) for w in words('uv',n)]
        ps[n]=Span()
        for i,D in enumerate(p[n]):assert ps[n].insert(dc(D),i)
        pointcert[str(n)]=ps[n].certificate()
    rows=[];normalcert={};drop={};ks={};kbase={};kgens={};idealcert={};fillcert={}
    for n in range(1,maxn+1):
        columns=[];onlyu=[]
        for D in s[n]:
            r1=ps[n+1].reduce(dc(db(D,u)));r2=ps[n+1].reduce(dc(db(D,v)))
            onlyu.append(r1)
            columns.append({**{'u/'+k:a for k,a in r1.items()},**{'v/'+k:a for k,a in r2.items()}})
        normalrels,sp=kernel(columns)
        normalcert[str(n)]=sp.certificate()
        su=Span()
        for i,c in enumerate(onlyu):su.insert(c,i)
        drop[str(n)]=len(s[n])-su.rank()
        if n==1:kbase[n]=s[n]
        else:
            fc=[]
            for D in s[n]:
                FD={x:{w:a for w,a in D[x].items() if 'x' not in w} for x in 'yz'}
                fc.append(dc(FD))
            rel,fs=kernel(fc);fillcert[str(n)]=fs.certificate()
            kbase[n]=[combine(r,s[n],alpha) for r in rel]
        ks[n]=Span()
        for i,D in enumerate(kbase[n]):assert ks[n].insert(dc(D),i)
        rows.append({'degree':n,'ambient':len(s[n]),'point_pushing':len(p[n]),
                     'normalizer':len(normalrels),'quotient':len(normalrels)-len(p[n]),
                     'filling_kernel':len(kbase[n])})
        print('spherical normalizer',rows[-1],flush=True)
    for n in range(1,maxn+1):
        isp=Span();defs=[];raw=[]
        for i in range(1,n):
            for ai,A in enumerate(s[i]):
                for bi,B in enumerate(kbase[n-i]):
                    D=db(A,B);c=dc(D)
                    assert not ks[n].reduce(c)
                    defs.append([i,ai,n-i,bi]);raw.append(c);isp.insert(c,len(defs)-1,True)
        cert=isp.certificate();cert['column_definitions']=defs
        complement=[]
        for j,D in enumerate(kbase[n]):
            if isp.insert(dc(D),len(defs)+j):complement.append((j,primitiveD(D)))
        assert isp.rank()==len(kbase[n])
        kgens[str(n)]=[{'kernel_basis_index':j,'derivation_Lyndon_coordinates':dserial(D)} for j,D in complement]
        rows[n-1]['ideal_bracket_rank']=cert['rank']
        rows[n-1]['minimal_ideal_generators']=len(complement)
        idealcert[str(n)]=cert
        print('spherical ideal',n,len(complement),flush=True)
    check([r['ambient'] for r in rows],inp['expected_ambient'],'spherical ambient')
    check([r['point_pushing'] for r in rows],inp['expected_point_pushing'],'point pushing')
    check([r['normalizer'] for r in rows],inp['expected_normalizer'],'spherical normalizer')
    check([r['filling_kernel'] for r in rows],inp['expected_filling_kernel'],'filling kernel')
    check([r['minimal_ideal_generators'] for r in rows],inp['expected_ideal_generators'],'ideal generators')
    assert any(drop[str(n)]>rows[n-1]['normalizer'] for n in range(1,maxn+1))
    return {'table':rows,'ambient_boundary_certificates':ambientcert,'point_pushing_certificates':pointcert,
            'normalizer_certificates':normalcert,'filling_certificates':fillcert,
            'ideal_certificates':idealcert,'minimal_ideal_representatives':kgens,
            'adverse_drop_v_condition_dimensions':drop}

def mobius(n):
    z=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;z=-z
            if n%p==0:return 0
        while n%p==0:n//=p
        p+=1
    return -z if n>1 else z
def witt(r,n):return sum(mobius(d)*r**(n//d) for d in range(1,n+1) if n%d==0)//n

def epsilon(k):
    Bs=[letter('b')]
    for j in range(1,k+1):Bs.append(br(letter('a'),Bs[-1]))
    a=add((-1,Bs[k]));b=br(Bs[k-1],Bs[0])
    for j in range(1,k-1):
        h=k-1-j
        if j>h>0:b=add((1,b),(-(-1)**j,br(Bs[j],Bs[h])))
    return {'a':a,'b':b}

def elliptic_weight0(n):
    domain=[];columns=[]
    for x in 'ab':
        wt=1 if x=='a' else -1
        for w in words('ab',n+1):
            if weightword(w)!=wt:continue
            domain.append((x,w))
            c=br(std(w),letter('b')) if x=='a' else br(letter('a'),std(w))
            columns.append(coords(c))
    rel,sp=kernel(columns);Ds=[]
    for r in rel:
        D={'a':{},'b':{}}
        for i,c in r.items():
            x,w=domain[i];D[x]=add((1,D[x]),(c,std(w)))
        Ds.append(D)
    return Ds,sp,domain

def elliptic(inp):
    assert inp['alphabet']=='ab' and inp['maximum_geometric_degree']==14
    assert inp['maximum_ambient_degree']==12 and inp['epsilon_even_k_at_least']==4
    assert inp['E']=={'a':'0','b':'a'} and inp['F']=={'a':'b','b':'0'} and inp['H']=={'a':'a','b':'-b'}
    assert inp['epsilon_a']=='-ad_a^k(b)'
    assert inp['epsilon_b']=='[ad_a^(k-1)(b),b]-sum_{j+h=k-1,j>h>0}(-1)^j[ad_a^j(b),ad_a^h(b)]'
    E={'a':{},'b':letter('a')};F={'a':letter('b'),'b':{}}
    H={'a':letter('a'),'b':{'b':-1}};omega=br(letter('a'),letter('b'))
    u={};usp={};ubasis={};rawdefs={};ucert={};rawcols={}
    for n in range(4,15,2):
        print('starting geometric',n,flush=True)
        raw=[];defs=[];eps=epsilon(n)
        assert not derive(eps,omega)
        assert zeroD(db(E,eps))
        assert zeroD(dadd([(1,db(H,eps)),(-(n-2),eps)],'ab'))
        D=eps
        for j in range(n-1):
            assert not zeroD(D)
            raw.append(D);defs.append(['epsilon',n,j]);D=db(F,D)
        assert zeroD(D)
        for i in range(4,n-3,2):
            j=n-i
            if i>j:continue
            for ai,A in enumerate(u[i]):
                for bi,B in enumerate(u[j]):
                    if i==j and ai>=bi:continue
                    raw.append(db(A,B));defs.append(['bracket',i,ai,j,bi])
        usp[n]={};u[n]=[];rawcols[n]=[]
        cert={};weight_raw=defaultdict(list)
        for i,D in enumerate(raw):
            if zeroD(D):rawcols[n].append({});continue
            wt=weightD(D);c=dc(D);rawcols[n].append(c)
            sp=usp[n].setdefault(wt,Span())
            weight_raw[wt].append(i)
            if sp.insert(c,i,True):u[n].append(D)
        for wt,sp in sorted(usp[n].items()):
            c=sp.certificate();c['raw_column_indices']=weight_raw[wt];cert[str(wt)]=c
        ubasis[n]={wt:[D for D in u[n] if weightD(D)==wt] for wt in usp[n]}
        rawdefs[str(n)]=defs;ucert[str(n)]=cert
        print('geometric',n,'raw',len(raw),'rank',len(u[n]),'weights',{w:sp.rank() for w,sp in sorted(usp[n].items())},flush=True)
    ambient=[2*witt(2,n+1)-witt(2,n+2)-(1 if n==2 else 0) for n in range(1,13)]
    gdims=[len(u.get(n,[])) for n in range(1,15)]
    check(ambient,inp['expected_ambient'],'elliptic ambient')
    check(gdims,inp['expected_geometric'],'geometric dimensions')
    invariants={};invbasis={};invdata={};quotientdims=[]
    for n in range(4,13,2):
        basis,bs,domain=elliptic_weight0(n)
        reduced=[];unreduced=[]
        for D in basis:
            ep=dc(db(E,D));fm=dc(db(F,D))
            unreduced.append({**{'E/'+k:a for k,a in ep.items()},**{'F/'+k:a for k,a in fm.items()}})
            if 2 in usp[n]:ep=usp[n][2].reduce(ep)
            if -2 in usp[n]:fm=usp[n][-2].reduce(fm)
            reduced.append({**{'E/'+k:a for k,a in ep.items()},**{'F/'+k:a for k,a in fm.items()}})
        rr,rsp=kernel(reduced);ir,isp=kernel(unreduced)
        invbasis[n]=[primitiveD(combine(r,basis,'ab')) for r in ir]
        invspan=Span()
        for i,D in enumerate(ubasis[n].get(0,[])+invbasis[n]):assert invspan.insert(dc(D),i)
        check(invspan.rank(),len(rr),'explicit invariant splitting')
        qdim=len(rr)-len(ubasis[n].get(0,[]));quotientdims.append(qdim)
        invdata[str(n)]={'ambient_weight0_dimension':len(basis),'geometric_weight0_dimension':len(ubasis[n].get(0,[])),
                       'quotient_invariant_dimension':qdim,'raw_invariant_dimension':len(ir),
                       'boundary_domain':[[x,w] for x,w in domain],
                       'boundary_certificate':bs.certificate(),
                       'quotient_invariant_constraint_certificate':rsp.certificate(),
                       'raw_invariant_constraint_certificate':isp.certificate(),
                       'explicit_splitting_certificate':invspan.certificate(),
                       'raw_invariant_basis':[dserial(D) for D in invbasis[n]]}
        print('invariants',n,len(basis),qdim,len(ir),flush=True)
    check(quotientdims,inp['expected_sl2_quotient_invariants_even_4_to_12'],'sl2 quotient invariants')
    targets=[dc(db(D,epsilon(4))) for D in invbasis[10]]
    sp14=usp[14][2]
    residual=[sp14.reduce(c) for c in targets]
    obs=Span()
    for i,c in enumerate(residual):obs.insert(c,i)
    check(obs.rank(),inp['expected_degree10_epsilon4_obstruction_rank'],'degree10 positive obstruction')
    # Independent row functionals, giving a small exact quotient matrix.
    rs=Span();chosen=[]
    for k in sorted(set().union(*(c.keys() for c in residual))):
        v={str(i):c.get(k,0) for i,c in enumerate(residual) if c.get(k,0)}
        if rs.insert(v,k):chosen.append(k)
        if rs.rank()==obs.rank():break
    functionals=[sp14.functional(k) for k in chosen]
    matrix=[]
    for lam in functionals:
        for c in rawcols[14]:
            if c and next(iter(c))[0] in 'ab':
                assert sum(a*c.get(k,0) for k,a in lam.items())==0
        matrix.append([sum(a*c.get(k,0) for k,a in lam.items()) for c in targets])
    ms=Span()
    for i,row in enumerate(matrix):assert ms.insert({str(j):a for j,a in enumerate(row) if a},i)
    assert len(matrix)==2 and len(matrix[0])==3
    compact_matrix=[[Q(a)/60 for a in matrix[0]],
                    [(Q(b)/36-107*Q(a)/60)/40 for a,b in zip(matrix[0],matrix[1])]]
    check(compact_matrix,[[Q(-1),Q(8),Q(55)],[Q(0),Q(15),Q(73)]],'compact degree10 certificate')
    kernel_vector=[241,-73,15]
    assert all(sum(a*b for a,b in zip(row,kernel_vector))==0 for row in compact_matrix)
    assert all(sum(kernel_vector[i]*residual[i].get(k,0) for i in range(3))==0
               for k in set().union(*(c.keys() for c in residual)))
    # Each finite condition is necessary for the full normalizer. HM classes
    # named in INPUT give matching full lower bounds in degrees 6 and 10.
    nquot={n:qdim for n,qdim in zip(range(4,13,2),quotientdims)}
    nquot[10]-=obs.rank()
    for n in (6,10):check(nquot[n],inp['known_full_normalizer_lower_bounds'][str(n)],'full lower bound')
    ndims=[len(u.get(n,[]))+nquot.get(n,0) for n in range(1,13)]
    check(ndims,inp['expected_full_normalizer'],'full elliptic normalizer')
    assert len(u[10])+quotientdims[3]>ndims[9]
    # A sign error in epsilon_4(b) must violate the boundary condition.
    bad=epsilon(4);bad['b']=add((-1,bad['b']))
    assert derive(bad,omega)
    return {'ambient_dimensions':ambient,'geometric_dimensions':gdims,
            'geometric_raw_definitions':rawdefs,'geometric_weight_certificates':ucert,
            'invariant_data':invdata,'full_normalizer_dimensions':ndims,
            'degree10_positive_constraint':{'quotient_coordinate_rows':chosen,
                'annihilating_integer_functionals':[serial(l) for l in functionals],
                'matrix':[[rational(a) for a in row] for row in matrix],
                'compact_row_equivalent_matrix':[[rational(a) for a in row] for row in compact_matrix],
                'compact_row_operations':['row1/60','(row2/36-107*row1/60)/40'],
                'compact_nonzero_minor':-15,'kernel_vector':kernel_vector,
                'rank_certificate':obs.certificate(),'row_rank_certificate':ms.certificate(),
                'target_invariant_basis':[dserial(D) for D in invbasis[10]]},
            'adverse_drop_positive_constraint_dimension':len(u[10])+quotientdims[3],
            'adverse_epsilon4_wrong_b_sign_boundary_nonzero':True}

def main():
    inp=json.load(open(sys.argv[1]));t=time.time()
    assert inp['field']=='Q'
    out={'schema':inp['schema'],'arithmetic':'exact integers and fractions; no floating point ranks',
         'input_sha256':hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest()}
    out['spherical']=spherical(inp['spherical'])
    out['elliptic']=elliptic(inp['elliptic'])
    # This adverse check calls the same equality gate used above and must fail.
    changed=list(inp['elliptic']['expected_geometric']);changed[13]+=1
    caught=False
    try:check(out['elliptic']['geometric_dimensions'],changed,'adverse changed degree14 claim')
    except AssertionError:caught=True
    assert caught
    out['adverse_changed_dimension_rejected']=caught
    out['all_checks_passed']=True
    with open(sys.argv[2],'w') as f:json.dump(out,f,sort_keys=True,indent=2);f.write('\n')
    print('PASS; elapsed seconds',round(time.time()-t,2),flush=True)
if __name__=='__main__':main()
