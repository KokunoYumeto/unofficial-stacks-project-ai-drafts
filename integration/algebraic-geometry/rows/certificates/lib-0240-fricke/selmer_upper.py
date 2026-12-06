"""Prove four global two-Selmer upper bounds with local Hilbert pairings.

Run: python selmer_upper.py WORKBENCH OUTPUT_JSON
The inputs contain the equations and S-unit/point candidates. No historical
list of local Hilbert tests or asserted global Selmer dimension is used.
"""
import json
import itertools
from pathlib import Path
import sys
from cypari import pari as gp

work = Path(sys.argv[1])/'research/ogg'
models = json.loads((work/'ogg_cubic_field_elliptic_quotients_scaled.json').read_text())


class BinarySpace:
    def __init__(self):
        self.rows = {}

    def add(self, row):
        while row:
            pivot = row.bit_length()-1
            if pivot not in self.rows:
                self.rows[pivot] = row
                return True
            row ^= self.rows[pivot]
        return False


def verify(level,twist,quotient=None,target_dimension=4):
    base=next(x for x in models['base_models'] if x['level']==level)
    source=json.loads((work/f'cubic_{level}_{twist}_mod_two_generation.json').read_text()) if quotient is None else None
    field=gp(base['field_polynomial'])
    bnf = gp.bnfinit(field,1)
    assert gp.bnfcertify(bnf)==1 and not list(bnf.bnf_get_cyc())
    def element(x): return gp.Mod(gp(str(x).replace('a','y')),field)
    case=next(c for c in models['cases'] if (c['level'],c['D'])==(level,twist))
    if quotient is None:
        assert len(case['quotient_classes'])==1
        quotient=case['quotient_classes'][0]
    roots=list(map(element,quotient['scaled_split_roots']))
    e0,e1,e2=roots
    bad = int(gp.nfeltnorm(bnf,2*(e0-e1)*(e0-e2)*(e1-e2)))
    qs = [int(q) for q in gp.factor(abs(bad))[0]]
    places = [(q,pr) for q in qs for pr in gp.idealprimedec(bnf,q)]
    if source:
        gens=list(map(element,source['Sunit_generators']))
    else:
        gens=[gp.nfbasistoalg(bnf,gp.bnfisprincipal(bnf,pr)[1]) for _,pr in places]
        gens.extend((element(bnf[7][4][0]),element(-1)))
    s=len(places); dimension=len(gens)
    assert dimension==s+2
    vals = [int(gp.idealval(bnf,g,pr)) for q,pr in places for g in gens[:s]]
    assert abs(int(gp.matdet(gp.matrix(s,s,vals)))) == 1
    assert all(gp.idealval(bnf,g,pr)==0 for _,pr in places for g in gens[s:])
    unit_rows=BinarySpace()
    for g in gens[s:]:
        coords=list(gp.bnfisunit(bnf,g))
        assert len(coords)==2
        unit_rows.add(sum((int(x)%2)<<i for i,x in enumerate(coords)))
    assert len(unit_rows.rows)==2
    for g in gens:
        factors=gp.idealfactor(bnf,g)
        assert all(int(factors[i,0][0]) in qs for i in range(factors.nrows()))
    known=[int(r['vector']) for r in source['records']] if source else []
    rational=BinarySpace()
    for v in known:rational.add(v)
    if source:assert len(rational.rows)==4
    def pair(x):
        a=x-e0 if x!=e0 else (e0-e1)*(e0-e2)
        b=x-e1 if x!=e1 else (e1-e0)*(e1-e2)
        return a,b
    forms=BinarySpace()
    local_records=[]
    def impose(left,right):
        row=left|(right<<dimension)
        assert all((row&v).bit_count()%2==0 for v in known)
        return forms.add(row),row
    # The infinite Hilbert symbol is negative exactly for two negative entries.
    signmask=sum((int(gp.nfeltsign(bnf,g)[0])<0)<<j for j,g in enumerate(gens))
    for x in roots:
        a,b=pair(x)
        impose(signmask if gp.nfeltsign(bnf,b)[0]<0 else 0,signmask if gp.nfeltsign(bnf,a)[0]<0 else 0)
    letters=[element('y'), element('y^2')]
    for q,pr in places:
        info={'prime':q,'ideal':str(pr),'places_tested':0,'independent_global_rows':[]}
        tests=BinarySpace()
        # Hilbert rows on the global S-unit generators characterize necessary
        # local norm conditions, regardless of whether all local classes occur.
        cache={}
        def mask(z):
            k=str(z)
            if k not in cache:
                cache[k]=sum((int(gp.nfhilbert(bnf,g,z,pr))==-1)<<j for j,g in enumerate(gens))
            return cache[k]
        seeds=list(roots)
        if source:seeds.extend(element(r['point'][0]) for r in source['records'])
        def candidates():
            yield from seeds
            for scale in (1,q,q*q,q**3):
                for offset in [e0,e1,e2]:
                    for j,k in itertools.product(range(-2,3),repeat=2):
                        for i in range(-4,5):
                            yield offset+scale*(i+j*letters[0]+k*letters[1])
        seen=set()
        for x in candidates():
            key=str(x)
            if key in seen:continue
            seen.add(key)
            if x not in roots and not gp.nfislocalpower(bnf,pr,(x-e0)*(x-e1)*(x-e2),2):continue
            info['places_tested']+=1
            a,b=pair(x)
            left,right=mask(b),mask(a)
            test=left|(right<<dimension)
            if tests.add(test):
                added,row=impose(left,right)
                info['independent_global_rows'].append(dict(x=key,row=row,independent_globally=added))
            # The local Kummer space has dimension two at odd primes and
            # [K_v:Q_2]+2 above two; a lower-rank global restriction suffices.
            local_bound=2+(int(pr[2])*int(pr[3]) if q==2 else 0)
            if len(tests.rows)==local_bound or 2*dimension-len(forms.rows)==target_dimension:break
            if len(seen)>=(360 if source else 1600):break
        local_records.append(info)
        if 2*dimension-len(forms.rows)==target_dimension:break
    upper=2*dimension-len(forms.rows)
    print(level,twist,'upper',upper,'rows',len(forms.rows),'local',[(z['prime'],len(z['independent_global_rows'])) for z in local_records],flush=True)
    return dict(level=level,twist=twist,delta=quotient['twist'],class_number=1,certified=True,support=qs,
                sunit_dimension=dimension,global_vectors_checked=len(rational.rows),selmer_upper=upper,
                row_basis=sorted(forms.rows.values()),local_tests=local_records)

if __name__=='__main__':
    if '--all' in sys.argv:
        table=json.loads(Path(__file__).with_name('covering_table.json').read_text())
        results=[]
        for case in models['cases']:
            for quotient in case['quotient_classes']:
                row=next(z for z in table if z['level']==case['level'] and z['D']==case['D'] and gp(z['delta'])==gp(quotient['twist']))
                report=verify(case['level'],case['D'],quotient,row['selmer_dimension_printed'])
                report['printed_selmer_dimension']=row['selmer_dimension_printed']
                results.append(report)
    else:
        results=[verify(l,d) for l,d in [(23,161),(23,385),(31,93),(31,341)]]
        assert all(r['selmer_upper']==4 for r in results)
    Path(sys.argv[2]).write_text(json.dumps(results,indent=2)+'\n')
