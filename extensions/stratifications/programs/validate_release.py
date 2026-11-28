#!/usr/bin/env python3
"""Validate the frozen release against its original input and actual receipts.

This is a structural/evidence-consistency check, not mathematical verification.
It requires the unpacked original attachment and the build/reading workspace.
"""
from pathlib import Path
import argparse
import collections
import csv
import datetime as dt
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PARSER = argparse.ArgumentParser()
PARSER.add_argument('--input', type=Path, required=True)
PARSER.add_argument('--work', type=Path, required=True)
ARGS = PARSER.parse_args()
INPUT = ARGS.input.resolve()
WORK = ARGS.work.resolve()
BASE = INPUT.parent
OLD = INPUT / 'previous/STACKS_EXT_01_final'
CHECKS = []


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def js(name):
    return json.loads((ROOT / name).read_text())


def table(path):
    with path.open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        rows = list(reader)
        assert all(None not in row for row in rows), path
        return reader.fieldnames, rows


def passed(name, detail):
    CHECKS.append({'check': name, 'outcome': 'PASS', 'detail': detail})


def local_locator(value):
    if not value or value.startswith('cite: '):
        return
    match = re.fullmatch(r'([^:]+):(\d+)-(\d+)', value)
    assert match, value
    path = ROOT / match[1]
    assert path.is_file(), value
    first, last = int(match[2]), int(match[3])
    assert 1 <= first <= last <= len(path.read_text().splitlines()), value


tex_path = ROOT / 'chapter/stratifications.tex'
tex = tex_path.read_text()
tex_sha = sha(tex_path)
labels = re.findall(r'\\label\{([^}]+)\}', tex)
old_labels = re.findall(r'\\label\{([^}]+)\}',
                        (OLD / 'chapter/stratifications.tex').read_text())
expected_new = {
    'remark-differential-operators', 'remark-divided-power-comparison',
    'remark-completed-cech-literature', 'remark-derived-de-rham-literature',
    'remark-cartier-versus-infinite-descent',
    'example-cartier-without-stratification',
    'theorem-smooth-lifted-frobenius',
    'remark-cohomological-and-pro-comparisons',
}
assert len(labels) == len(set(labels)) == 46
assert len(old_labels) == 38 and set(old_labels) <= set(labels)
assert set(labels) - set(old_labels) == expected_new
assert max(map(len, tex.splitlines())) <= 80
assert len(tex.splitlines()) == 1853
passed('chapter labels and source conventions',
       '46 distinct units; all 38 original labels retained; 8 expected additions; '
       '1,853 lines; no source line longer than 80 characters.')

bib = (ROOT / 'chapter/stratifications.bib').read_text()
bibkeys = set(re.findall(r'@\w+\s*\{\s*([^,\s]+)', bib))
citations = re.findall(r'\\cite(?:\[([^\]]+)\])?\{([^}]+)\}', tex)
assert len(citations) == 98
for locator, keys in citations:
    assert locator and re.search(r'\bp(?:p)?\.', locator), (locator, keys)
    assert set(keys.split(',')) <= bibkeys, keys
tag_by_label = {}
for line in (INPUT / 'stacks/tags/tags').read_text().splitlines():
    if line and not line.startswith('#'):
        tag, label = line.split(',', 1)
        tag_by_label[label] = tag
external_refs = set(re.findall(r'\\ref\{([^}]+)\}', tex)) - set(labels)
assert len(external_refs) == 40
assert external_refs <= tag_by_label.keys()
read_receipts = '\n'.join((ROOT / path).read_text() for path in [
    'reviews/core_stacks_reads.tsv', 'reviews/root_stacks_reads.tsv',
    'reviews/frobenius_proof_and_source_audit.md',
    'reviews/singular_post_unblinding_this_run.md',
])
assert all(ref in read_receipts or tag_by_label[ref] in read_receipts
           for ref in external_refs)
passed('citation and direct Stacks reference coverage',
       '98 located outside citations; all bibliography keys defined; '
       '40 external labels resolve and occur in actual source-reading receipts. '
       'Receipt matching does not itself certify reading or a proof.')

build = js('program_outputs/build_receipt.json')
assert build['chapter_sha256'] == tex_sha
assert build['original_mathematical_tex_files_verified_unchanged'] == 117
assert build['original_bibliography_unchanged']
assert build['original_tag_registry_unchanged']
assert build['new_tags_assigned'] == 0 and not build['prepare_only']
assert build['command'][0] == 'make'
for name in ['stratifications.tex', 'stratifications.bib', 'stratifications.pdf']:
    assert (ROOT / 'chapter' / name).read_bytes() == (WORK / 'stacks' / name).read_bytes()
log = (ROOT / 'chapter/stratifications.log').read_text()
overflow = re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too', log)
assert not overflow
assert not re.search(r'undefined|Rerun to get|Label\(s\) may have changed|LaTeX Warning', log)
assert 'Warning--' not in (ROOT / 'chapter/stratifications.blg').read_text()
import fitz
pdf_path = ROOT / 'chapter/stratifications.pdf'
with fitz.open(pdf_path) as pdf:
    assert len(pdf) == 27
pdf_sha = sha(pdf_path)
render = js('program_outputs/pdf_render_receipt.json')
assert render['pdf_sha256'] == pdf_sha and render['pages'] == 27
assert pdf_sha in (ROOT / 'reviews/pdf_visual_review_this_run.md').read_text()
for name in ['expert_reading_this_run.md', 'reader_reading_this_run.md',
             'pdf_visual_review_this_run.md']:
    assert tex_sha in (ROOT / 'reviews' / name).read_text()
passed('build and final reading receipts',
       'Pinned Makefile output matches delivered bytes; 27 pages; zero overfull '
       'boxes or unresolved-reference/rerun/BibTeX warnings; final source and PDF '
       'hashes match expert, reader, and all-page visual inspection receipts.')

_, events = table(ROOT / 'CHECK_EVENTS.tsv')
_, old_events = table(OLD / 'CHECK_EVENTS.tsv')
old_event_bytes = (OLD / 'CHECK_EVENTS.tsv').read_bytes()
assert len(old_events) == 180 and len(events) == 445
assert (ROOT / 'CHECK_EVENTS.tsv').read_bytes().startswith(old_event_bytes)
assert len(old_event_bytes) == 90942
event_ids = [event['event_id'] for event in events]
assert len(set(event_ids)) == len(event_ids)
assert all(event['date'] == '2026-11-28' for event in events[180:])
records = [json.loads(line) for line in (ROOT / 'RECORDS.jsonl').read_text().splitlines()]
old_records = {row['label']: row for row in
               map(json.loads, (OLD / 'RECORDS.jsonl').read_text().splitlines())}
_, units = table(ROOT / 'UNITS.tsv')
assert len(records) == len(units) == 46
assert {row['label'] for row in records} == set(labels)
assert {row['unit_label'] for row in units} == set(labels)
required = {'label', 'kind', 'renders', 'index_eid', 'same_as', 'credit',
            'provenance', 'uses', 'checks', 'status', 'licence'}
unit_eids = set()
for row in records:
    assert required <= row.keys()
    label = row['label']
    prefix = 'STACKS_EXT_01' if label in old_labels else 'STACKS_EXT_01_LIBRARY'
    assert row['index_eid'] == f'E:{prefix}:{label}'
    unit_eids.add(row['index_eid'])
    assert row['source_sha256'] == tex_sha
    assert row['status'] == 'checked' and row['licence'] == 'CC0-1.0'
    assert row['credit'] and row['checks']
    assert set(row['checks']) <= set(event_ids)
    assert row['current_check_events']
    local_locator(row['statement_at'])
    local_locator(row['proof_at'])
    if row['kind'] in {'lemma', 'proposition', 'theorem'}:
        assert row['proof_at']
    if label in old_records:
        assert row['renders'] == old_records[label]['renders']
    for dependency in row['uses']:
        if dependency.startswith('stacks:'):
            assert dependency[7:] in tag_by_label.values(), dependency
        elif dependency.startswith('cite:'):
            assert dependency[5:] in bibkeys, dependency
        else:
            assert dependency in labels, dependency
    assert f'## {label}' in (ROOT / 'CHANGES.md').read_text()
assert len({row['renders'] for row in records if row['renders'] != 'new'}) == 13
assembly = js('reviews/unit_record_assembly_receipt.json')
assert assembly['chapter_sha256'] == tex_sha
for name, digest in assembly['outputs'].items():
    assert sha(ROOT / name) == digest, name
passed('unit records and preserved events',
       '46 complete records with stable IDs and valid dependencies/locations; '
       '13 original paper mappings preserved; 445 distinct events including '
       'the exact 90,942-byte original 180-row prefix and 265 current rows.')

_, lit = table(ROOT / 'LITERATURE.tsv')
assert len(lit) == 183 and {row['unit'] for row in lit} == set(labels)
genuine = [row for row in lit if row['row_kind'] != 'unit-coverage-only']
allowed_relations = {'the same result', 'a special case of the unit',
                    'a generalization of the unit', 'a step of the unit’s proof',
                    'the same question in another setting'}
assert len(genuine) == 182
assert len({row['relation_id'] for row in genuine}) == 182
for row in genuine:
    assert row['relation'] in allowed_relations
    for field in ['statement', 'printed_page', 'source_path', 'source_version',
                  'hypothesis_comparison', 'conclusion_comparison', 'treatment',
                  'result_ids']:
        assert row[field], (row['relation_id'], field)
atoms = js('reviews/outside_results.json')['results']
atom_ids = {atom['id'] for atom in atoms}
assert len(atoms) == len(atom_ids) == 170
assert sum(eid.startswith('E:stacks:') for eid in atom_ids) == 7
assert {eid for row in genuine for eid in row['result_ids'].split(' ; ')} <= atom_ids
merge = js('reviews/literature_merge_audit.json')
assert merge['master_chapter']['sha256'] == tex_sha
assert len(merge['chapter_citation_audit']) == 98
for name, digest in merge['output_sha256'].items():
    assert sha(ROOT / name) == digest, name
passed('literature map and source atoms',
       '183 rows: 182 distinct genuine relations and one phantom coverage row; '
       'all 46 units covered; 170 atomic source entries, including 7 Stacks '
       'identities; all hypothesis/conclusion and exact locator fields populated.')

schemas = {
    'ENTRIES': 'eid kind statement_at also_at run_ids proof_at questions objects provenance recorded_by date',
    'LINKS': 'a kind b via map written_at recorded_by date',
    'CHECKS': 'eid date who type scope found record_at recorded_by',
    'QUESTIONS': 'qid question parent objects asked_at recorded_by date',
    'OBJECTS': 'oid name also_written_as defined_at recorded_by date',
    'TODO': 'action target owner why recorded_by date',
}
index = {}
for name, schema in schemas.items():
    header, index[name] = table(ROOT / 'INDEX_STAGING' / (name + '.tsv'))
    assert header == schema.split(), name
counts = {name: len(rows) for name, rows in index.items()}
assert counts == {'ENTRIES': 259, 'LINKS': 486, 'CHECKS': 732,
                  'QUESTIONS': 17, 'OBJECTS': 15, 'TODO': 2}
entries = {row['eid']: row for row in index['ENTRIES']}
assert len(entries) == 259
assert unit_eids | atom_ids <= entries.keys()
assert sum(eid.startswith('E:stacks:') for eid in entries) == 49
audit = js('reviews/index_audit.json')
allowed_endpoints = set(entries) | set(audit['existing_index_ids_referenced_without_rewrite'])
allowed_endpoints |= {row['qid'] for row in index['QUESTIONS']}
allowed_endpoints |= {row['oid'] for row in index['OBJECTS']}
for row in index['ENTRIES']:
    local_locator(row['statement_at'])
    local_locator(row['proof_at'])
for row in index['LINKS']:
    assert row['a'] in allowed_endpoints and row['b'] in allowed_endpoints, row
    assert row['kind'] in {'rests_on', 'conditional_on', 'same', 'special_case_of',
                           'generalizes', 'sharpens', 'settles', 'partly_settles',
                           'refutes', 'reduces_to'}
for relation in genuine:
    rid = relation['relation_id']
    link_rows = audit['relation_link_rows'][rid]
    assert link_rows
    for line in link_rows:
        assert rid in index['LINKS'][line - 2]['written_at'], (rid, line)
for row in index['CHECKS']:
    assert row['eid'] in allowed_endpoints
    match = re.fullmatch(r'CHECK_EVENTS.tsv:(\d+)-(\d+)', row['record_at'])
    assert match and match[1] == match[2]
    event = events[int(match[1]) - 2]
    assert row['date'] == event['date'] and row['who'] == event['who']
    assert row['found'] == event['outcome']
assert atom_ids <= {row['eid'] for row in index['CHECKS']}
for name, digest in audit['input_sha256'].items():
    assert sha(ROOT / name) == digest, name
for name, digest in audit['output_sha256'].items():
    assert sha(ROOT / 'INDEX_STAGING' / name) == digest, name
repro = js('reviews/index_reproduction_receipt.json')
assert all(repro['byte_identical_outputs'].values())
assert repro['chapter_sha256'] == tex_sha
assert repro['index_audit_sha256'] == sha(ROOT / 'reviews/index_audit.json')
assert repro['check_events_sha256'] == sha(ROOT / 'CHECK_EVENTS.tsv')
passed('index schema, addresses, edges and event projections',
       'Six exact-schema tables; 259 entries, 486 links, 732 check rows, '
       '17 questions, 15 objects, 2 future-work items. All genuine literature '
       'relations trace to links. Check rows refer to 445 actual events plus '
       '287 source-atom projections; isolated reproduction was byte-identical.')

assert (ROOT / 'STACKS_ERRATA.tsv').read_bytes() == (OLD / 'STACKS_ERRATA.tsv').read_bytes()
assert len(table(ROOT / 'STACKS_ERRATA.tsv')[1]) == 11
assert len(table(ROOT / 'LITERATURE_ERRATA.tsv')[1]) == 3
manifest = js('SOURCE_MANIFEST.json')
assert len(manifest['sources']) == 23
for source in manifest['sources']:
    path = BASE / source['source_path']
    assert path.is_file(), str(path)
    assert path.stat().st_size == source['bytes'] and sha(path) == source['sha256']
    assert source['statements_and_pages_used']
reconstruction = js('program_outputs/reproduction.json')
assert reconstruction['PASS']
for name, comparison in reconstruction['comparisons'].items():
    assert comparison['identical'] and comparison['final_sha256'] == sha(ROOT / 'chapter' / name)
passed('errata, retrieved byte identities and chapter reproduction',
       '11 carried Stacks errata are byte-identical; 3 separately justified '
       'literature corrections; all 23 selected-source receipts match actual '
       'byte counts and SHA-256 values; TeX and bibliography reproduce exactly.')

candidates = [path for path in ROOT.rglob('*') if path.is_file()
              and '__pycache__' not in path.parts
              and path.suffix not in {'.pyc', '.zip'}
              and path.name != 'MANIFEST.sha256']
assert not list(ROOT.rglob('*.zip'))
assert [path.relative_to(ROOT).as_posix() for path in candidates
        if path.suffix.lower() == '.pdf'] == ['chapter/stratifications.pdf']
by_size = collections.defaultdict(list)
for path in candidates:
    by_size[path.stat().st_size].append(path)
duplicates = []
candidate_hashes = {path: sha(path) for path in candidates}
for original in INPUT.rglob('*'):
    if not original.is_file() or original.stat().st_size not in by_size:
        continue
    digest = sha(original)
    for candidate in by_size[original.stat().st_size]:
        if candidate_hashes[candidate] == digest:
            duplicates.append({'returned': candidate.relative_to(ROOT).as_posix(),
                               'input': original.relative_to(INPUT).as_posix()})
assert all(row['returned'] == 'STACKS_ERRATA.tsv' for row in duplicates), duplicates
passed('archive candidate source-copy screening',
       'No nested ZIP or third-party PDF. Byte comparison with the entire '
       'unpacked input finds only the explicitly required carried '
       'STACKS_ERRATA.tsv unchanged. Separate authored-content review covers '
       'source extracts and the scope of short exact erratum quotations.')

receipt = {
    'date_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
    'who': 'GPT-6 Astra Pro at effort not exposed, run STACKS_EXT_01_LIBRARY, /root',
    'scope': 'Final structural and evidence-consistency validation; not an independent mathematical proof.',
    'command': 'python STACKS_EXT_01_LIBRARY_final/programs/validate_release.py --input input --work work',
    'PASS': True, 'checks': CHECKS, 'chapter_sha256': tex_sha,
    'pdf_sha256': pdf_sha, 'literature_sha256': sha(ROOT / 'LITERATURE.tsv'),
    'check_events_sha256': sha(ROOT / 'CHECK_EVENTS.tsv'),
    'index_counts': counts, 'unchanged_input_matches': duplicates,
    'validator_sha256': sha(Path(__file__)),
}
(ROOT / 'program_outputs/release_validation.json').write_text(json.dumps(receipt, indent=2) + '\n')
report = ['# Final release validation', '', 'Result: **PASS**.', '',
          receipt['scope'], '', f"Executed: `{receipt['command']}`", '',
          f"UTC receipt: {receipt['date_utc']}", '']
for check in CHECKS:
    report.extend([f"## {check['check']}", '', check['detail'], ''])
(ROOT / 'reviews/release_validation.md').write_text('\n'.join(report))
print(json.dumps(receipt, indent=2))
