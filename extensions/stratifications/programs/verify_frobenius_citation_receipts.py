#!/usr/bin/env python3
"""Verify citation coverage and source identity, not mathematical correctness."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


p = argparse.ArgumentParser()
p.add_argument('--chapter', required=True, type=Path)
p.add_argument('--bibliography', required=True, type=Path)
p.add_argument('--stacks', required=True, type=Path)
p.add_argument('--receipts', required=True, type=Path)
p.add_argument('--published-receipts', required=True, type=Path)
p.add_argument('--source-root', required=True, type=Path)
a = p.parse_args()

chapter = a.chapter.read_text()
bib = a.bibliography.read_text()
segment = chapter.split(r'\section{Relative Frobenius}', 1)[1]
segment = segment.split(r'\section{Failures of faithfulness}', 1)[0]
used = set(re.findall(
    r'\\ref\{((?:algebra|descent|varieties|morphisms)-[^}]+)\}', segment
))
receipts = json.loads(a.receipts.read_text())
assert used == {r['label'] for r in receipts}
tags = dict(line.split(',', 1)[::-1]
            for line in (a.stacks / 'tags/tags').read_text().splitlines()
            if ',' in line)
for r in receipts:
    src = a.stacks / Path(r['file']).name
    assert sha(src.read_bytes()) == r['source_sha256'], str(src)
    lines = src.read_text().splitlines()
    block = '\n'.join(lines[r['read_start_line']-1:r['read_end_line']])+'\n'
    assert sha(block.encode()) == r['read_block_lf_sha256'], r['label']
    assert tags[r['label']] == r['tag'], r['label']

published = json.loads(a.published_receipts.read_text())
for r in published:
    src = a.source_root / r['source']
    assert sha(src.read_bytes()) == r['sha256'], str(src)

bib_keys = set(re.findall(r'@\w+\{([^,]+),', bib))
cite_keys = set()
for group in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}', chapter):
    cite_keys.update(key.strip() for key in group.split(','))
assert cite_keys <= bib_keys, cite_keys-bib_keys
for version in ['arXiv:math/0212094v3', 'arXiv:1605.01332v2',
                'arXiv:2303.16083v1']:
    assert version in bib, version

print(json.dumps({
    'result': 'pass',
    'chapter_sha256': sha(a.chapter.read_bytes()),
    'bibliography_sha256': sha(a.bibliography.read_bytes()),
    'all_citation_keys': sorted(cite_keys),
    'all_citation_keys_resolve': True,
    'frobenius_stacks_receipt_count': len(receipts),
    'frobenius_stacks_tags': sorted(r['tag'] for r in receipts),
    'frobenius_used_labels_match_receipts': True,
    'stacks_source_and_read_block_hashes_match': True,
    'published_source_hashes_match': [r['key'] for r in published],
    'version_specific_locator_notes_present': True,
    'limitation': 'Metadata and coverage check; not mathematical verification.'
}, indent=2))
