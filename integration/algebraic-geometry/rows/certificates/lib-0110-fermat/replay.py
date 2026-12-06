"""Run the five deposited Paper 09 calculations and independently count genus-two points.

Usage: python replay.py ORIGINAL_FIRST_RUN.zip OUTPUT.json
"""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile


def count_quadratic_points():
    def mul(x, y):
        a, b = x
        c, d = y
        return ((a*c+2*b*d) % 11, (a*d+b*c) % 11)
    def f(x):
        y = (1, 0)
        for _ in range(5):
            y = mul(y, x)
        return ((4*y[0]+1) % 11, 4*y[1] % 11)
    extension = list(product(range(11),repeat=2))
    base = [(v,0) for v in range(11)]
    counts = []
    for field in [base,extension]:
        roots = Counter(mul(w,w) for w in field)
        counts.append(1+sum(roots[f(u)] for u in field))
    assert counts == [13,103]
    return counts


def main():
    source, output = map(Path,sys.argv[1:])
    with ZipFile(source) as archive, tempfile.TemporaryDirectory() as td:
        d = Path(td)
        code, audits = d/'code',d/'audits'
        code.mkdir()
        audits.mkdir()
        files = [n for n in archive.namelist() if '09_finite_fermat_programs_v2/code/' in n and n.endswith('.py')]
        assert len(files)==5
        reruns = []
        for name in files:
            data=archive.read(name)
            path=code/Path(name).name
            path.write_bytes(data)
            r=subprocess.run([sys.executable,'-I','-S','-B',str(path)],cwd=d,capture_output=True,text=True,check=True)
            reruns.append(dict(source=name,sha256=sha256(data).hexdigest(),result=json.loads(r.stdout)))
    ff = count_quadratic_points()
    alphabet = (1,3,7,9)
    weights = [sorted({sum(x)%20 for x in product(alphabet,repeat=m)}) for m in range(1,5)]
    assert all(0 not in w for w in weights[:3]) and 0 in weights[3]
    output.write_text(json.dumps(dict(archived_programs=reruns,independent_F11_F121_counts=ff,
        tensor_exponents_mod20=weights,first_three_layers_have_no_fixed_weight=True,
        comparison='Complete mathematical claims in the five archived source programs and printed tables. The v2 frozen JSON manifest and reference file were omitted from all three recovered ZIPs.'),indent=2)+'\n')

if __name__=='__main__':
    main()
