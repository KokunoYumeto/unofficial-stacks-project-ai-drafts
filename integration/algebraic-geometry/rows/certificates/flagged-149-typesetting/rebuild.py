"""Rebuild the deposited paper from its TeX without modifying the distribution or input."""
import argparse,hashlib,json,os,shutil,subprocess
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('--engine',choices=('lualatex','xelatex'),default='lualatex')
parser.add_argument('--source',type=Path,default=Path('restore/reading-newly-recovered/flagged149'))
parser.add_argument('--build-dir',type=Path,default=Path('/tmp/integrated-cote149-rebuild'))
options=parser.parse_args()
engine=options.engine
source=options.source.resolve()
base=options.build_dir.resolve()
if not (source/'FLAGGED_149_paper.tex').is_file():
    parser.error('The source directory must contain the recovered principal TeX file.')
binary='luahbtex' if engine=='lualatex' else 'xetex'
base.mkdir(exist_ok=True)
def indexed(root,target):
    target.mkdir(exist_ok=True)
    for child in root.iterdir():
        link=target/child.name
        if child.name!='ls-R' and not os.path.lexists(link):link.symlink_to(child)
    with (target/'ls-R').open('w') as f:
        f.write('% ls-R -- filename database for kpathsea; do not change this line.\n')
        for folder,dirs,names in os.walk(root):
            sub=Path(folder).relative_to(root)
            f.write('\n'+('.' if str(sub)=='.' else './'+str(sub))+':\n')
            f.write('\n'.join(sorted(dirs+names))+'\n')
dist=base/'dist'; other=base/'other'; local=base/'local'; var=base/'var'
indexed(Path('/usr/share/texlive/texmf-dist'),dist)
indexed(Path('/usr/share/texmf'),other)
for folder in [local,var]:folder.mkdir(exist_ok=True)
language=local/'tex/generic/config'; language.mkdir(parents=True,exist_ok=True)
for ext in ['dat','def','dat.lua']:
    origin={'dat':'us','def':'us.def','dat.lua':'us.lua'}[ext]
    shutil.copyfile(dist/('tex/generic/config/language.'+origin),language/('language.'+ext))
env={**os.environ,'TEXMFCNF':str(dist/'web2c'),'TEXMFDIST':str(dist),'TEXMFDEBIAN':str(other),'TEXMFVAR':str(var),'TEXMFSYSVAR':str(var),'TEXMFHOME':str(local),'TEXMF':f'{{{local},{var},!!{other},!!{dist}}}','TEXMFDBS':f'{{!!{other},!!{dist}}}','TEXMFCACHE':str(var),'FONTCONFIG_PATH':'/etc/fonts'}
def run(args,work,log):
    with (base/log).open('w') as stream:
        rc=subprocess.run(args,cwd=work,env=env,stdout=stream,stderr=subprocess.STDOUT).returncode
    if rc:
        lines=(base/log).read_text(errors='replace').splitlines()
        raise RuntimeError((args,rc,'\n'.join(lines[-22:])))
formats=var/'web2c'/binary;formats.mkdir(parents=True,exist_ok=True)
if not (formats/(engine+'.fmt')).is_file():
    options=['-etex'] if engine=='xelatex' else []
    run(['/usr/bin/'+binary,'--ini',*options,'--interaction=nonstopmode','--halt-on-error','--jobname='+engine,'--progname='+engine,engine+'.ini'],formats,engine+'-format-output.txt')
work=base/('paper' if engine=='lualatex' else 'paper-'+engine);shutil.copytree(source,work,dirs_exist_ok=True);stem='FLAGGED_149_paper'
latex_command=[engine,'--halt-on-error','--interaction=nonstopmode',stem+'.tex']
for i,cmd in enumerate([latex_command,['/usr/bin/bibtex.original',stem],latex_command,latex_command]):
    run(cmd,work,engine+'-paper-pass-'+str(i)+'.txt')
for i in range(4,10):
    log=(work/(stem+'.log')).read_text(errors='replace')
    if 'Label(s) may have changed' not in log and 'Rerun to get' not in log:
        break
    run(latex_command,work,engine+'-paper-pass-'+str(i)+'.txt')
else:
    raise RuntimeError('Cross-references did not stabilize.')
assert 'There were undefined references' not in (work/(stem+'.log')).read_text(errors='replace')
pdf=work/(stem+'.pdf')
print(json.dumps({'file':str(pdf),'size':pdf.stat().st_size,'sha256':hashlib.file_digest(pdf.open('rb'),'sha256').hexdigest(),'info':subprocess.check_output(['pdfinfo',str(pdf)],text=True)}))
