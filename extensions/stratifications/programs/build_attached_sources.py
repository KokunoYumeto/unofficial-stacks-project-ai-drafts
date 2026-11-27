#!/usr/bin/env python3
"""Compile unmodified attached primary-source TeX into scratch for locators.

Usage: python3 programs/build_attached_sources.py --attached /abs/work/sources
       --scratch /abs/tmp/source-builds --engine /abs/pdflatex-local
       --select jiang bzn tz yang jmm --passes 2
No source copy, extraction, or PDF produced here belongs in a returned ZIP.
"""
import argparse,concurrent.futures,hashlib,json,re,shutil,subprocess
from pathlib import Path
ap=argparse.ArgumentParser()
ap.add_argument('--attached',type=Path,required=True)
ap.add_argument('--scratch',type=Path,required=True)
ap.add_argument('--engine',type=Path,required=True)
ap.add_argument('--select',nargs='+',default=['jiang','bzn','tz'])
ap.add_argument('--passes',type=int,default=2)
args=ap.parse_args()
items={'jiang':('jiang_2303.16083','report.tex'),
       'bzn':('ben-zvi_nevins_math0212094v3','main.tex'),
       'tz':('tonini_zhang_1605.01332v2','Tannakian_Gerbes.tex'),
       'yang':('yang_2110.03100v2','ms.tex'),
       'jmm':('jeffries_mallory_miller_pollitz_quinlan-gallego_2610.23778v2','DDO_arxiv.tex')}
args.scratch.mkdir(parents=True,exist_ok=True)
def build(key):
    folder,name=items[key]
    src=args.attached/folder
    dst=args.scratch/key
    dst.mkdir(exist_ok=True)
    for p in src.iterdir():
        if p.is_file() and p.suffix in ('.tex','.sty','.bbl','.bib'):
            shutil.copy2(p,dst/p.name)
    source=src/name
    commands=[];last='';rc=None
    for n in range(1,args.passes+1):
        cmd=[str(args.engine),'-interaction=nonstopmode','-halt-on-error',name]
        commands.append(cmd)
        run=subprocess.run(cmd,cwd=dst,text=True,capture_output=True)
        last=run.stdout+run.stderr;rc=run.returncode
        (dst/f'build-{n}.log').write_text(last)
        if rc:break
    pdf=dst/Path(name).with_suffix('.pdf')
    pages=None
    if pdf.exists():
        info=subprocess.run(['pdfinfo',str(pdf)],capture_output=True,text=True).stdout
        m=re.search(r'^Pages:\s+(\d+)',info,re.M)
        pages=int(m.group(1)) if m else None
    return {'key':key,'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'scratch_directory':str(dst),'commands':commands,'exit_code':rc,
            'errors':[line for line in last.splitlines() if line.startswith('!')][:8],
            'pdf':str(pdf) if pdf.exists() else None,'pages':pages}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    results=list(pool.map(build,args.select))
(args.scratch/'build-receipts.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
