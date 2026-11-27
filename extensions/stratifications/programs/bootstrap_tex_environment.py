#!/usr/bin/env python3
"""Build a local pdfLaTeX environment without changing any source or TeX install.

Usage: python3 programs/bootstrap_tex_environment.py /absolute/scratch/runtime
The generated wrapper is runtime/pdflatex-local. The installed font-map text
is used only in scratch, never included in the deliverable ZIP.
"""
import argparse,hashlib,json,os,shlex,subprocess
from pathlib import Path

ap=argparse.ArgumentParser()
ap.add_argument('runtime',type=Path)
args=ap.parse_args()
rt=args.runtime.resolve()
rt.mkdir(parents=True,exist_ok=True)
(rt/'maps').mkdir(exist_ok=True)
for d in ('texmf-var','texmf-fonts','texmf-config','texmf-cache'):
    (rt/d).mkdir(exist_ok=True)
texdist=Path('/usr/share/texlive/texmf-dist')
texmf=Path('/usr/share/texmf')
selected=[texdist/'fonts/map/dvips/amsfonts'/x for x in
          ['cm.map','cmextra.map','euler.map','latxfont.map','symbols.map']]
selected += [texdist/'fonts/map/dvips'/x for x in
             ['xypic/xypic.map','rsfs/rsfs.map','wasy-type1/wasy.map',
              'dummy-space/dummy-space.map','pxfonts/pxfonts.map',
              'txfonts/txfonts.map','mathalpha/mathalpha.map']]
selected += [texmf/'fonts/map/dvips/lm/lm.map']
seen=set(); lines=[]; receipts=[]
for p in selected:
    if not p.exists():continue
    data=p.read_bytes()
    receipts.append({'path':str(p),'sha256':hashlib.sha256(data).hexdigest()})
    for line in data.decode('utf-8',errors='replace').splitlines():
        stripped=line.strip()
        if not stripped or stripped.startswith(('%','#')):continue
        key=stripped.split()[0]
        if key in seen:continue
        seen.add(key);lines.append(line)
(rt/'maps/pdftex.map').write_text('\n'.join(lines)+'\n')
env_updates={'TEXMFCNF':str(texdist/'web2c'),
 'TEXMF':'{'+str(texdist)+','+str(texmf)+'}',
 'TEXFORMATS':str(rt)+'//:',
 'TEXFONTMAPS':str(rt/'maps')+'//:'+str(texdist/'fonts/map')+'//:'+str(texmf/'fonts/map')+'//',
 'TEXMFVAR':str(rt/'texmf-var'),'VARTEXFONTS':str(rt/'texmf-fonts'),
 'TEXMFCONFIG':str(rt/'texmf-config'),'TEXMFCACHE':str(rt/'texmf-cache')}
env=os.environ|env_updates
command=['pdftex','-ini','-etex','-interaction=nonstopmode','-halt-on-error',
         '-output-directory='+str(rt),'-jobname=pdflatex','-progname=pdflatex','pdflatex.ini']
# Rebuilding is deterministic relative to the installed TeX sources. It does
# not depend on any inherited .fmt from an earlier work session.
r=subprocess.run(command,env=env,capture_output=True,text=True)
(rt/'format-build.log').write_text(r.stdout+r.stderr)
if r.returncode:raise SystemExit('Format build failed: '+str(rt/'format-build.log'))
wrapper=rt/'pdflatex-local'
wrapper.write_text('#!/bin/sh\n'+''.join('export '+k+'='+shlex.quote(v)+'\n' for k,v in env_updates.items())+
                  'exec /usr/bin/pdftex -fmt=pdflatex -progname=pdflatex "$@"\n')
wrapper.chmod(0o755)
receipt={'format_command':command,'format_exit':r.returncode,
         'wrapper':str(wrapper),'environment':env_updates,
         'map_entries':len(lines),'font_maps':receipts}
(rt/'bootstrap-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'status':'PASS','wrapper':str(wrapper),'map_entries':len(lines),
                  'receipt':str(rt/'bootstrap-receipt.json')},indent=2))
