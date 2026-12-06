#!/usr/bin/env python3
"""Replay all seven exact Voronoi programs from only the delivered inputs.

Usage: python run_release.py NEW_EMPTY_DIRECTORY
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

PROGRAMS = [
    'k12_survivor_certificate.py',
    'k12_survivor_boundary_certificate.py',
    'k12_survivor_coface_certificate.py',
    'k12_trimodular_classification_certificate.py',
    'k12_ternary_glue_certificate.py',
    'k12_ternary_coface_certificate.py',
    'k12_rank8_watson_certificate.py',
]
DATA = ['k12_ternary_glue_form_data.json', 'k12_ternary_coface_data.json']
src = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve()
if out.exists() and any(out.iterdir()):
    raise SystemExit('Replay directory must be empty')
out.mkdir(parents=True, exist_ok=True)
inputs = {}
for name in PROGRAMS + DATA:
    data = (src / name).read_bytes()
    (out / name).write_bytes(data)
    inputs[name] = hashlib.sha256(data).hexdigest()
started = datetime.now(timezone.utc).isoformat()

def run(name):
    command = [sys.executable, name]
    r = subprocess.run(command, cwd=out, text=True, capture_output=True)
    (out / (name + '.stdout.txt')).write_text(r.stdout)
    (out / (name + '.stderr.txt')).write_text(r.stderr)
    return {'program': name, 'command': command, 'returncode': r.returncode}

with ThreadPoolExecutor(max_workers=3) as pool:
    runs = list(pool.map(run, PROGRAMS))
outputs = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
           for p in sorted(out.iterdir()) if p.is_file() and p.name not in inputs}
record = {'started_utc': started,
          'finished_utc': datetime.now(timezone.utc).isoformat(),
          'inputs_sha256': inputs, 'runs': runs, 'outputs_sha256': outputs,
          'scope': 'Seven complete exact entrypoints; finite published classification coverage is a cited input.',
          'outcome': 'PASS' if all(r['returncode'] == 0 for r in runs) else 'FAIL'}
(out / 'REPLAY.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
if record['outcome'] != 'PASS':
    raise SystemExit(1)
