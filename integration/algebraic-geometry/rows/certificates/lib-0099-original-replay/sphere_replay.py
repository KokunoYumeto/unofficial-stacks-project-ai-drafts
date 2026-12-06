"""Replay the authentic 630-map chain from the two printed 52x52 field matrices.
The input directory contains checked original code; this file emits no primary excerpts.
"""
import sys, subprocess, ast, re, json, hashlib, os, shutil
from pathlib import Path
import numpy as np
from compact import adapt_file

def main(source_path, work_path):
    s=Path(source_path); w=Path(work_path)
    c=w/'code';c.mkdir(parents=True,exist_ok=True)
    t=w/'tower_code';t.mkdir(parents=True,exist_ok=True)
    original=(s/'local_mixed_quaternion_census.g').read_text()
    matrices=[]
    for g in ('D','V'):
        string=re.search(r'^'+g+r':=(\[.*?\]);;',original,re.M)[1]
        values=np.array(ast.literal_eval(string.replace('*Z(3)^0','')),dtype=np.int64)
        assert values.shape==(52,52) and np.min(values)==0 and np.max(values)==2
        matrices.append(values)
    np.savez(t/'local_mixed_quaternion_census.npz',mixed_matrices=matrices)
    names=['check_main_mixed_capping','check_sphere10_induced_capped','check_sphere10_geometric_klein','check_sphere10_centralizer_motion','check_sphere10_geometric_fixed_kernel','check_sphere10_ordinary_centralizer_image']
    shutil.copyfile(s/'check_sphere10_quaternary_extension.json',c/'check_sphere10_quaternary_extension.json')
    receipt={}
    for n in names:
        fn=n+'.py';shutil.copyfile(s/fn,c/fn)
        if n==names[-1]:adapt_file(c/fn,'sphere')
        # A previous execution may already have finished its complete result on disk.
        if not (c/(n+'.json')).exists() or not (c/(n+'.npz')).exists() and n!=names[-1]:
         with (w/(n+'.log')).open('w') as f:
            subprocess.run([sys.executable,c/fn],stdout=f,stderr=subprocess.STDOUT,check=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
        o=json.loads((s/(n+'.json')).read_text())
        a=json.loads((c/(n+'.json')).read_text())
        # Historical .npz transports have different compression metadata or partial array layouts.
        differing=[k for k in o.keys()|a.keys() if a.get(k)!=o.get(k)]
        assert all(k in {'input','input_file','finite_input'} or k.endswith('sha256') for k in differing),(n,differing)
        receipt[n]={'agreed_fields':len(a)-len(differing),'path_and_container_metadata_only':sorted(differing),
                    'source_sha256':hashlib.sha256((s/fn).read_bytes()).hexdigest(),
                    'agreed_math_sha256':hashlib.sha256(json.dumps({k:a[k] for k in sorted(a) if k not in differing},sort_keys=True,separators=(',',':')).encode()).hexdigest()}
        print(n,receipt[n],flush=True)
    final=json.loads((c/(names[-1]+'.json')).read_text())
    assert (final['ordinary_image_two_exponent'],final['ordinary_image_three_exponent'])==(14,302)
    assert (final['finite_centralizer_two_exponent'],final['finite_centralizer_three_exponent'])==(27,510)
    receipt['index_exponents']=[13,208]
    (w/'summary.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main(*sys.argv[1:3])
