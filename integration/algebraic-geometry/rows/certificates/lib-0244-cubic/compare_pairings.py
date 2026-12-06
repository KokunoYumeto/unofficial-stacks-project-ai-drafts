"""Compare the thirteen finite November results with independent December input data."""
import argparse
import gzip
import json
import re
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import gcd
from sympy import factorint
from zipfile import ZipFile

names = 'height485 matrix203 matrix215 matrix223 matrix411 matrix566 nine completed361 adaptive27 residual10 residual66 residual24 residual23'.split()
sizes = [485,203,215,223,411,566,9,361,27,10,66,24,23]

def extract_cohort(directory, name):
    source = (directory / ('cubic_ct_'+name+'.tex')).read_text()
    if name in names[:6] or name == 'completed361':
        table = source.split(r'\begin{longtable}')[1].split(r'\end{longtable}')[0]
        return [int(a or b) for a,b in re.findall(r'\$(?:(\d+)|\\mathbf\{(\d+)\})\$',table)]
    rows = []
    for line in source.split(r'\end{proof}')[1].splitlines():
        if not re.match(r'^\$?\d+&',line): continue
        cells = line.split('&')
        rows.append(int(cells[0].strip('$')))
        if len(cells)==6 and cells[3].strip('$'):rows.append(int(cells[3].strip('$')))
    if name=='nine':rows.append(499290)
    return rows

def rank(vectors):
    if not vectors:return 0
    a = [[v%3 for v in row] for row in vectors]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r]
        v = [(x*a[r][c])%3 for x in a[r]]
        for i in range(r+1,len(a)):
            a[i]=[(x-a[i][c]*y)%3 for x,y in zip(a[i],v)]
        r+=1
    return r

def times(x,y,p):
    a,b=x;c,d=y
    return ((a*c-b*d)%p,(a*d+b*c-b*d)%p)

def power(x,e,p):
    ans=(1,0)
    while e:
        if e%2:ans=times(ans,x,p)
        x=times(x,x,p);e//=2
    return ans

def symbol(q,s):
    if q==3:
        a,b,c,d=s['left'];w,x,y,z=s['right']
        e=(2*a*z+b*y+2*c*x+d*w)%3
    elif q%3==1:
        m=(q-1)//3
        k=s['omega'];assert (k*k+k+1)%q==0
        t=pow(s['left_residue'],m*(s['right_val']%3),q)*pow(s['right_residue'],m*(-s['left_val']%3),q)%q
        e=[1,k,k*k%q].index(t)
    else:
        m=(q*q-1)//3
        t=times(power(s['left_residue'],m*(s['right_val']%3),q),power((s['right_residue'],0),m*(-s['left_val']%3),q),q)
        e=[(1,0),(0,1),(q-1,q-1)].index(t)
    assert s['raw']==e and s['local_degree']==(1 if q%3==1 else 2)
    return e*s['local_degree']%3

def cube_at(x,q):
    v=0
    while x%q==0:x//=q;v+=1
    if v%3:return False
    if q==3:return x%9 in (1,8)
    return q%3==2 or pow(x,(q-1)//3,q)==1

def selected(z,suffix,ids):
    filename=next(p for p in z.namelist() if p.endswith('height200_'+suffix+'.jsonl.gz'))
    with z.open(filename) as raw,gzip.GzipFile(fileobj=raw) as lines:
        for line in lines:
            record=json.loads(line)
            if record['D'] in ids:yield record['D'],record

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('november_paper',type=Path)
    ap.add_argument('december_archive',type=Path)
    ap.add_argument('output',type=Path)
    args=ap.parse_args()
    groups={n:extract_cohort(args.november_paper,n) for n in names}
    assert [len(v) for v in groups.values()]==sizes,[(n,len(v)) for n,v in groups.items()]
    ids={d for v in groups.values() for d in v}
    assert len(ids)==sum(sizes)
    groupof={d:n for n,models in groups.items() for d in models}
    records={n:[] for n in names}
    with ZipFile(args.december_archive) as z:
        spaces=dict(selected(z,'spaces',ids));points=dict(selected(z,'points_certificate',ids))
        analytic=json.loads(z.read('code/selmer/SER_SELMER_OGG_cubic62_analytic_certificate.json'))
        analytic_rows={row['D']:row for row in analytic['rows']}
        for d,p in selected(z,'psi_certificate',ids):
            s=spaces[d];r=points[d];n=len(p['classes'])
            a,b=s['representative_parameter']
            assert max(abs(a),b)<=200 and b>0 and gcd(a,b)==1
            model=abs(a*b*(a-b));quo,rem=divmod(model,d);assert rem==0
            j=round(quo**(1/3));assert j**3==quo
            assert p['classes']==r['psi_quotient_classes']
            I,Q=r['rational_psi_image_basis'],r['psi_quotient_basis']
            assert rank(I+Q)==s['s_psi']==rank(I)+n and rank(Q)==n
            assert all(sum(x*y for x,y in zip(row,col))%3==0 for row in I+Q for col in s['psi_matrix'])
            assert s['s_phi']==len(s['character_conductors'])-rank(s['phi_matrix'])
            # With the exact rank, the two rational point images have total dimension r+1.
            assert s['s_phi']+rank(I)==r['rank_lower']+1,(d,s['s_phi'],rank(I),r['rank_lower'])
            for x,y in r['points']:
                assert F(y)**2==F(x)**3+16*d*d
            for v in p['norm_preimages']:
                x,y,t=map(F,v['xi'])
                assert x**3+d*y**3+d*d*t**3-3*d*x*y*t==v['a']
            mat=[[0]*n for _ in range(n)]
            termcount=0
            expected={(v['row'],q,j) for v in p['norm_preimages'] for q in set(factorint(6*d*int(v['denominator']))) for j in range(v['row']+1,n) if not cube_at(p['classes'][j],q)}
            seen=set()
            for place in p['local']:
                q,i=place['q'],place['row'];prec=place['finite']
                assert prec['root_error']>2*prec['root_derivative_valuation']
                for term in place['terms']:
                    j=term['column'];assert (i,q,j) not in seen;seen.add((i,q,j));v=symbol(q,term['symbol'])
                    assert v==term['value'] and i<j
                    mat[i][j]=(mat[i][j]+v)%3;termcount+=1
            assert expected==seen,(d,expected^seen)
            for i in range(n):
                for j in range(i):mat[i][j]=-mat[j][i]%3
            k=rank(mat)
            assert mat==p['matrix'] and k==p['pairing_rank'] and n in (2,4) and k in (0,n)
            if p['initial_rank_upper']-k!=r['rank_lower']:
                assert r['rank_lower']==1 and d in analytic_rows and F(analytic_rows[d]['BSD_quotient']['lower_rational'])>0
            records[groupof[d]].append(dict(D=d,parameter=[a,b],rational_rank=r['rank_lower'],quotient_dimension=n,pairing_rank=k,
                             matrix=mat,local_terms=termcount,norms=len(p['norm_preimages'])))
    zero={'height485':{64842,123369},'matrix411':{970278,1141278,1447950,1728084},'matrix566':{2131950,3000450,3200868,3892534,3952366},'completed361':{4774212,5044692,6032586,6591300,6699300,10349898,11925276}}
    for name in names:
        assert {r['D'] for r in records[name] if r['pairing_rank']==0}==zero.get(name,set())
        v=records[name];assert len(v)==len(groups[name]);v.sort(key=lambda r:r['D'])
        print(name,len(v),sorted(Counter((r['quotient_dimension'],r['pairing_rank']) for r in v).items()),sum(r['local_terms'] for r in v),flush=True)
    args.output.write_text(json.dumps(records,separators=(',',':'))+'\n')

if __name__=='__main__':main()
