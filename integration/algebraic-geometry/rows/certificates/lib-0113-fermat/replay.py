"""Reexecute the Fermat quotient arithmetic programs from the restored FERMAT_SECTIONS source return.

Usage: python replay.py FERMAT_SECTIONS_source_return.zip output.json
Dependencies: CPython, python-flint, SymPy and a C compiler.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

base = 'returns/FERMAT_SECTIONS/workbench/papers/quotients/'
with_output = ['check_quintic', 'check_septic', 'check_eleven', 'check_thirteen', 'eleven_rankone_certificate']
print_only = ['check_quintic_rational', 'check_thirtyone', 'check_thirtyseven', 'check_seventeen',
              'check_thirteen_partial', 'septic_residual_field_check', 'regular_seventeen_certificate',
              'quintic_class_number_check', 'septic_auxiliary_class_number_check',
              'quintic_residual_group_check', 'nineteen_canonical_check']

def run_all(archive):
    with TemporaryDirectory() as tmpdir, ZipFile(archive) as input_zip:
        work = Path(tmpdir)
        for member in input_zip.namelist():
            if not member.startswith(base):
                continue
            name = member[len(base):]
            if not name or '/' in name or name in ('.', '..'):
                continue
            if name.endswith(('.py', '.txt')):
                (work/name).write_bytes(input_zip.read(member))
        def run(name):
            script = work/(name+'.py')
            args = [sys.executable, str(script)]
            if name in with_output:
                args += ['--output', str(work/(name+'.new.json'))]
            r = subprocess.run(args, cwd=work, env=os.environ.copy(), capture_output=True, text=True, check=True)
            # Elapsed CPU time and run dates vary. Preserve the mathematical data.
            try:
                log = json.loads(r.stdout)
            except json.JSONDecodeError:
                log = r.stdout.strip().splitlines()
            if isinstance(log,dict):
                for key in ['seconds','completed_utc','created_utc','elapsed_seconds']:
                    log.pop(key,None)
            return name, {'source_sha256':sha256(script.read_bytes()).hexdigest(), 'output':log}
        with ThreadPoolExecutor(max_workers=4) as pool:
            entries = dict(pool.map(run,with_output+print_only))
        return {'source_subdirectory':base,'number_of_verified_scripts':len(entries),'verified':entries}

if __name__=='__main__':
    result=run_all(sys.argv[1])
    Path(sys.argv[2]).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
