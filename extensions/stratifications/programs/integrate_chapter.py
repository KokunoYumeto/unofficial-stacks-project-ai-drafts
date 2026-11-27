#!/usr/bin/env python3
"""Register the extension without changing any existing mathematical text.

Usage: python3 programs/integrate_chapter.py ../work/stacks chapter
The supplied baseline is commit a04446e. Operations are idempotent.
"""
import argparse
import difflib
import hashlib
import json
import re
import shutil
from pathlib import Path
from zipfile import ZipFile

ap = argparse.ArgumentParser()
ap.add_argument('stacks', type=Path)
ap.add_argument('chapter', type=Path)
ap.add_argument('--baseline-zip', type=Path,
                help='Optional original input ZIP for an exact baseline patch')
args = ap.parse_args()
stacks, chapter = args.stacks.resolve(), args.chapter.resolve()
patches, changed = [], []

def insert(path, before, after):
    p = stacks / path
    old = p.read_bytes()
    if after in old:
        return
    if old.count(before) != 1:
        raise SystemExit(f'Expected one baseline match in {path}')
    new = old.replace(before, after)
    p.write_bytes(new)
    patches.extend(difflib.unified_diff(
        old.decode().splitlines(keepends=True),
        new.decode().splitlines(keepends=True),
        fromfile='a/' + path, tofile='b/' + path))
    changed.append(path)

for file in ['Makefile', 'tags/Makefile']:
    insert(file, b'crystalline proetale relative-cycles',
           b'crystalline stratifications proetale relative-cycles')
insert('preamble.tex',
       b'\\externaldocument[crystalline-]{crystalline}',
       b'\\externaldocument[crystalline-]{crystalline}\r\n'
       b'\\externaldocument[stratifications-]{stratifications}')
insert('chapters.tex',
       b'\\item \\hyperref[crystalline-section-phantom]{Crystalline Cohomology}',
       b'\\item \\hyperref[crystalline-section-phantom]{Crystalline Cohomology}'
       b'\r\n\\item \\hyperref[stratifications-section-phantom]'
       b'{Stratifications and Infinitesimal Crystals}')

# The visible chapter list restarts enumerate for each subject group.
# Recompute its explicit resets from the actual preceding item count;
# insertion alone would otherwise duplicate 65 at Algebraic Spaces.
# Byte-based processing preserves the supplied CRLF line endings.
chapter_list = stacks / 'chapters.tex'
old_list = chapter_list.read_bytes()
item_count, resets_changed, new_lines = 0, [], []
for line in old_list.splitlines(keepends=True):
    match = re.fullmatch(
        rb'(\\setcounter\{enumi\}\{)([0-9]+)(\}\r?\n?)', line)
    if match:
        previous = int(match.group(2))
        if previous != item_count:
            resets_changed.append({'old': previous, 'new': item_count})
            line = (match.group(1) + str(item_count).encode()
                    + match.group(3))
    if line.startswith(b'\\item '):
        item_count += 1
    new_lines.append(line)
new_list = b''.join(new_lines)
if new_list != old_list:
    chapter_list.write_bytes(new_list)
    patches.extend(difflib.unified_diff(
        old_list.decode().splitlines(keepends=True),
        new_list.decode().splitlines(keepends=True),
        fromfile='a/chapters.tex', tofile='b/chapters.tex'))
    changed.append('chapters.tex')

# Keep the new chapter's bibliography separate from my.bib, including
# the optional tagged build. No tags are assigned by this program.
insert('Makefile', b'tags/tmp/my.bib: my.bib',
       b'tags/tmp/stratifications.bib: stratifications.bib\r\n'
       b'\tcp stratifications.bib tags/tmp/stratifications.bib\r\n\r\n'
       b'tags/tmp/my.bib: my.bib')
insert('Makefile', b'TAG_EXTRAS = tags/tmp/my.bib',
       b'TAG_EXTRAS = tags/tmp/stratifications.bib tags/tmp/my.bib')
insert('Makefile', b'# Creating bbl files',
       b'# Extension bibliography dependency.\r\n'
       b'stratifications.bar: stratifications.bib\r\n\r\n'
       b'# Creating bbl files')

for name in ['stratifications.tex', 'stratifications.bib']:
    target = stacks / name
    if not target.exists() or target.read_bytes() != (chapter / name).read_bytes():
        shutil.copyfile(chapter / name, target)
target = chapter / 'chapters.tex'
if not target.exists() or target.read_bytes() != chapter_list.read_bytes():
    shutil.copyfile(chapter_list, target)
patch_path = chapter / 'integration.patch'
if args.baseline_zip:
    # Read original registration bytes directly; do not extract or return
    # any unchanged source files. This also keeps later repairs from
    # replacing the full integration patch by a partial incremental diff.
    complete_patch = []
    with ZipFile(args.baseline_zip) as archive:
        for name in ['Makefile', 'tags/Makefile', 'preamble.tex', 'chapters.tex']:
            baseline = archive.read('stacks/' + name)
            current = (stacks / name).read_bytes()
            complete_patch.extend(difflib.unified_diff(
                baseline.decode().splitlines(keepends=True),
                current.decode().splitlines(keepends=True),
                fromfile='a/' + name, tofile='b/' + name))
    patch_bytes = ''.join(complete_patch).encode()
    if not patch_path.exists() or patch_path.read_bytes() != patch_bytes:
        patch_path.write_bytes(patch_bytes)
elif patches and not patch_path.exists():
    patch_path.write_bytes(''.join(patches).encode())
result = {
    'changed_registration_files': list(dict.fromkeys(changed)),
    'chapter_list_items': item_count,
    'chapter_list_resets_changed': resets_changed,
    'mathematical_baseline_files_changed': [],
    'scripts_functions': 'Chapter list is read from Makefile; no edit needed.',
    'fix_titles_refs': 'Not present in the supplied source; no file invented.',
    'chapter_sha256': hashlib.sha256(
        (chapter / 'stratifications.tex').read_bytes()).hexdigest(),
    'new_tags_assigned': 0,
}
print(json.dumps(result, indent=2))
