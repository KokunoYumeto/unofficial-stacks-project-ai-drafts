#!/usr/bin/env python3
"""Assemble the coordinator's errata, source-byte receipts, and build audit.

Input source files are hashed, never copied into the deliverable.
"""
import csv
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent
DATE = '2026-11-28'
WHO = 'GPT-6 Astra Pro; effort not exposed; STACKS_EXT_01_LIBRARY; /root'

errata = [
    dict(work='Ogus (1975), Cohomology of the infinitesimal site',
         statement='Unnumbered site-description paragraph before Theorem 4.6',
         page='313', printed_text='where U is open in T',
         correction='where U is open in Y',
         reason='The small infinitesimal site is that of Y/S. Its object has U open in Y and a nilpotent closed immersion U into T. Requiring U to be open in T as a scheme would exclude nontrivial nilpotent thickenings, including the ambient neighbourhoods used in the next sentences. This is a local variable typo, not a failure of Theorem 4.6.',
         version='Published Annales scientifiques ENS 8 (1975), 295–318',
         record_at='reviews/literature_errata_review_this_run.md#ogus',
         checked_by=WHO, date=DATE),
    dict(work='Narváez Macarro (2009), Hasse–Schmidt derivations, divided powers and differential smoothness',
         statement='Proof of Corollary 2.16, displayed dual exact sequence',
         page='3009', printed_text='Hom_A(gr_I^{n-1} P, A)',
         correction='Hom_A(gr_I^n P, A)',
         reason='The kernel of P^n -> P^{n-1} is gr_I^n P. Dualizing the split projective exact sequence gives Diff^(n)/Diff^(n-1) = Hom_A(gr_I^n P,A), which is also the target of the symbol map lambda_n used in the next sentence. The corollary is unchanged.',
         version='Published Annales de l’Institut Fourier 59(7) (2009), 2979–3014',
         record_at='reviews/literature_errata_review_this_run.md#narvaez-macarro',
         checked_by=WHO, date=DATE),
    dict(work='Bhatt and de Jong (2011), Crystalline cohomology and de Rham cohomology',
         statement='Remark 3.9, unrestricted algebraic coefficient equivalence',
         page='9',
         printed_text='quasi-coherent sheaves on X equipped with a flat connection relative to Σ',
         correction='Use compatible p-adically complete formal coefficients with a topologically quasi-nilpotent integrable connection, as in Lemma 2.8 and Remark 2.9 (p. 4) and Notation 3.5 (p. 8). An algebraic coefficient formulation requires additional justified algebraization hypotheses; it does not include every algebraic quasi-coherent module.',
         reason='Take X=Σ=Spec(Z_p), S=Spec(F_p), and M=Q_p with its unique relative connection. This is a nonzero algebraic quasi-coherent module and has de Rham H^0=Q_p. On every crystalline test p is locally nilpotent, so O_T tensor_{Z_p} Q_p=0. The proposed unrestricted functor is therefore not faithful and cannot preserve this H^0. The stated formal replacement is the source’s local complete coefficient theorem, not an unproved algebraization assertion.',
         version='arXiv:1110.5001v1, preprint; no claim about a later revision',
         record_at='reviews/bhatt_de_jong_scope_check.md',
         checked_by=WHO+' ; /root/independent_core', date=DATE),
]
fields = ['work','statement','page','printed_text','correction','reason',
          'version','record_at','checked_by','date']
with (ROOT/'LITERATURE_ERRATA.tsv').open('w', newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
    w.writeheader(); w.writerows(errata)
shutil.copyfile(BASE/'input/previous/STACKS_EXT_01_final/STACKS_ERRATA.tsv',
                ROOT/'STACKS_ERRATA.tsv')

all_rows=[]
for name in ['root','core','frobenius','singular']:
    with (ROOT/'reviews'/f'{name}_literature.tsv').open() as f:
        all_rows.extend(csv.DictReader(f,delimiter='\t'))
pages={}
for r in all_rows:
    k=r['bibkey']
    if k:
        pages.setdefault(k,set()).add(r['statement']+'; '+r['printed_page'])

source_receipts=[]
def add(key, path, url, notes='', used=None):
    key={'BerthelotOgus':'BerthelotOgus1978'}.get(key,key)
    p=BASE/path
    if not p.is_file():
        raise FileNotFoundError(p)
    source_receipts.append(dict(bibliography_key=key,
        citation_at='chapter/stratifications.bib#'+key,
        source_path=path, source_url=url,
        sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
        bytes=p.stat().st_size,
        statements_and_pages_used=used or sorted(pages.get(key,[])),
        notes=notes))

for r in json.loads((BASE/'work/fetched/fetch_manifest.json').read_text()):
    key=Path(r['file']).stem
    add(key, 'work/fetched/'+r['file'], r['url'])
for r in json.loads((BASE/'work/fetched/root/manifest.json').read_text()):
    add(r['key'],r['path'],r['url'])
for r in json.loads((BASE/'work/fetched/frobenius/manifest.json').read_text()):
    add(r['bibkey'],r['path'],r['resolved_url'],
        'Published PDF; page scope also recorded by the Frobenius worker.',
        [r['main_statement'], 'Pages checked: '+r['printed_pages_checked']])
for r in json.loads((ROOT/'reviews/singular_source_receipt.json').read_text())['sources']:
    add(r['bibkey'],r['source_path'],r['source_url'],r['notes'],
        ['Printed pages read: '+r['printed_pages_read']]+sorted(pages.get(r['bibkey'],[])))
extra = ROOT/'reviews/saavedra_manifest_entry.json'
if extra.exists():
    r=json.loads(extra.read_text())
    add(r['bibliography_key'],r['source_path'],r['source_url'],
        r.get('notes',''),r.get('statements_and_pages_used'))

# Deduplicate identical downloaded bytes, retaining every verified path/read receipt.
out={}
for r in source_receipts:
    identity=(r['sha256'],r['bibliography_key'])
    if identity not in out:
        r['other_read_paths']=[]
        out[identity]=r
    else:
        old=out[identity]
        old['other_read_paths'].append(r['source_path'])
        old['statements_and_pages_used']=sorted(set(old['statements_and_pages_used']+
                                                    r['statements_and_pages_used']))
        old['notes']=' ; '.join(x for x in [old['notes'],r['notes']] if x)
manifest={'date':DATE,'scope':'Every independently fetched primary PDF used in this run, plus selected supplied TeX/PDF byte receipts. No source bytes or extracts are redistributed.',
          'source_locator_convention':'Input paths are relative to the unpacked attachment; work/fetched paths identify reading copies not included in this return. Citation text is in the indicated bibliography entry.',
          'sources':list(out.values())}
(ROOT/'SOURCE_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'literature_errata':len(errata),
                  'carried_stacks_errata':len(list(csv.DictReader((ROOT/'STACKS_ERRATA.tsv').open(),delimiter='\t'))),
                  'source_byte_receipts':len(out)},indent=2))
