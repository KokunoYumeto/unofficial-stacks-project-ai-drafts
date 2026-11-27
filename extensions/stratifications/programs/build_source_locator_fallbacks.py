#!/usr/bin/env python3
"""Reproducible scratch locator builds for attached Jiang and Tonini--Zhang.

These preserve mathematical text. Missing packages are omitted only in scratch;
EC TFM metrics are retained while outlines are supplied by the separate alias
script. Tonini--Zhang's omitted mathabx can affect symbol appearance/metrics, so
its PDF is a documented locator aid, not an asserted original publisher PDF.

Usage: python3 programs/build_source_locator_fallbacks.py --attached /abs/sources
       --scratch /abs/tmp/source-builds --engine /abs/pdflatex-local
"""
import argparse,concurrent.futures,hashlib,json,re,shutil,subprocess
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--attached',type=Path,required=True)
p.add_argument('--scratch',type=Path,required=True)
p.add_argument('--engine',type=Path,required=True)
a=p.parse_args()
items={'jiang':('jiang_2303.16083','report.tex',{'report.tex':['siunitx']}),
       'tz':('tonini_zhang_1605.01332v2','Tannakian_Gerbes.tex',
             {'Tannakian_Gerbes.tex':['mathabx','bbm','stmaryrd'],
              'packages_and_functions.for_preamble.tex':['mathtext']})}
def run(key):
    folder,main,patches=items[key];src=a.attached/folder;dst=a.scratch/key
    dst.mkdir(parents=True,exist_ok=True)
    inputs=[]
    for f in src.iterdir():
        if f.is_file() and f.suffix in ('.tex','.sty','.bbl','.bib'):
            shutil.copy2(f,dst/f.name)
            inputs.append({'path':str(f),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
    for name,packages in patches.items():
        f=dst/name;content=f.read_text()
        for package in packages:
            needle='\\usepackage{'+package+'}'
            if needle not in content:raise RuntimeError('missing expected package '+needle)
            content=content.replace(needle,'% Scratch locator build: unavailable '+package+' omitted.')
        f.write_text(content)
    commands=[];exits=[]
    for n in range(1,4):
        cmd=[str(a.engine),'-interaction=nonstopmode','-halt-on-error',main]
        commands.append(cmd)
        r=subprocess.run(cmd,cwd=dst,capture_output=True,text=True)
        (dst/f'locator-build-{n}.log').write_text(r.stdout+r.stderr)
        exits.append(r.returncode)
        if r.returncode:break
    pdf=dst/Path(main).with_suffix('.pdf')
    info=subprocess.run(['pdfinfo',str(pdf)],capture_output=True,text=True).stdout if pdf.exists() else ''
    m=re.search(r'^Pages:\s+(\d+)',info,re.M)
    return {'key':key,'original_inputs':inputs,'source_copies_changed_only_in_scratch':patches,
            'glyph_outline_substitution':'installed EC TFM metrics + Latin Modern Type1 outlines',
            'commands':commands,'exit_codes':exits,'pages':int(m.group(1)) if m else None,
            'scratch_pdf':str(pdf),'scratch_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest() if pdf.exists() else None,
            'status':'locator aid; mathematical source unchanged, omitted packages disclosed'}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    results=list(pool.map(run,items))
(a.scratch/'fallback-build-receipts.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
