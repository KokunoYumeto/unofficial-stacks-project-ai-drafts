"""Extract the supplied program, run it in isolation, and check its finite outputs."""
from datetime import date
from hashlib import sha256
from itertools import combinations
import json
from math import comb, factorial
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
original = here.parent / 'code' / 'recompute.py'
if original.is_file():
    source = original.read_bytes()
else:
    units = here.parents[2] / 'units' / 'UNITS.jsonl'
    unit = next(json.loads(line) for line in units.open() if '"E:SA20:120122-exact-diagnostics"' in line and json.loads(line).get('id') == 'E:SA20:120122-exact-diagnostics')
    source = re.search(r'```python\n(.*?)```', unit['proof'], re.S)[1].encode()
assert sha256(source).hexdigest() == 'd17617721ac6e0216e352c888b075f841cce66ba45ca74130bbeea4cb9ae2448'
with TemporaryDirectory() as location:
    work = Path(location)
    (work / 'code').mkdir()
    (work / 'outputs').mkdir()
    program = work / 'code' / 'recompute.py'
    program.write_bytes(source)
    summary = json.loads(subprocess.check_output([sys.executable, program]))
    raw = (work / 'outputs' / 'recompute.json').read_bytes()
report = json.loads(raw)
assert summary['diagnostics'] == len(report) == 25
assert sha256(raw).hexdigest() == '0f89c2cf9f26094be94f4ea87986b8cce90c152bb6655835e87b519fc489456c'

def insert_pairings(n):
    if n == 0:
        yield []
        return
    for old in insert_pairings(n - 1):
        for endpoint in range(2*n-1):
            def shifted(value):
                return value + (value >= endpoint)
            yield [(shifted(a),shifted(b)) for a,b in old] + [(endpoint,2*n-1)]

def orbit_count(perm):
    visited = set()
    count = 0
    for value in range(len(perm)):
        if value in visited:
            continue
        count += 1
        while value not in visited:
            visited.add(value)
            value = perm[value]
    return count

rows = []
for n in range(1,7):
    planar = total = 0
    for pairs in insert_pairings(n):
        total += 1
        crossing = any((a < c < b) != (a < d < b) for (a,b),(c,d) in combinations(pairs,2))
        perm = [None]*(2*n)
        for a,b in pairs:
            perm[a] = (b+1)%(2*n)
            perm[b] = (a+1)%(2*n)
        assert (not crossing) == (orbit_count(perm)==n+1)
        planar += not crossing
    assert total == factorial(2*n)//(2**n*factorial(n))
    assert planar == comb(2*n,n)//(n+1)
    rows.append([total,planar])
assert rows == [[r['matchings'],r['noncrossing']] for r in report['152_fixed_contour_matching_diagnostic']['rows']]
assert sum(row[0] for row in rows) == 11464
assert report['152_printed_date']['ordinal'] == (date(1982,5,19)-date(1982,1,1)).days+1
assert report['122_limit_counterexample']['finite_field_orders'] == {'3':2,'5':4,'7':3,'11':10}
assert report['120_rotation_diagram']['orders'] == [{'c':'0','order':4},{'c':'1/2','order':6}]
assert report['136_euler_parity'][0]['euler_abs'] == -2
assert report['16_Lefschetz_degree']['test']['degree_of_input'] != report['16_Lefschetz_degree']['test']['k']
print(json.dumps(dict(source_sha256=sha256(source).hexdigest(),output_sha256=sha256(raw).hexdigest(),diagnostics=len(report),matchings_and_planar=rows,orders=[2,4,3,10],signed_euler_at_genus_zero=-2,lefschetz_test_input_degree=2,lefschetz_test_k=1), indent=2))
