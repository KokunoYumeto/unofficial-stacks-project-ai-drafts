#!/usr/bin/env python3
"""Check that the recorded integration and editorial programs reproduce TeX.

This uses only a temporary sibling tree; it never overwrites the deliverable.
"""
from pathlib import Path
import argparse
import difflib
import hashlib
import json
import shutil
import subprocess

p=argparse.ArgumentParser()
p.add_argument('--input',type=Path,required=True)
p.add_argument('--work',type=Path,required=True)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
trial=a.work.resolve()
trial.mkdir(parents=True,exist_ok=True)
link=trial/'input'
if not link.exists(): link.symlink_to(a.input.resolve(),target_is_directory=True)
package=trial/root.name
for sub in ['programs','reviews','chapter','program_outputs']:
    (package/sub).mkdir(parents=True,exist_ok=True)
for name in ['integrate_revision.py','final_editorial_pass.py']:
    shutil.copyfile(root/'programs'/name, package/'programs'/name)
for prefix in ['root','core','frobenius','singular']:
    for suffix in ['revision.tex','bibliography.bib']:
        name=prefix+'_'+suffix
        shutil.copyfile(root/'reviews'/name,package/'reviews'/name)
commands=[]
for name in ['integrate_revision.py','final_editorial_pass.py']:
    cmd=['python3',str(package/'programs'/name)]
    run=subprocess.run(cmd,capture_output=True,text=True,check=True)
    commands.append({'command':cmd,'stdout':run.stdout,'stderr':run.stderr})
comparisons={}
for name in ['stratifications.tex','stratifications.bib']:
    final=(root/'chapter'/name).read_bytes()
    regenerated=(package/'chapter'/name).read_bytes()
    comparisons[name]={'identical':final==regenerated,
        'final_sha256':hashlib.sha256(final).hexdigest(),
        'regenerated_sha256':hashlib.sha256(regenerated).hexdigest()}
    if final!=regenerated:
        diff=''.join(difflib.unified_diff(final.decode().splitlines(True),
                        regenerated.decode().splitlines(True),
                        fromfile='delivered/'+name,tofile='regenerated/'+name))
        (root/'program_outputs'/('reproduction_'+name+'.diff')).write_text(diff)
result={'commands':commands,'comparisons':comparisons,
        'PASS':all(x['identical'] for x in comparisons.values())}
(root/'program_outputs/reproduction.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
raise SystemExit(0 if result['PASS'] else 1)
