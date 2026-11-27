#!/usr/bin/env python3
"""Re-execute the five exact arithmetic checks and retain exact outputs."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]
dest=OUT/'outputs/reexecuted';dest.mkdir(parents=True,exist_ok=True)
names=['check_descent_identities','independent_counterexample_checks',
       'node_cusp_counterexample_checks','frobenius_and_cusp_checks',
       'check_completion_erratum']
receipts=[]
for name in names:
    p=OUT/'programs'/f'{name}.py'
    command=[sys.executable,str(p)]
    r=subprocess.run(command,cwd=OUT.parent,capture_output=True,text=True)
    (dest/f'{name}.json').write_text(r.stdout)
    assert r.returncode==0,(name,r.stderr)
    data=json.loads(r.stdout)
    receipts.append({'program':'programs/'+p.name,'command':command,
        'cwd':str(OUT.parent),'exit_code':r.returncode,
        'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
        'stdout':'outputs/reexecuted/'+name+'.json','stderr':r.stderr,
        'stdout_sha256':hashlib.sha256(r.stdout.encode()).hexdigest()})
# Exact smallest counterexample to the exponent n in the proof of0H82:
# R=F_2, I=0, n=1, N=F_2; the kernel in R direct-sum N is (epsilon).
def mult(x,y):
    return ((x[0]*y[0])%2,(x[0]*y[1]+x[1]*y[0])%2)
epsilon=(0,1)
assert epsilon!=(0,0) and mult(epsilon,epsilon)==(0,0)
result={'checker':'GPT-6 Astra Pro at effort not exposed, run STACKS_EXT_01, /root',
        'runs':receipts,
        'nilpotence_exponent_erratum_0H82':{'n':1,'epsilon':epsilon,
          'epsilon_squared':mult(epsilon,epsilon),'printed_power_n_is_nonzero':True,
          'corrected_power_n_plus_1_is_zero':True},
        'scope':'Exact finite arithmetic and symbolic identities; universal proof statements are checked in the chapter and reviews, not formally verified by this runner.',
        'outcome':'PASS'}
print(json.dumps(result,indent=2))
