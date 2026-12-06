"""Regenerate the signed quaternion census using vectorized, exact arithmetic."""
import ast, json, os, re, subprocess, sys, shutil, hashlib
from pathlib import Path
import numpy as np
from compact import adapt_file

def main(source,work):
    s,w=map(Path,(source,work));c=w/'code';d=w/'notes/reproduced/quaternion_surface';c.mkdir(parents=True,exist_ok=True);d.mkdir(parents=True,exist_ok=True)
    gen='modular_quaternion_class2'
    text=(s/(gen+'.py')).read_text(); nodes=ast.parse(text).body
    lines=text.splitlines(keepends=True)
    vector_ops={
        'wedgeM':'''def wedgeM(M):
    lo,hi=np.triu_indices(9,1)
    return (M[lo[:,None],lo] * M[hi[:,None],hi] - M[lo[:,None],hi] * M[hi[:,None],lo]) % 3
''',
        'act':'''def act(M,C):
    k=M.tobytes()
    if k not in cache:cache[k]=(wedgeM(M),minv(M))
    u,v=cache[k]; x=lift(C)
    value=(u@x@v)%3
    return project(value.reshape(len(x),dim))
'''}
    for node in sorted((n for n in nodes if isinstance(n,ast.FunctionDef) and n.name in vector_ops),key=lambda n:-n.lineno):
        lines[node.lineno-1:node.end_lineno]=[vector_ops[node.name]]
    (d/(gen+'.py')).write_text(''.join(lines))
    adapt_file(d/(gen+'.py'),'quaternion')
    for name,dst in [('modular_quaternion_surface',d),('verify_quaternion_affine_census',c),('check_finite_cm_parity_bridge',c)]:
        shutil.copyfile(s/(name+'.py'),dst/(name+'.py'))
    digest={}; env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    for name,dst in [('modular_quaternion_surface',d),(gen,d),('verify_quaternion_affine_census',c),('check_finite_cm_parity_bridge',c)]:
        with (w/(name+'.log')).open('w') as out:
            subprocess.run([sys.executable,dst/(name+'.py')],check=True,stdout=out,stderr=subprocess.STDOUT,env=env)
        digest[name]={'original_program':hashlib.sha256((s/(name+'.py')).read_bytes()).hexdigest()}
        if name!='verify_quaternion_affine_census':
            orig=json.loads((s/(name+'.json')).read_text());out=json.loads((dst/(name+'.json')).read_text());assert out==orig,name
            digest[name]['original_results']=hashlib.sha256((s/(name+'.json')).read_bytes()).hexdigest()
        print(name,'passed',flush=True)
    table=json.loads((d/'independent_affine_census.json').read_text())
    assert sum(i['solutions'] for i in table)==486 and len(table)==36
    digest['affine_census']={'vectors_tested':36*3**8,'solution_count':486,'survivor_matrices':[i['matrix'] for i in table if i['solutions']]}
    (w/'summary.json').write_text(json.dumps(digest,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main(*sys.argv[1:3])
