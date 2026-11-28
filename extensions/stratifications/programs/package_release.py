#!/usr/bin/env python3
"""Package this run, enforcing the requested checkpoint interval.

No checkpoint is overwritten. The manifest hashes the exact archived bytes.
"""
from pathlib import Path
import argparse
import datetime as dt
import hashlib
import json
import zipfile

START=dt.datetime.fromisoformat('2026-11-27T23:23:46.139588+00:00')
p=argparse.ArgumentParser()
mode=p.add_mutually_exclusive_group(required=True)
mode.add_argument('--checkpoint-sequence',type=int)
mode.add_argument('--final',action='store_true')
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
now=dt.datetime.now(dt.timezone.utc)
if a.checkpoint_sequence is not None:
    n=a.checkpoint_sequence
    if n<1: raise SystemExit('Checkpoint sequence must be positive.')
    due=START+dt.timedelta(minutes=45*n)
    if now<due: raise SystemExit('Checkpoint is not yet due: '+due.isoformat())
    name=f'STACKS_EXT_01_LIBRARY_checkpoint_{n:02d}.zip'
else:
    name='STACKS_EXT_01_LIBRARY_final.zip'
dest=root.parent/name
if dest.exists(): raise SystemExit('Refusing to overwrite existing release: '+str(dest))
files={}
for path in sorted(root.rglob('*')):
    if not path.is_file() or '__pycache__' in path.parts: continue
    rel=path.relative_to(root)
    if rel.name=='MANIFEST.sha256' or path.suffix in {'.zip','.pyc'}: continue
    if path.suffix.lower()=='.pdf' and rel.as_posix()!='chapter/stratifications.pdf':
        raise SystemExit('Unexpected PDF in package: '+str(rel))
    data=path.read_bytes()
    files[rel.as_posix()]=data
manifest=''.join(hashlib.sha256(data).hexdigest()+'  '+name+'\n'
                 for name,data in files.items())
(root/'MANIFEST.sha256').write_text(manifest)
files['MANIFEST.sha256']=manifest.encode()
with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for rel,data in files.items(): z.writestr(root.name+'/'+rel,data)
with zipfile.ZipFile(dest) as z:
    bad=z.testzip()
    if bad: raise SystemExit('ZIP integrity error: '+bad)
receipt={'file':str(dest),'created_at_utc':now.isoformat(),
         'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),
         'bytes':dest.stat().st_size,'archived_files':len(files),
         'checkpoint_sequence':a.checkpoint_sequence,
         'zip_integrity':'PASS'}
receipt_path=root.parent/'work'/(dest.stem+'_package_receipt.json')
receipt_path.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
