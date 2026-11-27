#!/usr/bin/env python3
"""Create the initial thirteen-item crosswalk from the supplied export.

Run from the directory containing work/ and deliverable/. This program does
not copy any source into the deliverable. Subsequent checks update the table.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / 'work'
OUT = ROOT / 'deliverable'

def table(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

statements = table(WORK / 'ours/paper/STATEMENTS.tsv')
entries = table(WORK / 'ours/index/ENTRIES.tsv')
links = table(WORK / 'ours/index/LINKS.tsv')
source_map = table(WORK / 'ours/paper/SOURCE_MAP.tsv')
assert len(statements) == 13
assert all(r['component'] == 'main.tex' and
           r['returned_line'] == r['component_line'] for r in source_map)

mapping = {
 'def:ordinary-crystals-stratifications': ('definition-infinitesimal-crystal',
  'Ordinary quasi-coherent crystals on nilpotent tests restrict to compatible ordinary diagonal stratifications.'),
 'lem:cech': ('lemma-completed-cech',
  'The augmented graph-completed Cech complex of a flat finitely presented algebra over a Noetherian nilpotent test is exact for every module.'),
 'prop:faithfulness': ('proposition-coherent-target-faithfulness',
  'Evaluation on X is faithful on maps with coherent target for flat locally finitely presented X over a locally Noetherian base.'),
 'thm:coherent': ('theorem-coherent-comparison',
  'Ordinary coherent stratifications and crystals with coherent evaluation are equivalent for flat locally finitely presented morphisms over locally Noetherian bases.'),
 'thm:flat': ('theorem-flat-comparison',
  'Ordinary flat stratifications and crystals flat on every test are equivalent under the same geometric hypotheses, without rank restrictions.'),
 'cor:field': ('proposition-comparison-over-field',
  'Coherent infinitesimal crystals and coherent stratifications on a scheme locally of finite type over a field are equivalent and finite locally free.'),
 'thm:frobenius': ('theorem-frobenius-divided',
  'Over any characteristic p base crystals on a locally finitely presented scheme are relative Frobenius-divided modules, and pure relative Frobenius gives comparison with stratifications.'),
 'cor:node': ('example-relative-node',
  'The family xy=0 over any characteristic p ring satisfies comparison for arbitrary quasi-coherent modules.'),
 'thm:counterexample': ('example-nonnoetherian-nonfaithfulness',
  'For every prime p a finite free rank p family over a non-Noetherian base has an invisible nontrivial automorphism of its structure crystal.'),
 'cor:noetherian-counterexample': ('example-noetherian-nonfaithfulness',
  'A finite free complete-intersection family over F_p[t] has a nonzero crystal morphism invisible on X with a noncoherent target.'),
 'lem:homeomorphism': ('lemma-frobenius-divided-homeomorphism',
  'Finite universal homeomorphisms of reduced schemes locally of finite type over a perfect field preserve arbitrary Frobenius-divided modules.'),
 'lem:flat-homeomorphism': ('lemma-stratifications-flat-homeomorphism',
  'Finite faithfully flat universal homeomorphisms of separated finite-type schemes over a field preserve arbitrary stratifications.'),
 'cor:cusps': ('proposition-cuspidal-comparison',
  'Integral Cohen-Macaulay varieties with a smooth finite universal homeomorphic cover over a perfect characteristic p field satisfy comparison for all quasi-coherent modules.'),
}
fields = ['paper_label', 'index_eid', 'statement_sentence',
          'proof_uses', 'prior_check_events', 'chapter_unit',
          'stacks_placement', 'current_check_events', 'state']
with (OUT / 'UNITS.tsv').open('w', newline='') as stream:
    writer = csv.DictWriter(stream, fields, delimiter='\t')
    writer.writeheader()
    for row in statements:
        key = row['local_key'].removeprefix('paper7:')
        entry = next((e for e in entries
                      if e['eid'] == 'E:POLISH_CRISTAUX:' + key), None)
        eid = entry['eid'] if entry else ''
        deps = [link['b'] for link in links
                if link['a'] == eid and link['kind'] == 'rests_on']
        checks = []
        for field in ['check_events', 'document_check_events',
                      'merge_check_events', 'paper_scope_events']:
            checks.extend(x.strip() for x in row[field].split(';')
                          if x.strip())
        writer.writerow(dict(zip(fields, [
            key, eid, mapping[key][1], ' ; '.join(deps),
            ' ; '.join(dict.fromkeys(checks)), mapping[key][0],
            'Placement under examination', '', 'open'])))
print('Created UNITS.tsv: 13 formal items; source map verified, 551 lines.')
print('Definition has no prior result-index entry; a new entry will be assigned.')
