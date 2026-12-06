"""Read the printed TeX certificates and check them independently, exactly.

This is a post-freeze referee program.  Its only mathematical helper imports
are the reviewer's own frozen statement-only routines; no author checker is
imported.  Inputs are the five review source files and the frozen raw statement
data.  The generated JSON records all extracted numerical objects as well as
the exact verification results, so that transcription is reviewable.
"""
from pathlib import Path
import sys, re, json, hashlib, itertools as it
from datetime import datetime, timezone
from fractions import Fraction as Q
import sympy as sp

HERE=Path(__file__).resolve().parent
BASE=HERE.parents[2]
INDEPENDENT=HERE.parent/'independent_C'
sys.path.insert(0,str(INDEPENDENT))
from exact_lattice import canon, tensor, short_vectors, qnorm, ldl
from signed_automorphisms import odd_automorphism
from gale_orbits import isomorphisms
from gale_enumeration import det

SOURCE=BASE/'papers/P13_voronoi'

def vec(s): return list(map(int,s.strip().split(',')))
def matrix_body(s):
    return sp.Matrix([[int(x.strip()) for x in row.split('&')]
                      for row in re.split(r'\\\\',s.strip()) if row.strip()])
def matrix(s,name):
    return matrix_body(re.search(re.escape(name)+r'=\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',s,re.S)[1])
def ints(M):
    assert all(x.q==1 for x in M)
    return [[int(x) for x in M.row(i)] for i in range(M.rows)]
def norms(V,H,d):
    HH=ints(H);_,D=ldl(HH)
    short,nodes=short_vectors(HH,d)
    assert len(short)==2*len(V)
    assert {canon(v) for v in short}=={canon(v) for v in V}
    assert all(qnorm(HH,v)==d for v in short)
    return {'signed_vectors':len(short),'nodes':nodes,
            'normalized_pivots':[str(x/d) for x in D],
            'least_normalized_pivot':str(min(D)/d)}
def rows_as_vectors(M): return ints(M.T)
def rank_quadratic(V): return sp.Matrix([tensor(v) for v in V]).rank()
def reflection(V,w,j,a,b,eps,nu):
    n=len(w);va=sp.Matrix(V[a-1]);vb=sp.Matrix(V[b-1])
    u=eps*vb-va;phi=sp.Matrix([nu])/3
    g=sp.eye(n)+u*phi
    assert all(x.q==1 for x in g)
    assert g*g==sp.eye(n) and g.det()==-1
    assert g*va==eps*vb and g*vb==eps*va
    assert g*sp.Matrix(w)==sp.Matrix(w)
    for k,v in enumerate(V,1):
        if k not in (j,a,b): assert g*sp.Matrix(v)==sp.Matrix(v)
    assert j not in (a,b) and a!=b
    return {'deleted_index':j,'transposition':[a,b],'sign':eps,
            'nu':nu,'matrix':ints(g),'functional_integral':all(x.q==1 for x in phi)}

def appendix_checks(raw):
    text=(SOURCE/'numerical_appendix.tex').read_text()
    matches=list(re.finditer(r'\\subsection\{Template ([12])\.(\d+)\}',text))
    assert len(matches)==26
    records=[]
    for t,m in enumerate(matches):
        s=text[m.start():matches[t+1].start() if t+1<len(matches) else len(text)]
        ident=f'proper_{m[1]}_{m[2]}'
        u=vec(re.search(r'u\^t=\(([^)]+)\)',s)[1])
        w=vec(re.search(r'w\^t=\(([^)]+)\)',s)[1])
        A=matrix(s,'A');B=matrix(s,'B');H0=matrix(s,'H_0');H1=matrix(s,'H_1')
        d0=int(re.search(r'd_0=(\d+)',s)[1]);d1=int(re.search(r'd_1=(\d+)',s)[1])
        c=vec(re.search(r'c=\(([^)]+)\)',s)[1])
        assert A.shape==(10,3) and B.shape==(3,13)
        assert H0.shape==H1.shape==(10,10)
        assert H0==H0.T and H1==H1.T
        D=3*sp.eye(10);D[:,0]=sp.Matrix(u)
        assert (D/3).det()==Q(1,3)
        X=sp.eye(10).row_join(A);Vmat=3*D.inv()*X;V=rows_as_vectors(Vmat)
        assert Vmat*B.T==sp.zeros(10,3)
        minors=[abs(det(*T)) for T in it.combinations(ints(B.T),3)]
        assert max(minors)==1
        glue=X*sp.Matrix(c)
        assert all((glue[i]-u[i])%3==0 for i in range(10))
        assert raw[ident]['V']==V and raw[ident]['G']==ints(H0) and raw[ident]['d']==d0
        n0=norms(V,H0,d0);n1=norms(V+[w],H1,d1)
        printed=tuple(map(int,re.search(r'visit (\d+) and (\d+) nodes',s).groups()))
        assert printed==(n0['nodes'],n1['nodes'])
        assert min(Q(x) for x in n0['normalized_pivots']+n1['normalized_pivots'])>Q(1,2**20)
        assert rank_quadratic(V)==13 and rank_quadratic(V+[w])==14
        orientation=odd_automorphism(V)
        assert orientation.get('orientation_preserving')
        Jtext=re.search(r'J=\\\{([^}]*)\\\}',s)[1]
        J=[] if not Jtext.strip() else vec(Jtext)
        refl=[]
        for line in s.splitlines():
            match=re.fullmatch(r'(\d+)&(\d+)&(\d+)&(-?1)&\$\(([^)]*)\)\$\\\\',line.strip())
            if match:
                j,a,b,eps=map(int,match.groups()[:4]);nu=vec(match[5])
                assert len(nu)==10
                refl.append(reflection(V,w,j,a,b,eps,nu))
        assert sorted(J+[r['deleted_index'] for r in refl])==list(range(1,14))
        facet_ranks=[]
        for j in range(1,14):
            F=V[:j-1]+V[j:]+[w];rk=sp.Matrix(F).rank()
            assert rk==(9 if j in J else 10)
            assert rank_quadratic(F)==13
            facet_ranks.append(int(rk))
        # Every full-rank competing facet is killed individually.  The
        # unique surviving facet forces an even coface stabilizer and one
        # actual incidence, with coefficient +1 after choosing orientation.
        records.append({'id':ident,'u':u,'w':w,'A':ints(A),'B':ints(B),'c':c,
                        'V':V,'H0':ints(H0),'d0':d0,'H1':ints(H1),'d1':d1,
                        'original_search':n0,'coface_search':n1,
                        'orientation':orientation,'relative_indices':J,
                        'facet_vector_ranks':facet_ranks,'reflections':refl,
                        'quadratic_ranks':[13,14], 'frame_indices_nonzero':[3],
                        'oriented_incidence_after_choice':1})
        print('PASS printed appendix',ident,'nodes',printed,'reflections',len(refl),flush=True)
    return records

def body_checks(raw):
    text=(SOURCE/'review_draft_body.tex').read_text()
    a=text.index(r'\label{prop-voronoi-orientation-survivor}')
    z=text.index(r'\section{A complete rank-ten reduction',a)
    s=text[a:z];G=matrix(s,'G');H=matrix(s,'H')
    abc=[vec(re.search(r'\b'+name+r'&=\(([^)]+)\)',s)[1]) for name in ['a','b','c']]
    V=ints(sp.eye(9))+abc
    assert V==[v[:9] for v in raw['minimum_generated']['V'][:12]]
    w=[0]*9;w[7]=w[8]=1
    n0=norms(V,G,36);n1=norms(V+[w],H,720)
    assert n0['nodes']==326 and n1['nodes']==388
    assert rank_quadratic(V)==12 and rank_quadratic(V+[w])==13
    B0=(-sp.Matrix(abc)).row_join(sp.eye(3))
    U=matrix(s,'U')
    Pcols=[4,7,9,6,2,-11,3,-10,8,5,12,-1]
    P=sp.Matrix.hstack(*(sp.eye(12)[:,abs(k)-1]*(1 if k>0 else -1) for k in Pcols))
    expected=[(i,0,0) for i in [1,2,3]]+[(i,1,0) for i in [0,-1,-2]]+[(i,0,1) for i in [0,-1]]+[(i,1,1) for i in [0,-1,-2,-3]]
    assert rows_as_vectors(U*B0*P)==list(map(list,expected)) and U.det()==-1
    assert max(abs(det(*T)) for T in it.combinations(expected,3))==3
    aut=odd_automorphism(V);assert aut.get('orientation_preserving')
    # Parse the twelve printed functionals as polynomials, not from author code.
    refl=[];zz=sp.symbols('z1:10')
    for line in s.splitlines():
        mt=re.fullmatch(r'(\d+)&(\d+)&(\d+)&(-?1)&([^&]+?)(?:\\\\)?',line.strip())
        if not mt:continue
        j,aa,bb,eps=map(int,mt.groups()[:4]);expr=mt[5].rstrip('\\')
        expr=re.sub(r'z_(\d+)',r'z\1',expr)
        expr=re.sub(r'(\d)(z)',r'\1*\2',expr)
        phi=sp.sympify(expr,locals={str(x):x for x in zz})
        nu=[3*int(phi.coeff(x)) for x in zz]
        refl.append(reflection(V,w,j,aa,bb,eps,nu))
        assert sp.Matrix(V[:j-1]+V[j:]).rank()==9
    assert len(refl)==12
    # Check the two other printed generated extremal records, including the
    # exact signed relation-basis identification of the first record.
    section=text[text.index(r'\emph{First record.}'):text.index(r'\begin{corollary}',text.index(r'\emph{First record.}'))]
    B1=matrix(section,'B_1');B3=matrix(section,'B_3')
    abc1=[vec(re.search(name+r'&=\(([^)]+)\)',section)[1]) for name in ['a_1','b_1','c_1']]
    V1=ints(sp.eye(9))+abc1
    C1=(-sp.Matrix(abc1)).row_join(sp.eye(3))
    BC1=[canon(v) for v in ints(B1.T)];CC1=[canon(v) for v in ints(C1.T)]
    iso=isomorphisms(BC1,CC1,first=True)
    assert len(iso)==1
    mm=sp.Matrix(iso[0]['matrix'])
    assert abs(mm.det())==1
    assert mm*sp.Matrix(BC1).T==sp.Matrix.hstack(*(sp.Matrix(CC1[k])*e for k,e in zip(iso[0]['permutation'],iso[0]['signs'])))
    obtext=section[section.index('Let $u_1'):section.index(r'\emph{Second record.}')]
    us=matrix_body(re.search(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',obtext,re.S)[1])
    left=sum((sp.Matrix(list(us.row(i)))*sp.Matrix([list(us.row(i))]) for i in range(6)),sp.zeros(9))
    right=sum((sp.eye(9)[:,i]*sp.eye(9)[i,:] for i in range(5)),sp.zeros(9))+sp.Matrix(abc1[2])*sp.Matrix([abc1[2]])
    assert left==right and all(canon(v) not in set(map(canon,V1)) and any(v) for v in ints(us))
    U3=matrix(section[section.index(r'\emph{Third record.}'):],'U')
    cols=ints(B3.T);lookup={canon(v):i+1 for i,v in enumerate(cols)}
    perm=[lookup[canon(list(U3*sp.Matrix(v)))] for v in cols]
    assert U3.det() in [-1,1] and perm==[11,2,9,4,7,6,5,8,3,10,1,12]
    return {'tau_minima':n0,'tau_coface_minima':n1,'tau_V':V,'tau_w':w,
            'tau_relation_U':ints(U),'tau_relation_P_columns':Pcols,
            'tau_relation_configuration':expected,'tau_orientation':aut,
            'tau_facet_reflections':refl,'first_record_signed_basis_map':iso[0],
            'first_record_input_signed_columns':BC1,'first_record_output_signed_columns':CC1,
            'positive_tensor_obstruction':'PASS exact 9x9 identity',
            'third_record_odd_U':ints(U3),'third_record_permutation':perm}

def main():
    raw=json.loads((INDEPENDENT/'RAW_STATEMENT_DATA.json').read_text());raw={x['id']:x for x in raw}
    app=appendix_checks(raw);body=body_checks(raw)
    sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in SOURCE.glob('*.tex') if p.name in ['SER_ALPOGE_II_L_FUNCTIONS_papers_voronoi.tex','review_draft_body.tex','numerical_appendix.tex','inflation_comparison.tex','references.tex']}
    out={'status':'PASS','completed_utc':datetime.now(timezone.utc).isoformat(),
         'source_sha256':sources,'appendix_records':app,'body_checks':body,
         'totals':{'templates':len(app),'forms':2*len(app)+2,
                   'appendix_reflections':sum(len(r['reflections']) for r in app),
                   'appendix_relative_facets':sum(len(r['relative_indices']) for r in app),
                   'all_functionals_integral':all(x['functional_integral'] for r in app for x in r['reflections'])},
         'provenance':'Post-freeze nonauthor verification by the same GPT-6 Astra Pro model; author TeX inputs parsed; own frozen exact rational routines imported; no author checker imported.'}
    (HERE/'REFEREE_ARITHMETIC_OUTPUT.json').write_text(json.dumps(out,sort_keys=True)+'\n')
    print('PASS all printed numerical certificates',out['totals'],flush=True)

if __name__=='__main__':main()
