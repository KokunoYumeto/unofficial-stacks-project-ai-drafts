#!/usr/bin/env python3
"""Assemble metadata for source blocks actually read; export no source text.

Run from the parent of work/ and deliverable/ after the source reviews.
This script checks locations/hashes. The mathematical reading is the
separate model event recorded in each receipt, not something this script
performs. No third-party source or PDF is copied into the output.
"""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'deliverable'
WORK = ROOT / 'work'
STACKS = WORK / 'stacks'
WHO = 'GPT-6 Astra Pro at effort not exposed, run STACKS_EXT_01, /root'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

tags = {r[1]: r[0] for r in csv.reader((STACKS / 'tags/tags').open())
        if len(r) == 2 and not r[0].startswith('#')}
root_scopes = {
 'algebra-lemma-intersect-powers-ideal-module-zero':
  'Krull intersection for a finite module over a Noetherian local ring and a proper ideal. Used only after localization, on the finite target.',
 'algebra-lemma-principal-parts-diagonal':
  'The explicit quotient by the (n+1)st diagonal ideal identifies principal parts; used to orient the definitions, not as an equivalence theorem for stratifications.',
 'algebra-proposition-finite-gl-dim-polynomial-ring':
  'A polynomial ring over a field is regular; used for the base F_p[t] of the second counterexample.',
 'crystalline-definition-modules':
  'Locally quasi-coherent modules and crystals on the divided-power crystalline sites. This is a convention comparison only; it is not the ordinary infinitesimal definition.',
}
root_receipts = []
for label, scope in root_scopes.items():
    name, short = label.split('-', 1)
    src = STACKS / (name + '.tex')
    lines = src.read_text().splitlines()
    i = next(i for i, l in enumerate(lines)
             if '\\label{' + short + '}' in l)
    start = next(j for j in range(i, -1, -1)
                 if re.match(r'\\begin\{(?:lemma|proposition|definition)\}', lines[j]))
    kind = re.search(r'\\begin\{([^}]+)\}', lines[start]).group(1)
    end_statement = next(j for j in range(i, len(lines))
                         if lines[j] == '\\end{' + kind + '}')
    end = end_statement
    if kind != 'definition':
        end = next(j for j in range(end_statement + 1, len(lines))
                   if lines[j] == '\\end{proof}')
    root_receipts.append(dict(
        label=label, tag=tags[label], kind=kind,
        path='stacks/' + src.name,
        statement_lines=[start + 1, end_statement + 1],
        read_lines=[start + 1, end + 1], source_sha256=sha(src),
        read_block_lf_sha256=hashlib.sha256(
            ('\n'.join(lines[start:end + 1]) + '\n').encode()).hexdigest(),
        exact_scope=scope, reviewer=WHO, date='2026-11-27',
        check_type='used-and-rechecked',
        method='Read exact statement and full printed proof (or definition), derived the application, and checked the hypotheses against the chapter.',
        outcome='Application valid; textual errata are recorded separately.'))
(OUT / 'reviews/root_source_receipts.json').write_text(
    json.dumps(root_receipts, indent=2) + '\n')

chapter = (OUT / 'chapter/stratifications.tex').read_text()
own = set(re.findall(r'\\label\{([^}]+)\}', chapter))
external = set(re.findall(r'\\ref\{([^}]+)\}', chapter)) - own
all_receipts = []
for name in ['core_source_receipts.json', 'SOURCE_RECEIPTS_FROBENIUS.json',
             'root_source_receipts.json',
             'nilpotent_connectivity_source_receipts.json']:
    for r in json.loads((OUT / 'reviews' / name).read_text()):
        r['receipt_file'] = 'reviews/' + name
        all_receipts.append(r)
by_label = {}
for r in all_receipts:
    by_label.setdefault(r['label'], []).append(r)
assert not (external - by_label.keys()), sorted(external - by_label.keys())
used_receipts = []
for label in sorted(external):
    rr = by_label[label]
    src = WORK / rr[0].get('path', rr[0].get('file'))
    assert all(r['source_sha256'] == sha(src) for r in rr), label
    assert all(r['tag'] == tags[label] for r in rr), label
    used_receipts.append({'label': label, 'tag': tags[label], 'reads': rr})

published = [
 dict(key='GrothendieckNotes',
      citation='A. Grothendieck, Lettre Tate (mai 66) (Cristaux), Montpellier archive cote 6, section 1.8, manuscript pp.4-5, PDF images 6-7; supplied transcription',
      files=['ours/archive/cote6_scan006.tex', 'ours/archive/cote6_scan007.tex'],
      address='https://grothendieck.umontpellier.fr/6.pdf',
      scope='Historical qualified comparison question, read in the supplied transcription. The archive scan was not independently fetched.',
      reviewer=WHO),
 dict(key='Grothendieck1968',
      citation='A. Grothendieck, Crystals and the de Rham cohomology of schemes, Dix exposes (1968), sections 4.1-4.2, pp.331-334',
      files=['sources/grothendieck_1968_crystals_de_rham_scan/CRCSscan.pdf'],
      address='supplied published scan',
      scope='Infinitesimal and stratifying sites, ordinary pullback, and local formal-smoothness comparison; printed pp.331-334 visually inspected in the supplied scan.',
      reviewer=WHO),
 dict(key='Jiang',
      citation='A. Jiang, The derived ring of differential operators, arXiv:2303.16083v1, Theorem 2.1 and Remark 2.4, pp.16-17; Proposition 6.2 and Theorem 6.3, pp.32-34',
      files=['sources/jiang_2303.16083v1/report.tex'],
      address='https://arxiv.org/abs/2303.16083v1',
      scope='Derived comparison only for the stated separated finite-type finite-Tor-amplitude situation over a Noetherian base. Ordinary extraction and arbitrary-test enlargement are chapter arguments. Exact source statements and proofs read by root and comparison worker; locator-build limitations documented separately.',
      reviewer=WHO + ' ; /root/independent_comparison'),
 dict(key='Mesablishvili',
      citation='B. Mesablishvili, Pure morphisms of commutative rings are effective descent morphisms for modules--a new proof, TAC 7(3) (2000), Theorem 4, p.41, proof pp.38-41',
      files=['sources/mesablishvili_2000_tac/n3.pdf'],
      address='http://www.tac.mta.ca/tac/volumes/7/n3/n3.pdf',
      scope='Purity in the module sense is equivalent to effective descent for arbitrary modules. The chapter uses the already-present Stacks theorem 08XA. Printed p.41 visually inspected and proof read from supplied PDF.',
      reviewer=WHO),
]
for r in json.loads((OUT / 'reviews/SOURCE_RECEIPTS_FROBENIUS_PUBLISHED.json').read_text()):
    published.append(dict(
        key=r['key'], files=[r['source']],
        citation=('David Ben-Zvi and Thomas Nevins, Cusps and D-modules, arXiv:math/0212094v3' if r['key']=='BenZviNevins' else
                  'Fabio Tonini and Lei Zhang, Algebraic and Nori fundamental gerbes, arXiv:1605.01332v2')
                 + ', ' + '; '.join(r['locators_read']),
        address=('https://arxiv.org/abs/math/0212094v3' if r['key']=='BenZviNevins' else 'https://arxiv.org/abs/1605.01332v2'),
        scope=r['note'], reviewer=r['reader'],
        detail_receipt='reviews/SOURCE_RECEIPTS_FROBENIUS_PUBLISHED.json'))
for r in published:
    for name in r['files']:
        # Locate the supplied Jiang version by exact basename if its folder
        # has a descriptive suffix in the attachment.
        if not (WORK / name).exists() and r['key'] == 'Jiang':
            hits=list((WORK/'sources').glob('jiang*/report.tex'))
            assert len(hits)==1
            r['files']=[str(hits[0].relative_to(WORK))]
    r['sha256'] = {name: sha(WORK / name) for name in r['files']}
    r['date'] = '2026-11-27'
result = {'chapter_sha256': sha(OUT / 'chapter/stratifications.tex'),
          'stacks_commit': 'a04446e', 'stacks': used_receipts,
          'published': published,
          'limitations': 'Metadata records actual source readings; it is not formal verification. Supplied sources remain outside the returned ZIP. Locators from adjusted scratch builds are explicitly identified in reviews/tex_bootstrap_and_source_locators.md.'}
(OUT / 'SOURCE_RECEIPTS.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'external_refs': len(external), 'covered_external_refs': len(used_receipts),
                  'published_sources': len(published), 'chapter_sha256': result['chapter_sha256'],
                  'output':'SOURCE_RECEIPTS.json'}, indent=2))
