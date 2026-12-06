Paired local three-isogeny descent certificates
6 December 2026
The following reconstructed standalone verifier reads the original November workbench ZIP and the reassembled December checkpoint 08 ZIP. The completed first pass checked 2,623 distinct models and 10,948 local residue calculations. The version here additionally checks complete support using the certified prime factors and can re-evaluate all rational Hensel representatives. These additional checks still require a run with the archives and a PARI runtime. Save the Python code from the first triple-quoted line onward. Its Python output is read by the companion thirteen-row generator.
"""Rebuild the November coefficient comparison from the two independently saved archives."""
import argparse, gzip, json, re
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
from zipfile import ZipFile
from cypari import pari
NAMES='height485 matrix203 matrix215 matrix223 matrix411 matrix566 nine completed361 adaptive27 residual10 residual66 residual24 residual23'.split()
SIZES=[485,203,215,223,411,566,9,361,27,10,66,24,23]
def cohort(text,name):
    if name in NAMES[:6] or name=='completed361':
        table=text.split(r'\begin{longtable}')[1].split(r'\end{longtable}')[0]
        return [int(a or b) for a,b in re.findall(r'\$(?:(\d+)|\\mathbf\{(\d+)\})\$',table)]
    rows=[]
    for line in text.split(r'\end{proof}')[1].splitlines():
        if not re.match(r'^\$?\d+&',line):continue
        cells=line.split('&');rows.append(int(cells[0].strip('$')))
        if len(cells)==6 and cells[3].strip('$'):rows.append(int(cells[3].strip('$')))
    if name=='nine':rows.append(499290)
    return rows
def rank(a):
    if not a:return 0
    a=[[(x%3) for x in row] for row in a];r=0
    for j in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:continue
        a[p],a[r]=a[r],a[p];v=[x*a[r][j]%3 for x in a[r]]
        for i in range(r+1,len(a)):
            a[i]=[(x-a[i][j]*y)%3 for x,y in zip(a[i],v)]
        r+=1
    return r
def mul(a,b,p):
    x,y=a;z,w=b
    return (x*z-y*w)%p,(x*w+y*z-y*w)%p
def power(a,n,p):
    b=(1,0)
    while n:
        if n%2:b=mul(b,a,p)
        a=mul(a,a,p);n//=2
    return b
def symbol(p,s):
    if p==3:
        a,b,c,d=s['left'];w,x,y,z=s['right']
        e=(2*a*z+b*y+2*c*x+d*w)%3
    elif p%3==1:
        m=(p-1)//3;o=s['omega'];assert (o*o+o+1)%p==0
        v=pow(s['left_residue'],m*(s['right_val']%3),p)*pow(s['right_residue'],m*(-s['left_val']%3),p)%p
        e=[1,o,o*o%p].index(v)
    else:
        m=(p*p-1)//3
        v=mul(power(s['left_residue'],m*(s['right_val']%3),p),power((s['right_residue'],0),m*(-s['left_val']%3),p),p)
        e=[(1,0),(0,1),(p-1,p-1)].index(v)
    assert s['raw']==e and s['local_degree']==(1 if p%3==1 else 2)
    return e*s['local_degree']%3
def local_cube(x,p):
    v=0
    while x%p==0:x//=p;v+=1
    if v%3:return False
    if p==3:return x%9 in (1,8)
    return p%3==2 or pow(x,(p-1)//3,p)==1
@lru_cache(None)
def certified_prime(p):return int(pari.isprime(p))==1
def prime_support(n,ps):
    assert len(set(ps))==len(ps)
    for p in ps:
        assert certified_prime(p) and n%p==0
        while n%p==0:n//=p
    assert n==1
def selected(z,suffix,ids):
    name=next(k for k in z.namelist() if k.endswith('height200_'+suffix+'.jsonl.gz'))
    with z.open(name) as fp,gzip.GzipFile(fileobj=fp) as lines:
        for line in lines:
            s=json.loads(line)
            if s['D'] in ids:yield s['D'],s
def main():
    p=argparse.ArgumentParser();p.add_argument('november_workbench',type=Path);p.add_argument('december_checkpoint08',type=Path);p.add_argument('result',type=Path);p.add_argument('--replay-roots',action='store_true');args=p.parse_args()
    with ZipFile(args.november_workbench) as z:
        groups={}
        for k in NAMES:
            endings='papers/selmer/cubic_ct_'+k+'.tex'
            matches=[n for n in z.namelist() if n.endswith(endings)];name=min(matches,key=lambda x:(x.count('/'),len(x)))
            groups[k]=cohort(z.read(name).decode(),k)
    assert [len(v) for v in groups.values()]==SIZES
    labels={d:k for k,v in groups.items() for d in v};assert len(labels)==sum(SIZES)
    result={k:[] for k in NAMES}
    with ZipFile(args.december_checkpoint08) as z:
        spaces=dict(selected(z,'spaces',labels));points=dict(selected(z,'points_certificate',labels))
        analytic=json.loads(z.read('code/selmer/SER_SELMER_OGG_cubic62_analytic_certificate.json'))
        rank_one={r['D']:r for r in analytic['rows']}
        if args.replay_roots:
            from types import ModuleType
            from hashlib import sha256
            original=z.read('audits/selmer/SER_SELMER_OGG_ct_congruence.py')
            assert sha256(original).hexdigest()=='46e694b13c37e796c176ffd6ae7c1253d362e8bcfc0a9f1f998f06b2cc394272'
            local=ModuleType('congruences');exec(compile(original,'ct_congruence.py','exec'),local.__dict__)
        for d,pair in selected(z,'psi_certificate',labels):
            s=spaces[d];r=points[d];a,b=s['representative_parameter'];assert b>0 and max(abs(a),b)<=200 and gcd(a,b)==1
            quo,rem=divmod(abs(a*b*(a-b)),d);assert rem==0 and round(quo**(1/3))**3==quo
            I,Q=r['rational_psi_image_basis'],r['psi_quotient_basis'];n=len(pair['classes'])
            assert pair['classes']==r['psi_quotient_classes'] and rank(Q)==n
            assert rank(I+Q)==s['s_psi']==rank(I)+n
            assert all(sum(x*y for x,y in zip(v,w))%3==0 for v in I+Q for w in s['psi_matrix'])
            assert s['s_phi']==len(s['character_conductors'])-rank(s['phi_matrix'])
            assert s['s_phi']+rank(I)==r['rank_lower']+1
            for x,y in r['points']:assert F(y)**2==F(x)**3+16*d*d
            norms={v['row']:v for v in pair['norm_preimages']};expected=set()
            for i,v in norms.items():
                x,y,t=map(F,v['xi']);assert x**3+d*y**3+d*d*t**3-3*d*x*y*t==v['a']
                prime_support(6*d*int(v['denominator']),v['support'])
                for pr in v['support']:
                    for j in range(i+1,n):
                        if not local_cube(pair['classes'][j],pr):expected.add((i,pr,j))
            mat=[[0]*n for _ in range(n)];seen=set()
            for place in pair['local']:
                pr,i=place['q'],place['row'];info=place['finite']
                assert info['root_error']>2*info['root_derivative_valuation']
                if args.replay_roots:
                    field,A,B,chk=local.check_row(d,norms[i],place['witness'],pr,cap=place['congruence_cap']);assert chk==info
                for term in place['terms']:
                    j=term['column'];key=(i,pr,j);assert key not in seen;seen.add(key)
                    val=symbol(pr,term['symbol']);assert val==term['value']
                    if args.replay_roots:assert local.symbol(field,A,B,pair['classes'][j],pr,term['symbol'])==val
                    mat[i][j]=(mat[i][j]+val)%3
            assert seen==expected
            for i in range(n):
                for j in range(i):mat[i][j]=-mat[j][i]%3
            k=rank(mat);assert mat==pair['matrix'] and k==pair['pairing_rank'] and n in (2,4) and k in (0,n)
            if pair['initial_rank_upper']-k!=r['rank_lower']:
                assert r['rank_lower']==1 and d in rank_one and F(rank_one[d]['BSD_quotient']['lower_rational'])>0
            result[labels[d]].append(dict(D=d,parameter=[a,b],rational_rank=r['rank_lower'],quotient_dimension=n,pairing_rank=k,matrix=mat,local_terms=len(seen),norms=len(norms)))
    for k,expected in zip(NAMES,SIZES):
        result[k].sort(key=lambda r:r['D']);assert len(result[k])==expected
        print(k,expected,Counter((r['quotient_dimension'],r['pairing_rank']) for r in result[k]),flush=True)
    args.result.write_text(json.dumps(result,separators=(',',':'))+'\n')
if __name__=='__main__':main()
