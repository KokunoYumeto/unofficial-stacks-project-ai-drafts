"""Match both primary tables to independent exact curve invariants and the rigorous records."""
import json,re,sys
from zipfile import ZipFile
from fractions import Fraction as F
from pathlib import Path
from cypari import pari

def frac(tex):
    t=tex.strip('$')
    m=re.fullmatch(r'\\frac\{(-?\d+)\}\{(\d+)\}',t)
    return F(int(m[1]),int(m[2])) if m else F(t)
def file(path):return Path(path).read_text()
def curve(f,g):
    return pari.ellinit([0,0,0,pari(str(f)),pari(str(g))])
def old():
    found={}
    for ln in file('integration/units/sources/lib-0244/s6_certified_examples.tex').split(r'\end{theorem}')[0].splitlines():
        if not re.match(r'^\$-?\d',ln):continue
        cells=ln.split(r'\\')[0].split('&')
        for j,n,b in [cells[:3],cells[3:]]:
            if j:found[frac(j)]=(int(n.strip('$')),int(b.strip('$')))
    return found
def december():
    s=file('integration/units/sources/lib-0095/SER_SELMER_OGG_selmer.tex')
    s=s.split(r'\label{tab-selmer-s6-analytic31}')[1].split(r'\end{longtable}')[0]
    found={}
    for ln in s.splitlines():
        if not ln.startswith('$'):continue
        a=ln.split(r'\\')[0].split('&')
        if len(a)==6 and a[1].strip('$').isdigit():found[frac(a[0])]=(int(a[1].strip('$')),int(a[5].strip('$')))
    return found
def main(zpath):
    a=old();b=december();assert len(a)==len(b)==31 and a==b
    with ZipFile(zpath) as z:
        def data(name):return json.loads(z.read('audits/selmer/SER_SELMER_OGG_s6_analytic31'+name+'.json'))
        primary=data('');replay=data('_verification');descent=data('_descent_match')
    assert all(x['curves']==31 and x['status']=='PASS' for x in (primary,replay,descent))
    records=lambda d:{F(row['j']):row for row in d['rows']}
    aa,bb,cc=map(records,[primary,replay,descent]);assert set(aa)==set(bb)==set(cc)==set(a)
    result=[]
    for j,(n,cut) in sorted(a.items()):
        k=27*j/(4*(1728-j));E=curve(k**3,k**4)
        old_family=curve(0,-1728*j**2*(j-1728)**3)
        r=aa[j];d=cc[j];v=bb[j]
        assert int(E.elltors()[0])==d['torsion_order']==1
        assert int(E.ellglobalred()[0])==int(r['conductor'])==d['conductor']==n
        assert str(E[12])==str(j) and int(old_family[12])==0
        assert int(E.ellrootno())==r['root_number']==d['root_number']==-1
        assert d['two_selmer_dimension']==3 and d['cassels_rank']==0
        assert F(r['Lprime']['lower'])>cut and F(v['Lprime']['lower'])>cut
        assert r['strict_lower_bound']==v['strict_lower_bound']==cut
        result.append(dict(j=str(j),conductor=n,strictLowerBound=cut,otherConductor=int(old_family.ellglobalred()[0]),otherRootSign=int(old_family.ellrootno())))
    assert any(r['otherRootSign']==1 for r in result)
    j=F(7)
    k=27*j/(4*(1728-j))
    e0=curve(0,-1728*j**2*(j-1728)**3)
    ej=curve(k**3,k**4)
    assert int(pari('bnfcertify(bnfinit(x^3-7))'))==1
    assert len(e0.ell2cover())==2 and len(ej.ell2cover())==3
    assert [int(e0.ellrootno(p)) for p in [2,3,7,1721]]==[-1,1,1,1]
    assert int(e0.elltors()[0])==1
    return dict(models=result,distinctTablesCompared=2,primaryArithmeticSign=-1,primaryArithmeticTorsion=1,
                otherPlusSigns=sum(r['otherRootSign']==1 for r in result),archivedProducerCoefficientCount=primary['total_exact_coefficients'])
if __name__=='__main__':print(json.dumps(main(sys.argv[1]),indent=2))
