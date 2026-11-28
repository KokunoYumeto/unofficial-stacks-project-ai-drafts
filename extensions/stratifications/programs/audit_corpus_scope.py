#!/usr/bin/env python3
"""Audit scoped source byte coverage; do not infer theorem reading from files."""
from pathlib import Path
from collections import defaultdict
from datetime import datetime,timezone
import csv,hashlib,json
OUT=Path(__file__).resolve().parent.parent
WS=OUT.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest_path=OUT/'SOURCE_MANIFEST.json'
m=json.loads(manifest_path.read_text())
checked=[]
for r in m['sources']:
 p=WS/r['source_path']
 h=sha(p)
 assert h==r['sha256'],r['source_path']
 assert p.stat().st_size==r['bytes'],r['source_path']
 checked.append({'bibkey':r['bibliography_key'],'path':r['source_path'],'sha256':h,'bytes':p.stat().st_size})
byhash=defaultdict(list)
for r in checked:byhash[r['sha256']].append(r['path'])
fetched=[]
for p in sorted((WS/'work/fetched').rglob('*.pdf')):
 h=sha(p)
 fetched.append({'path':str(p.relative_to(WS)),'sha256':h,'manifest_paths':byhash[h]})
missing=[r['path'] for r in fetched if not r['manifest_paths']]
assert not missing,('Fetched primary PDFs missing from manifest',missing)
inputs=[]
for name in ['input/library/CATALOGUE.tsv','input/library/FURTHER_READING.tsv','input/ours/dossiers/DOSSIER_CRISTAUX_DESCENTES_dossier.md','input/ours/dossiers/DOSSIER_DE_RHAM_dossier.md']:
 p=WS/name
 r={'path':name,'sha256':sha(p),'lines':len(p.read_text().splitlines())}
 if p.suffix=='.tsv':r['data_rows']=len(list(csv.DictReader(p.open(),delimiter='\t')))
 inputs.append(r)
r={'generated_at_utc':datetime.now(timezone.utc).isoformat(),'auditor':'/root/independent_singular, GPT-6 Astra Pro, effort not exposed','scope':'Byte coverage and explicit primary-source provenance within the received corpus. This program does not assert that any source was read or proved. Actual reading scope is in the narrative and source-row receipts.','input_entrypoints':inputs,'manifest_path':str(manifest_path.relative_to(WS)),'manifest_sha256':sha(manifest_path),'manifest_entries':len(checked),'all_manifest_hashes_and_sizes_match':True,'downloaded_pdf_paths':len(fetched),'downloaded_pdf_unique_hashes':len({x['sha256'] for x in fetched}),'all_downloaded_pdf_hashes_manifested':True,'manifested_sources':checked,'fetched_pdf_coverage':fetched,'literature_sha256':sha(OUT/'LITERATURE.tsv'),'outside_results_sha256':sha(OUT/'reviews/outside_results.json')}
(OUT/'reviews/corpus_scope_receipt.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:r[k] for k in ['manifest_entries','downloaded_pdf_paths','downloaded_pdf_unique_hashes','all_manifest_hashes_and_sizes_match','all_downloaded_pdf_hashes_manifested']},sort_keys=True))
