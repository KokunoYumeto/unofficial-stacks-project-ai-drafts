#!/usr/bin/env python3
"""Integrate only registration changes and build using the pinned Makefile.

Usage: python programs/build_chapter.py --input ../input --work ../work/stacks
The input tree remains read-only. The attached bootstrap is reused by address,
not redistributed as an unchanged duplicate.
"""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

p = argparse.ArgumentParser()
p.add_argument('--input', type=Path, required=True)
p.add_argument('--work', type=Path, required=True)
p.add_argument('--prepare-only', action='store_true')
a = p.parse_args()
inp, wrk = a.input.resolve(), a.work.resolve()
package = Path(__file__).resolve().parents[1]
chapter = package / 'chapter'
logs = package / 'program_outputs'
logs.mkdir(exist_ok=True)
if not wrk.exists():
    shutil.copytree(inp / 'stacks', wrk)
baseline = inp / 'stacks'
changes = {}
for name in ['Makefile', 'tags/Makefile']:
    old = (baseline / name).read_text()
    new = old.replace('crystalline proetale relative-cycles',
                      'crystalline stratifications proetale relative-cycles')
    if name == 'Makefile':
        new = new.replace('# Creating bbl files',
            '# Extension bibliography, kept separate from my.bib.\n'
            'stratifications.bar: stratifications.bib\n\n# Creating bbl files')
        new = new.replace('TAG_EXTRAS = tags/tmp/my.bib',
            'TAG_EXTRAS = tags/tmp/stratifications.bib tags/tmp/my.bib')
        new = new.replace('tags/tmp/my.bib: my.bib',
            'tags/tmp/stratifications.bib: stratifications.bib\n'
            '\tcp stratifications.bib tags/tmp/stratifications.bib\n\n'
            'tags/tmp/my.bib: my.bib')
    changes[name] = new
old = (baseline / 'preamble.tex').read_text()
changes['preamble.tex'] = old.replace(
    r'\externaldocument[crystalline-]{crystalline}',
    r'\externaldocument[crystalline-]{crystalline}' + '\n' +
    r'\externaldocument[stratifications-]{stratifications}')
old = (baseline / 'chapters.tex').read_text()
new = old.replace(
    r'\item \hyperref[crystalline-section-phantom]{Crystalline Cohomology}',
    r'\item \hyperref[crystalline-section-phantom]{Crystalline Cohomology}' + '\n' +
    r'\item \hyperref[stratifications-section-phantom]'
    r'{Stratifications and Infinitesimal Crystals}')
lines, count = [], 0
for line in new.splitlines():
    if re.fullmatch(r'\\setcounter\{enumi\}\{\d+\}', line):
        line = r'\setcounter{enumi}{' + str(count) + '}'
    if line.startswith(r'\item '):
        count += 1
    lines.append(line)
changes['chapters.tex'] = '\n'.join(lines) + '\n'
patch = []
for name, new in changes.items():
    old = (baseline / name).read_text()
    dest = wrk / name
    if not dest.exists() or dest.read_text() != new:
        dest.write_text(new)
    patch.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                    fromfile='a/' + name, tofile='b/' + name))
(chapter / 'chapters.tex').write_text(changes['chapters.tex'])
(chapter / 'integration.patch').write_text(''.join(patch))
for name in ['stratifications.tex', 'stratifications.bib']:
    if not (wrk / name).exists() or (wrk / name).read_bytes() != (chapter / name).read_bytes():
        shutil.copyfile(chapter / name, wrk / name)
runtime = wrk.parent / 'tex-runtime'
receipt = runtime / 'bootstrap-receipt.json'
if not receipt.exists():
    bootstrap = inp / 'previous/STACKS_EXT_01_final/programs/bootstrap_tex_environment.py'
    subprocess.run(['python3', str(bootstrap), str(runtime)], check=True)
env = os.environ | json.loads(receipt.read_text())['environment']
engine = str(runtime / 'pdflatex-local') + ' -interaction=nonstopmode -halt-on-error'
command = ['make', '-j1', 'FOO_LATEX=' + engine, 'PDFLATEX=' + engine,
           'stratifications.pdf']
if not a.prepare_only:
    with (logs / 'make.log').open('w') as log:
        done = subprocess.run(command, cwd=wrk, env=env, stdout=log, stderr=subprocess.STDOUT)
    if done.returncode:
        raise SystemExit('Make failed; see program_outputs/make.log')
    for suffix in ['pdf', 'log', 'bbl', 'blg']:
        shutil.copyfile(wrk / ('stratifications.' + suffix),
                        chapter / ('stratifications.' + suffix))
unchanged_math = []
for src in baseline.glob('*.tex'):
    if src.name not in changes:
        if src.read_bytes() != (wrk / src.name).read_bytes():
            raise SystemExit('Unexpected original source edit: ' + src.name)
        unchanged_math.append(src.name)
meta = {'command': command, 'cwd': str(wrk), 'registration_files': list(changes),
        'original_mathematical_tex_files_verified_unchanged': len(unchanged_math),
        'original_bibliography_unchanged': (baseline/'my.bib').read_bytes()==(wrk/'my.bib').read_bytes(),
        'original_tag_registry_unchanged': (baseline/'tags/tags').read_bytes()==(wrk/'tags/tags').read_bytes(),
        'chapter_sha256': hashlib.sha256((chapter/'stratifications.tex').read_bytes()).hexdigest(),
        'new_tags_assigned': 0, 'prepare_only': a.prepare_only}
(logs / 'build_receipt.json').write_text(json.dumps(meta, indent=2) + '\n')
print(json.dumps(meta, indent=2))
