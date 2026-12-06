#!/usr/bin/env python3
from pathlib import Path
import subprocess,concurrent.futures,json,hashlib,time
R=Path(__file__).resolve().parent.parent;O=R/'outputs/positive_corners'
subprocess.run(['g++','-O3','-std=c++17',str(R/'code/positive_corners.cpp'),'-o',str(O/'positive_corners')],check=True)
jobs=[(2,2,n) for n in range(5,9)]+[(r,c,n) for r,c in [(2,3),(3,2)] for n in [7,8]]
def run(job):
 r,c,n=job;p=O/f'r{r}_c{c}_n{n}';result=subprocess.run([str(O/'positive_corners'),str(r),str(c),str(n),str(p)],capture_output=True,text=True)
 p.with_suffix('.stdout').write_text(result.stdout);p.with_suffix('.stderr').write_text(result.stderr)
 if result.returncode:raise RuntimeError((job,result.returncode,result.stderr))
 d=json.loads(result.stdout);d['digests']={suffix:hashlib.sha256(p.with_suffix(suffix).read_bytes()).hexdigest() for suffix in ['.all.tsv','.positive.tsv']};d['source_sha256']=hashlib.sha256((R/'code/positive_corners.cpp').read_bytes()).hexdigest();p.with_suffix('.complete.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d),flush=True);return d
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:rs=list(e.map(run,jobs))
(O/'complete.json').write_text(json.dumps({'status':'COMPLETE','families':rs,'positive_counts':{str(n):sum(x['positive_H2_mod_65521'] for x in rs if x['order']==n) for n in range(5,9)}},indent=2)+'\n')
