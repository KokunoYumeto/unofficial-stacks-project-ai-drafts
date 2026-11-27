#!/usr/bin/env python3
"""Validate the chapter/records/build/payload without claiming a proof.

The default layout is the workspace with work/ and deliverable/ beside
each other. Use --input-zip and --stacks to point at the supplied baseline.
PDF inspection itself is performed by the named readers and documented
in reviews/PDF_QA.json; this program checks that it covers the final PDF.
"""
import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile

p=argparse.ArgumentParser()
p.add_argument('--input-zip',type=Path)
p.add_argument('--stacks',type=Path)
p.add_argument('--require-visual-review',action='store_true')
a=p.parse_args()
OUT=Path(__file__).resolve().parents[1]
ROOT=OUT.parent
STACKS=a.stacks or ROOT/'work/stacks'
BASE=a.input_zip or ROOT/'upload/STACKS_EXT_01.zip'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def table(name):return list(csv.DictReader((OUT/name).open(newline=''),delimiter='\t'))
def check(value,reason):
    if not value:raise AssertionError(reason)
texpath=OUT/'chapter/stratifications.tex';tex=texpath.read_text()
labels=re.findall(r'\\label\{([^}]+)\}',tex)
check(len(labels)==len(set(labels)),'duplicate chapter label')
check(all(len(l)<=80 for l in tex.splitlines()),'source line over80 columns')
refs=set(re.findall(r'\\ref\{([^}]+)\}',tex))
external=refs-set(labels)
receipts=json.loads((OUT/'SOURCE_RECEIPTS.json').read_text())
check(receipts['chapter_sha256']==sha(texpath),'stale source receipts')
check(external=={r['label'] for r in receipts['stacks']},'source receipt coverage')
for r in receipts['stacks']:
    for rr in r['reads']:
        path=ROOT/'work'/rr.get('path',rr.get('file'))
        check(path.is_file() and sha(path)==rr['source_sha256'], 'source changed: '+r['label'])
recs=[json.loads(l) for l in (OUT/'RECORDS.jsonl').read_text().splitlines()]
check({r['label'] for r in recs}==set(labels),'label/record mismatch')
required={'label','kind','renders','index_eid','same_as','credit','provenance','uses','checks','status','licence'}
check(all(required<=r.keys() and r['status']=='checked' and r['licence']=='CC0-1.0' for r in recs),'record fields/status/licence')
units=table('UNITS.tsv')
check(len(units)==13 and len({r['paper_label'] for r in units})==13,'paper coverage')
check(all(r['state']=='checked' and r['chapter_unit'] in labels for r in units),'unresolved unit')
check({r['paper_label'] for r in units}<={r['renders'] for r in recs},'paper item not rendered')
events=table('CHECK_EVENTS.tsv');event_ids={r['event_id'] for r in events}
check(len(event_ids)==len(events),'duplicate check event id')
for r in recs:check(set(r['checks'])<=event_ids,'missing event for '+r['label'])
check(sum(e['type']=='independent re-proof' for e in events)==6,'six independent re-proofs required')
for event in events:
    for loc in event['record_at'].split(' ; '):
        target=re.sub(r':\d+(?:-\d+)?$','',loc.strip())
        check((OUT/target).is_file(),'missing check evidence '+target)

headers={
 'ENTRIES.tsv':'eid kind statement_at also_at run_ids proof_at questions objects provenance recorded_by date',
 'LINKS.tsv':'a kind b via map written_at recorded_by date',
 'CHECKS.tsv':'eid date who type scope found record_at recorded_by',
 'QUESTIONS.tsv':'qid question parent objects asked_at recorded_by date',
 'OBJECTS.tsv':'oid name also_written_as defined_at recorded_by date',
 'TODO.tsv':'action target owner why recorded_by date'}
idx={}
for name,h in headers.items():
    path=OUT/'INDEX_STAGING'/name
    actual=next(csv.reader(path.open(newline=''),delimiter='\t'))
    check(actual==h.split(),'index header mismatch: '+name)
    idx[name]=table('INDEX_STAGING/'+name)
entries=idx['ENTRIES.tsv'];eids={r['eid'] for r in entries}
qids={r['qid'] for r in idx['QUESTIONS.tsv']};oids={r['oid'] for r in idx['OBJECTS.tsv']}
check(len(eids)==len(entries),'duplicate index eid')
check({r['kind'] for r in entries}<={'theorem','proposition','lemma','corollary','computation','counterexample','construction','conjecture','claim'},'invalid index kind')
for r in entries:
    for k in ['statement_at','proof_at']:
        loc=r[k]
        if not loc or loc.startswith('cite: '):continue
        m=re.fullmatch(r'(.+):(\d+)-(\d+)',loc)
        check(m is not None,'bad location '+loc)
        path=OUT/m.group(1)
        check(path.is_file(),'missing location '+loc)
        check(1<=int(m.group(2))<=int(m.group(3))<=len(path.read_text().splitlines()),'bad line range '+loc)
    check(set(filter(None,r['questions'].split(' ; ')))<=qids,'dangling question')
    check(set(filter(None,r['objects'].split(' ; ')))<=oids,'dangling object')
for r in idx['LINKS.tsv']:
    check(r['a'] in eids|qids and r['b'] in eids|qids,'dangling link')
for r in idx['CHECKS.tsv']:
    check(r['eid'] in eids,'dangling index check')
    m=re.fullmatch(r'CHECK_EVENTS.tsv:(\d+)-(\d+)',r['record_at'])
    check(m and m.group(1)==m.group(2),'invalid check-event row')
    e=events[int(m.group(1))-2]
    check(e['statement_id']==r['eid'],'check-event ownership mismatch')

# Every newly presented theorem/proposition/lemma is followed by a full
# proof environment before the next formal unit. Known inputs are cited.
markers=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|remark|definition|example)\}',tex))
proof_units=0
for i,m in enumerate(markers):
    if m.group(1) not in {'lemma','proposition','theorem'}:continue
    block=tex[m.start():markers[i+1].start() if i+1<len(markers) else len(tex)]
    check(block.count('\\begin{proof}')==1 and block.count('\\end{proof}')==1,'missing whole proof environment')
    check('ours/paper' not in block,'proof deferred to supplied paper')
    proof_units+=1

log=(OUT/'chapter/stratifications.log').read_text()
check(not re.search(r'undefined|LaTeX Warning:|Package .* Warning:',log,re.I),'final TeX warning')
overfull=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt',log)]
check(not any(x>2 for x in overfull),'overfull box above2pt')
pdf=OUT/'chapter/stratifications.pdf'
info=subprocess.check_output(['pdfinfo',str(pdf)],text=True)
pages=int(re.search(r'^Pages:\s+(\d+)',info,re.M).group(1))
text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True)
check('??' not in text,'unresolved PDF marker')
check((STACKS/'stratifications.tex').read_bytes()==texpath.read_bytes(),'built source differs')
check((STACKS/'stratifications.pdf').read_bytes()==pdf.read_bytes(),'delivered PDF differs')
count=0;visible_numbers=[]
for line in (OUT/'chapter/chapters.tex').read_text().splitlines():
    m=re.search(r'\\setcounter\{enumi\}\{(\d+)\}',line)
    if m:check(int(m.group(1))==count,'chapter-list reset not contiguous')
    if line.startswith('\\item '):count+=1;visible_numbers.append(count)
check(len(visible_numbers)==len(set(visible_numbers)),'duplicate chapter number')

baseline_hashes=set();changed=[];missing=[]
with ZipFile(BASE) as z:
    names=z.namelist()
    for name in names:
        if name.endswith('/'):continue
        data=z.read(name);baseline_hashes.add(hashlib.sha256(data).hexdigest())
        # The supplied input has stacks/ at its top level.
        bits=Path(name).parts
        if 'stacks' not in bits:continue
        i=bits.index('stacks');rel=Path(*bits[i+1:])
        if not rel.parts:continue
        path=STACKS/rel
        if not path.is_file():missing.append(str(rel))
        elif path.read_bytes()!=data:changed.append(str(rel))
check(not missing,'missing original Stacks files')
check(set(changed)=={'Makefile','tags/Makefile','preamble.tex','chapters.tex'},'unexpected source changes: '+repr(changed))
payload=[]
for path in sorted(OUT.rglob('*')):
    if path.is_dir():continue
    rel=str(path.relative_to(OUT))
    check(not path.is_symlink(),'symlink in payload')
    check(path.suffix.lower()!='.zip','nested zip/checkpoint in payload')
    check(path.suffix.lower() not in {'.pyc','.png'},'scratch file in payload '+rel)
    check(path.suffix.lower()!='.pdf' or rel=='chapter/stratifications.pdf','other-author PDF in payload')
    check(sha(path) not in baseline_hashes,'unchanged input copy in payload '+rel)
    payload.append(rel)

visual=None
if a.require_visual_review:
    visual=json.loads((OUT/'reviews/PDF_QA.json').read_text())
    check(visual['pdf_sha256']==sha(pdf),'stale visual-review PDF')
    check([r['page'] for r in visual['pages']]==list(range(1,pages+1)),'visual pages missing')
    check(all(r['outcome']=='pass' for r in visual['pages']),'visual issue outstanding')
errata=table('STACKS_ERRATA.tsv')
print(json.dumps({'outcome':'PASS','chapter_sha256':sha(texpath),'pdf_sha256':sha(pdf),
 'pages':pages,'chapter_units':len(labels),'proof_environments_checked':proof_units,
 'paper_items':len(units),'external_stacks_references':len(external),
 'source_receipts_cover_all_external_refs':True,'check_events':len(events),
 'independent_reproof_events':6,'index_entries':len(entries),
 'index_links':len(idx['LINKS.tsv']),'index_checks':len(idx['CHECKS.tsv']),
 'stacks_errata_rows':len(errata),'stacks_errata_tags':sorted({r['tag'] for r in errata}),
 'final_tex_warnings':0,'overfull_boxes':overfull,'unresolved_pdf_markers':0,
 'visible_chapter_list_items':count,'baseline_registration_files_changed':sorted(changed),
 'original_mathematical_files_changed':0,'unchanged_input_files_in_payload':0,
 'payload_files_checked':len(payload),'visual_review_verified':bool(visual),
 'scope':'Structural/source-identity/build/payload validation, not mathematical proof or automated visual review.'},indent=2))
