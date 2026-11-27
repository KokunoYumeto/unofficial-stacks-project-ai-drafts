#!/usr/bin/env python3
"""Create a new immutable checkpoint or final ZIP from this deliverable.

Checkpoint timing is controlled by the run ledger, not this program.
Only this directory is packaged; the supplied sources and earlier ZIPs
are outside it. Existing destination ZIPs are never overwritten.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED

p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
a=p.parse_args()
OUT=Path(__file__).resolve().parents[1]
target=a.output.resolve()
assert not target.exists(),'Refusing to overwrite an existing archive'
assert OUT not in target.parents,'Archive must be outside the payload'
files=sorted(x for x in OUT.rglob('*') if x.is_file() and x.name!='MANIFEST.sha256')
assert not any(x.suffix=='.zip' or x.is_symlink() for x in files)
receipt={'command':[sys.executable,*sys.argv],
         'archive_name':target.name,
         'payload_root':str(OUT),
         'scope':'New archive; no source-tree or earlier checkpoint copy; existing archives never overwritten.',
         'output':'The requested ZIP and its embedded MANIFEST.sha256.'}
(OUT/'outputs/package_build.json').write_text(json.dumps(receipt,indent=2)+'\n')
files=sorted(x for x in OUT.rglob('*') if x.is_file() and x.name!='MANIFEST.sha256')
manifest=''.join(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+str(x.relative_to(OUT))+'\n' for x in files)
(OUT/'MANIFEST.sha256').write_text(manifest)
files.append(OUT/'MANIFEST.sha256')
with ZipFile(target,'x',compression=ZIP_DEFLATED,compresslevel=9) as z:
    for x in sorted(files):z.write(x,str(x.relative_to(OUT)))
with ZipFile(target) as z:
    assert z.testzip() is None
    for line in z.read('MANIFEST.sha256').decode().splitlines():
        digest,name=line.split('  ',1)
        assert hashlib.sha256(z.read(name)).hexdigest()==digest,name
print(json.dumps({'archive':str(target),'files':len(files),'bytes':target.stat().st_size,
                  'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
                  'crc_and_manifest_verification':'PASS'},indent=2))
