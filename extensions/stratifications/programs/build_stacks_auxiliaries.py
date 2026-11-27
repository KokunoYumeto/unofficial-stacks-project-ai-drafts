#!/usr/bin/env python3
"""Use the attached Stacks Makefile to generate original chapter auxiliaries.

Usage: python3 programs/build_stacks_auxiliaries.py --stacks /abs/work/stacks
       --engine /abs/pdflatex-local --log /abs/tmp/stacks-aux-build.log
"""
import argparse,json,subprocess,time
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--stacks',type=Path,required=True)
p.add_argument('--engine',type=Path,required=True)
p.add_argument('--log',type=Path,required=True)
a=p.parse_args();a.log.parent.mkdir(parents=True,exist_ok=True)
command=['make','-j1','FOO_LATEX='+str(a.engine)+' -interaction=nonstopmode -halt-on-error','default']
t=time.monotonic()
with a.log.open('w') as out:
    result=subprocess.run(command,cwd=a.stacks,stdout=out,stderr=subprocess.STDOUT)
receipt={'command':command,'cwd':str(a.stacks),'exit_code':result.returncode,
         'elapsed_seconds':round(time.monotonic()-t,3),
         'aux_count':len(list(a.stacks.glob('*.aux'))),'foo_count':len(list(a.stacks.glob('*.foo'))),
         'log':str(a.log)}
print(json.dumps(receipt,indent=2))
a.log.with_suffix('.receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
raise SystemExit(result.returncode)
