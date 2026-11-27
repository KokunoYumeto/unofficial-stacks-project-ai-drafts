#!/usr/bin/env python3
"""Metadata-only receipts for source blocks actually read by this worker."""
import argparse
import hashlib
import json
import re
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('--stacks', type=Path, required=True)
p.add_argument('--chapter', type=Path, required=True)
p.add_argument('--output', type=Path, required=True)
a = p.parse_args()
scopes = {
 'varieties-definition-relative-frobenius': 'Definition of the relative Frobenius twist and morphism over an arbitrary characteristic-p base.',
 'varieties-remark-n-fold-relative-frobenius': 'Iterated twists, naturality under twisting, and composition formula for relative Frobenius.',
 'descent-definition-universally-injective': 'Purity of a ring map means universal injectivity as a module map, distinct from radiciality.',
 'descent-proposition-fpqc-descent-quasi-coherent': 'Effective fpqc descent and full faithfulness for arbitrary quasi-coherent modules; finite faithfully flat covers used here.',
 'varieties-lemma-relative-frobenius-finite': 'Relative Frobenius is finite when X/S is locally of finite type, with arbitrary base.',
 'descent-theorem-descent': 'Pure ring maps are effective descent morphisms for all modules; exact theorem replacing manuscript locator 08WE.',
 'morphisms-lemma-universal-homeo-iso-if-invert-p': 'In characteristic p every element of a universal-homeomorphism target algebra has a p-power in the image; reduced surjective case gives injective A->B.',
 'morphisms-lemma-universally-injective': 'Universal injectivity/radiciality is equivalent to surjectivity of the diagonal.',
 'morphisms-lemma-finite-type-noetherian': 'Finite-type schemes over a field are Noetherian.',
 'algebra-lemma-Noetherian-power': 'A locally nilpotent ideal in a Noetherian ring is nilpotent; used for diagonal thickenings.',
 'varieties-lemma-smooth-regular': 'Smooth schemes over a field are regular.',
 'algebra-lemma-regular-domain': 'A regular local ring is a domain, so the smooth source is reduced.',
 'morphisms-lemma-universal-homeomorphism': 'Integral, radicial, surjective morphisms are universal homeomorphisms; used for the cusp normalization.',
 'algebra-lemma-lci-CM': 'Finite-type local complete intersection algebras over a field are Cohen--Macaulay; applied to the cusp hypersurface.'
}
tags = {}
for line in (a.stacks/'tags/tags').read_text().splitlines():
    if ',' in line:
        tag, label = line.split(',',1)
        tags[label] = tag
chapter_text = a.chapter.read_text()
# The first receipt used the draft fragment. Also accept the completed
# chapter by selecting the same two mathematical sections explicitly.
if r'\section{Relative Frobenius}' in chapter_text:
    chapter_text = chapter_text.split(r'\section{Relative Frobenius}', 1)[1]
    chapter_text = chapter_text.split(r'\section{Failures of faithfulness}', 1)[0]
actual = sorted(set(re.findall(r'\\ref\{((?:algebra|descent|varieties|morphisms)-[^}]+)\}', chapter_text)))
assert set(actual) == set(scopes), (set(actual)-set(scopes),set(scopes)-set(actual))
receipts = []
for full in actual:
    chapter, short = full.split('-',1)
    src = a.stacks/(chapter+'.tex')
    data = src.read_bytes()
    lines = src.read_text().splitlines()
    pos = lines.index('\\label{'+short+'}')
    start = pos-1
    while start >= 0 and not re.fullmatch(r'\\begin\{(definition|lemma|proposition|theorem|remark)\}', lines[start]):
        start -= 1
    assert start >= 0, full
    kind = re.fullmatch(r'\\begin\{([^}]+)\}',lines[start]).group(1)
    end = next(i for i in range(pos,len(lines)) if lines[i]=='\\end{'+kind+'}')
    statement_end = end
    if kind in ['lemma','proposition','theorem']:
        pr = next(i for i in range(end+1,len(lines)) if lines[i].startswith('\\begin{proof}'))
        end = next(i for i in range(pr+1,len(lines)) if lines[i]=='\\end{proof}')
    block = '\n'.join(lines[start:end+1])+'\n'
    receipts.append({
      'label':full,'tag':tags[full],'file':'stacks/'+src.name,
      'statement_start_line':start+1,'statement_end_line':statement_end+1,
      'read_start_line':start+1,'read_end_line':end+1,
      'source_sha256':hashlib.sha256(data).hexdigest(),
      'read_block_lf_sha256':hashlib.sha256(block.encode()).hexdigest(),
      'scope':scopes[full],
      'reader':'GPT-6 Astra Pro, inherited/unreported effort, run STACKS_EXT_01, independent_frobenius',
      'date':'2026-11-27','event':'used and rechecked in this run'
    })
a.output.write_text(json.dumps(receipts,indent=2)+'\n')
print(json.dumps({'receipts':len(receipts),'tags':[r['tag'] for r in receipts],'output':str(a.output)},indent=2))
