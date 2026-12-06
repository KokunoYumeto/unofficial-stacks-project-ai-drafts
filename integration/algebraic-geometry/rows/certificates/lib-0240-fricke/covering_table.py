"""Check the 47-pair covering inventory against the original 55-row rank table."""
import json
import re
import sys
from collections import Counter
from pathlib import Path
from cypari import pari

root=Path(sys.argv[1])
math=root/'research/ogg'
models=json.loads((math/'ogg_cubic_field_elliptic_quotients_scaled.json').read_text())
summary=[json.loads(l) for l in (math/'etale_sunit_low_levels_Q2003_results.jsonl').read_text().splitlines()]
rank_table=(root/'papers/ogg/cubic_quotient_table.tex').read_text()
entries=re.findall(r'^(23|31)&(-?\d+)&\$\((-?\d+),(-?\d+),(-?\d+)\)\$&(\d+)',rank_table,re.M)
assert len(entries)==55
groups={};rows=[]
for level,d,a,b,c,dim in entries:
    level,d,a,b,c,dim=map(int,(level,d,a,b,c,dim))
    info=next(x for x in models['cases'] if (x['level'],x['D'])==(level,d))
    base=next(x for x in models['base_models'] if x['level']==level)
    divisor=23 if level==23 else 1
    value=(pari(a)+b*pari('y')+c*pari('y^2'))/divisor
    q=next(q for q in info['quotient_classes'] if pari(q['twist'])==value)
    key=(level,d)
    groups.setdefault(key,[]).append((dim,q['source_vectors']))
    generators=info['field_Sunit_generators']
    f=pari(base['field_polynomial'])
    s=pari.Mod(1,f)
    for bit,g in zip(q['squareclass_parity'],generators,strict=True):
        if bit:s*=pari.Mod(pari(g),f)
    assert pari.Mod(value,f)==s
    # The saved parity is expressed in a verified S-unit basis, so this
    # checks its explicit representative, independently of the table's text.
    roots=[pari.Mod(pari(z),f) for z in q['scaled_split_roots']]
    originals=[pari.Mod(pari(z),f) for z in base['scaled_split_roots']]
    assert roots==[s*z for z in originals]
    assert len(q['source_vectors'])==len(set(q['source_vectors']))
    rows.append(dict(level=level,D=d,delta=str(value),selmer_dimension_printed=dim,source_vectors=q['source_vectors']))
for (level,d),sets in groups.items():
    source=next(x for x in summary if x['level']==level and x['D']==d)
    flat=[v for _,vs in sets for v in vs]
    assert len(flat)==len(set(flat))==source['remaining_squareclass_upper']
    assert source['certificate_sha256']==next(x for x in models['cases'] if x['level']==level and x['D']==d)['input_sha256']
assert len(groups)==47 and sum(len(r['source_vectors']) for r in rows)==168
assert Counter(level for level,d in groups)=={23:27,31:20}
assert Counter(r['level'] for r in rows)=={23:30,31:25}
assert Counter(r['selmer_dimension_printed']-2 for r in rows)=={1:15,2:25,3:14,5:1}
assert Counter(level for (level,d),sets in groups.items() if all(dim<5 for dim,_ in sets))=={23:21,31:11}
Path(sys.argv[2]).write_text(json.dumps(rows,indent=2)+'\n')
