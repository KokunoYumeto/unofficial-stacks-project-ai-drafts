"""Recompute the exact Kummer witnesses and local elliptic orders from run B.

Usage: python field_checks.py WORKBENCH OUTPUT_JSON
Requires cypari, a PARI/GP interface. The original workbench is immutable.
"""
import hashlib
import json
import sys
from pathlib import Path
from cypari import pari

work = Path(sys.argv[1]) / 'research/ogg'
output = Path(sys.argv[2])
models = json.loads((work/'ogg_cubic_field_elliptic_quotients_scaled.json').read_text())
TABLES = {
    (23,161): {5:[8,24],11:[8,124],31:[29768],59:[64,72,56],67:[64,4568],97:[96,9504],109:[128,11776],599:[640,640,560],607:[608,640,568],883:[864,832,904]},
    (23,385): {13:[],17:[],29:[],59:[],67:[],83:[80,6912]},
    (31,341): {7:[320],13:[16,180],37:[36,1428],131:[128,144,120],173:[168,168,160],227:[216,216,216],17:[20,272],47:[48,56,56],83:[96,6724],149:[140,156,144],349:[384,352,384]},
    (31,93): {p:[] for p in (5,7,11,67,349,653,857,1523,4127,6053,8297,9059,15439,19391,61483,12323,1049)}
}


def bit_rank(vectors):
    pivots = {}
    for value in vectors:
        while value:
            col = value.bit_length()
            if col not in pivots:
                pivots[col] = value
                break
            value ^= pivots[col]
    return len(pivots)


def check_case(level, twist, table):
    source = work / f'cubic_{level}_{twist}_mod_two_generation.json'
    generators = json.loads(source.read_text())
    material = next(c for c in models['cases'] if (c['level'],c['D'])==(level,twist))
    assert len(material['quotient_classes'])==1
    roots = material['quotient_classes'][0]['scaled_split_roots']
    polynomial = pari(generators['field_polynomial'])
    def element(s):
        return pari.Mod(pari(str(s).replace('a','y')),polynomial)
    zero,e1,e2 = map(element,roots)
    assert zero==0 and e1 and e2 and e1!=e2
    units = list(map(element,generators['Sunit_generators']))
    vectors = []
    square_count = 0
    for record in generators['records']:
        x,y = map(element,record['point'])
        assert y*y==x*(x-e1)*(x-e2)
        kummer = [x if x else e1*e2, x-e1 if x!=e1 else e1*(e1-e2)]
        assert len(kummer)==len(record['square_witnesses'])==len(record['masks'])==len(record['kummer_values'])
        for value,printed,mask,root in zip(kummer,record['kummer_values'],record['masks'],record['square_witnesses']):
            assert value == element(printed)
            product = element(1)
            for i,unit in enumerate(units):
                if mask & (1<<i):
                    product *= unit
            assert value == product*element(root)**2
            square_count += 1
        m,n = record['masks']
        vector = m | (n << len(units))
        assert vector == record['vector']
        vectors.append(vector)
    assert bit_rank(vectors)==4
    local = {}
    for prime,reported in table.items():
        factors = pari.factormod(polynomial,prime)
        data = []
        for i in range(factors.nrows()):
            factor = factors[i,0]
            assert factors[i,1]==1
            degree = int(factor.poldegree())
            if degree==1:
                alpha = -factor.polcoef(0)/factor.polcoef(1)
                field = alpha
            else:
                alpha = pari.ffgen(factor,'a')
                field = alpha
            a,b = [pari.subst(point.lift(),'y',alpha) for point in (e1,e2)]
            curve = pari.ellinit([0,-a-b,0,a*b,0],field)
            order = int(pari.ellcard(curve))
            invariants = [int(z) for z in pari.ellgroup(curve)]
            assert __import__('math').prod(invariants)==order
            data.append(dict(degree=degree,cardinality=order,invariants=invariants))
        if reported:
            assert sorted(p['cardinality'] for p in data)==sorted(reported), (level,twist,prime,data,reported)
        local[prime]=data
    return dict(level=level,twist=twist,point_equations=len(vectors),
                square_identities=square_count,binary_rank=bit_rank(vectors),vectors=vectors,
                local_groups=local, source_sha256=hashlib.sha256(source.read_bytes()).hexdigest())


if __name__=='__main__':
    results = [check_case(*parameters,table) for parameters,table in TABLES.items()]
    output.write_text(json.dumps(results,indent=2)+'\n')
