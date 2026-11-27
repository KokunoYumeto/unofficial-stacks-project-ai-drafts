#!/usr/bin/env python3
"""Create the final crosswalk, check-event table and exact-schema index.

This serializes the completed human-readable model reviews. It does not
turn compilation, a hash, or finite computational samples into a proof.
Run after record_source_reads.py and after the reviewed chapter is frozen.
"""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'deliverable'
WORK=ROOT/'work'
DATE='2026-11-27'
WHO='GPT-6 Astra Pro at effort not exposed, run STACKS_EXT_01'
READER=WHO+', /root/independent_frobenius'
EXPERT=WHO+', /root/independent_comparison'

def read_table(path):
    return list(csv.DictReader(path.open(newline=''), delimiter='\t'))

def write_table(path, fields, rows):
    with path.open('w', newline='') as f:
        w=csv.DictWriter(f, fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def joined(items):
    return ' ; '.join(dict.fromkeys(x for x in items if x))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

src=OUT/'chapter/stratifications.tex'
tex=src.read_text()
lines=tex.splitlines()
old_units=read_table(OUT/'UNITS.tsv')
assert len(old_units)==13
old_entries={r['eid']:r for r in read_table(WORK/'ours/index/ENTRIES.tsv')}
source_reads=json.loads((OUT/'SOURCE_RECEIPTS.json').read_text())
tags={r['label']:r['tag'] for r in source_reads['stacks']}
all_tags={r[1]:r[0] for r in csv.reader((WORK/'stacks/tags/tags').open())
          if len(r)==2 and not r[0].startswith('#')}
# Recover the pinned project's chapter numbers, before the extension is
# inserted. The ordinary chapter auxiliaries contain the section numbers.
chapter_numbers={}; counter=0
for line in (WORK/'stacks/chapters.tex').read_text().splitlines():
    reset=re.search(r'\\setcounter\{enumi\}\{(\d+)\}',line)
    if reset: counter=int(reset.group(1))
    match=re.search(r'\\item \\hyperref\[([\w-]+)-section-phantom\]',line)
    if match:
        if match.group(1)=='stratifications':
            counter+=1
            continue
        counter+=1
        chapter_numbers[match.group(1)]=counter
# The inserted chapter precedes some entries. Their pinned-source numbers
# are one less than the extension's recomputed visible list numbers.
ordered=list(chapter_numbers)
crystalline_number=chapter_numbers['crystalline']
for name in chapter_numbers:
    if chapter_numbers[name]>crystalline_number:
        chapter_numbers[name]-=1
published={r['key']:r for r in source_reads['published']}
paper_for={r['chapter_unit']:r['paper_label'] for r in old_units}
paper_for.update({
 'definition-diagonal-neighbourhoods':'def:ordinary-crystals-stratifications',
 'definition-stratification':'def:ordinary-crystals-stratifications',
 'remark-restriction':'def:ordinary-crystals-stratifications'})
primary={r['chapter_unit']:r for r in old_units}

marker=re.compile(r'\\begin\{(definition|lemma|proposition|theorem|example|remark)\}|\\section\{|\\phantomsection')
starts=[i for i,l in enumerate(lines) if marker.search(l)]
units=[]
for pos,start in enumerate(starts):
    end=(starts[pos+1] if pos+1<len(starts) else len(lines))
    block='\n'.join(lines[start:end])
    label=re.search(r'\\label\{([^}]+)\}',block).group(1)
    m=re.search(r'\\begin\{([^}]+)\}',lines[start])
    kind=m.group(1) if m else 'section'
    if kind!='section':
        statement_end=next(i for i in range(start,end) if lines[i]=='\\end{'+kind+'}')
    else:
        statement_end=end-1
        if label=='section-phantom': statement_end=start+1
    proofs=[i for i in range(start,end) if lines[i]=='\\begin{proof}']
    proof=''
    if proofs:
        pe=next(i for i in range(proofs[0],end) if lines[i]=='\\end{proof}')
        proof=f'chapter/stratifications.tex:{proofs[0]+1}-{pe+1}'
    elif kind in ['example','remark']:
        proof=f'chapter/stratifications.tex:{start+1}-{statement_end+1}'
    if kind in ['lemma','proposition','theorem']:
        assert len(proofs)==1,(label,proofs)
    units.append(dict(label=label,kind=kind,start=start+1,end=end,
                      statement_at=f'chapter/stratifications.tex:{start+1}-{statement_end+1}',
                      proof_at=proof,block=block))
assert len(units)==len(set(u['label'] for u in units))==38
unit_map={u['label']:u for u in units}
all_labels=set(unit_map)

def eid(u):
    if u['label'] in primary and primary[u['label']]['index_eid']:
        return primary[u['label']]['index_eid']
    return 'E:STACKS_EXT_01:'+u['label']

ids={u['label']:eid(u) for u in units}
outside_ids={k:'E:STACKS_EXT_01:source-'+k.lower() for k in published}

extra_uses={
 'remark-formally-smooth-comparison':['definition-stratification','definition-infinitesimal-crystal'],
 'lemma-test-enlargement':['definition-infinitesimal-crystal'],
 'lemma-completed-cech':['stacks:00MB','stacks:00MA'],
 'lemma-lift-stratification':['remark-derived-comparison','definition-stratification'],
 'proposition-comparison-over-field':['cite:ToniniZhang'],
 'theorem-frobenius-divided':['definition-frobenius-divided','stacks:08XA','stacks:023T','cite:Mesablishvili'],
 'proposition-cuspidal-comparison':['cite:BenZviNevins'],
 'example-relative-node':['definition-frobenius-divided'],
 'example-characteristic-two-witness':['lemma-invisible-section'],
}
credits={
 'section-introduction':'Grothendieck posed the qualified comparison question: cote 6, section 1.8, manuscript pp.4-5, PDF images6-7. Published and prior-model contributions are distinguished in the introduction.',
 'definition-diagonal-neighbourhoods':'Ordinary diagonal neighbourhood convention; Stacks principal parts Tag0H90; organized for this chapter.',
 'definition-stratification':'Grothendieck, Crystals and the de Rham cohomology of schemes, section4.2, pp.332-334. Definition convention expanded from the supplied paper.',
 'definition-infinitesimal-crystal':'Grothendieck, Crystals and the de Rham cohomology of schemes, sections4.1-4.2, pp.331-334. Ordinary pullback and site sizes made explicit.',
 'remark-formally-smooth-comparison':'Grothendieck, Crystals and the de Rham cohomology of schemes, section4.2, pp.332-334; cited classical result, not new.',
 'remark-derived-comparison':published['Jiang']['citation']+'; supported/complete translation by Stacks Tags0A6X,0A6W,0922,0925.',
 'lemma-coherent-full-faithfulness':'Separated into a chapter lemma from the supplied POLISH_CRISTAUX proof of thm:coherent, main.tex213-240; rewritten with exact existing Stacks Hom/completion citations in this run.',
 'lemma-lift-stratification':'Separated and expanded from the supplied POLISH_CRISTAUX proof of thm:coherent, main.tex242-251, and thm:flat continuation; derived input credited to Jiang, existing completion results to Stacks.',
 'lemma-invisible-section':'Uniform formulation extracted from the supplied POLISH_CRISTAUX counterexample proofs, main.tex378-447; current-run statement isolates their common arbitrary-coefficient section construction.',
 'theorem-coherent-comparison':'Grothendieck question, cote6 section1.8 manuscript pp.4-5, images6-7; ordinary coherent result from supplied POLISH_CRISTAUX/RESEARCH_SA15 work, using Jiang '+published['Jiang']['citation']+'.',
 'theorem-flat-comparison':'Ordinary flat result from supplied POLISH_CRISTAUX/RESEARCH_SA15 work, using Jiang derived comparison and Stacks nilpotent Tor-amplitude detection Tag0H75.',
 'proposition-comparison-over-field':'Tonini and Zhang, Algebraic and Nori fundamental gerbes, arXiv1605.01332v2, Theorem6.8(3),(4), pp.22-25; Proposition6.12, pp.23-24; ordinary comparison as proved in this chapter.',
 'theorem-frobenius-divided':'Supplied POLISH_CRISTAUX/RESEARCH_SA15 Frobenius construction; arbitrary-module pure descent due to Joyal--Tierney and Mesablishvili, Theorem4 p.41, already Stacks Tag08XA.',
 'proposition-cuspidal-comparison':'Ben-Zvi and Nevins, Cusps and D-modules, arXivmath0212094v3, Proposition2.11 pp.7-8, Theorem3.11(2) pp.11-12, Theorem4.3 pp.14-15, Remark4.5 p.16; ordinary crystal comparison from supplied paper via the chapter Frobenius theorem.',
}

events=[]
def event(event_id,statement_id,who,typ,outcome,scope,record_at):
    d=dict(event_id=event_id,statement_id=statement_id,date=DATE,who=who,
           type=typ,outcome=outcome,scope=scope,record_at=record_at)
    events.append(d); return event_id

index_entries=[]; index_links=[]; index_checks=[]; records=[]
def link(a,kind,b,via='',mapping='',where=''):
    index_links.append(dict(a=a,kind=kind,b=b,via=via,map=mapping,
                           written_at=where,recorded_by=WHO,date=DATE))

independent={
 'theorem-coherent-comparison':('independent_comparison','reviews/independent_comparison.md','19:48:53 UTC','7806c821a46b6247775b566fbe21c99bd6c5e3593f817ddf6da04212f56a89e6'),
 'theorem-flat-comparison':('independent_comparison','reviews/independent_comparison.md','19:48:53 UTC','7806c821a46b6247775b566fbe21c99bd6c5e3593f817ddf6da04212f56a89e6'),
 'theorem-frobenius-divided':('independent_frobenius','reviews/independent_frobenius.md','19:48:12 UTC','1c880dbd96c5c4521c689e56a2080dad0d4f2fc5385d9b6c80574d40c6592533'),
 'proposition-cuspidal-comparison':('independent_frobenius','reviews/independent_frobenius.md','19:48:12 UTC','1c880dbd96c5c4521c689e56a2080dad0d4f2fc5385d9b6c80574d40c6592533'),
 'example-nonnoetherian-nonfaithfulness':('independent_counterexamples','reviews/independent_counterexamples.md','19:44:32 UTC',''),
 'example-noetherian-nonfaithfulness':('independent_counterexamples','reviews/independent_counterexamples.md','19:44:32 UTC',''),
}
computations={
 'lemma-completed-cech':['outputs/descent_identities.json'],
 'theorem-frobenius-divided':['outputs/descent_identities.json','program_outputs/frobenius_and_cusp_checks.json'],
 'example-relative-node':['programs/outputs/node_cusp_counterexample_checks.json','program_outputs/frobenius_and_cusp_checks.json'],
 'proposition-cuspidal-comparison':['programs/outputs/node_cusp_counterexample_checks.json','program_outputs/frobenius_and_cusp_checks.json'],
 'lemma-invisible-section':['programs/outputs/independent_counterexample_checks.json','outputs/descent_identities.json'],
 'example-nonnoetherian-nonfaithfulness':['programs/outputs/independent_counterexample_checks.json','programs/outputs/node_cusp_counterexample_checks.json'],
 'example-noetherian-nonfaithfulness':['programs/outputs/independent_counterexample_checks.json','programs/outputs/node_cusp_counterexample_checks.json'],
 'example-characteristic-two-witness':['programs/outputs/independent_counterexample_checks.json'],
}

for n,u in enumerate(units,1):
    lab=u['label']; record_id=ids[lab]; paper=paper_for.get(lab,'new')
    writer=WHO+(', /root/independent_frobenius, with /root integration' if lab in {
       'section-relative-frobenius','definition-frobenius-divided','theorem-frobenius-divided',
       'example-relative-node','section-universal-homeomorphisms','lemma-frobenius-divided-homeomorphism',
       'lemma-stratifications-flat-homeomorphism','proposition-cuspidal-comparison'} else ', /root')
    refs=re.findall(r'\\ref\{([^}]+)\}',u['block'])
    deps=[]
    for ref in refs:
        if ref==lab: continue
        if ref in tags: deps.append('stacks:'+tags[ref])
        else:
            assert ref in all_labels,ref
            deps.append(ref)
    for c in re.findall(r'\\cite(?:\[[\s\S]*?\])?\{([^}]+)\}',u['block']):
        for key in c.split(','): deps.append('cite:'+key.strip())
    deps=list(dict.fromkeys(deps+extra_uses.get(lab,[])))
    check_ids=[]
    scope=(u['statement_at']+' ; '+u['proof_at']).strip(' ;')
    check_ids.append(event(f'SE01-T-{n:02}',record_id,WHO+', /root',
        'targeted proof check',
        'Checked; no mathematical refutation. Definitions/sections were checked for precise conventions and scope; proof-bearing units were checked whole. Required draft notation/wording corrections are incorporated.',
        scope+'; final source SHA256 '+sha(src),
        'reviews/chapter_expert_reading.md ; reviews/chapter_reader_reading.md ; reviews/final_revision_review.md'))
    check_ids.append(event(f'SE01-E-{n:02}',record_id,EXPERT,
        'targeted proof check',
        'Whole-chapter adversarial review and subsequent diff check found no outstanding mathematical correction.',
        scope+'; see the precise reviewed source hashes in the report',
        'reviews/chapter_expert_reading.md'))
    check_ids.append(event(f'SE01-R-{n:02}',record_id,READER,
        'targeted proof check',
        'Whole-chapter reader review; reported formula/convention clarifications were resolved. This is a reader check, not a second independent reconstruction or a complete independent source proof audit.',
        scope,
        'reviews/chapter_reader_reading.md'))
    if lab in independent:
        worker,path,tm,expected=independent[lab]
        current=sha(OUT/path)
        if expected: assert current==expected,(path,current)
        check_ids.append(event('SE01-I-'+lab,record_id,WHO+', /root/'+worker,
          'independent re-proof',
          'Statement-only reconstruction completed and frozen before manuscript comparison; same model as the writer, not a human or different-model check.',
          'Main statement '+paper+'; frozen '+DATE+' '+tm+'; SHA256 '+current,
          path))
    if lab in computations:
        for path in computations[lab]: assert (OUT/path).is_file(),path
        check_ids.append(event('SE01-C-'+lab,record_id,WHO+', /root',
          'computation or formal certificate',
          'Exact finite computations passed. These validate algebraic identities and witnesses over the reported ranges; the universal assertions are proved in the chapter, not certified by finite testing.',
          'Reported symbolic identities, monomial nilpotence bounds or explicit finite counterexample witnesses; not formal verification.',
          joined(computations[lab]+['outputs/computations_reexecuted.json'])))
    if lab=='lemma-test-enlargement':
        check_ids.append(event('SE01-T-TEST-EDGE',record_id,EXPERT,
            'targeted proof check','No extra hypothesis or proof amendment needed.',
            'Non-Noetherian base, arbitrary modules and test ideals; nonseparated/nonqc charts; two/triple graph refinements and arbitrary morphisms.',
            'reviews/test_enlargement_edge_cases.md'))
    old=old_entries.get(record_id)
    source_origin={
      'remark-formally-smooth-comparison':'outside: '+published['Grothendieck1968']['citation'],
      'remark-derived-comparison':'outside: '+published['Jiang']['citation']+' ; known: The Stacks Project, Tags0A6X,0A6W,0922,0925',
      'remark-nilpotent-connectivity':'known: The Stacks Project; exact source statements cited in this remark; current-run exposition of their application'}
    if lab in source_origin:
        provenance={'result':source_origin[lab],
                    'writer':writer+'; current-run exposition/application, not a claim of a new source theorem',
                    'effort_note':'Current effort is not exposed; no unreported level is inferred.'}
    elif old:
        provenance={'result':old['provenance'],
                    'prior_run_ids':old['run_ids'],
                    'writer':writer,
                    'effort_note':'Current effort is not exposed; no unreported effort level is inferred. Prior provenance is retained verbatim.'}
    else:
        provenance={'result':('Supplied POLISH_CRISTAUX proof argument separated into a new chapter unit; see credit for exact paper proof locator' if lab in {'lemma-coherent-full-faithfulness','lemma-lift-stratification','lemma-invisible-section'} else WHO+', chapter definitions, bridge or exposition'),
                    'writer':writer,
                    'effort_note':'Effort is not exposed; no level is inferred.'}
    credit=credits.get(lab,
        ('Supplied paper POLISH_CRISTAUX, '+paper+'; prior model/run provenance retained. Proof rewritten and checked in run STACKS_EXT_01.' if paper!='new' else
         'Chapter bridge or exposition by run STACKS_EXT_01; existing sources are credited in uses.'))
    records.append(dict(label=lab,kind=u['kind'],renders=paper,
        index_eid='' if u['kind']=='section' else record_id,same_as='',
        credit=credit,provenance=provenance,uses=deps,checks=check_ids,
        status='checked',licence='CC0-1.0'))
    if u['kind']=='section': continue
    ikind={'definition':'construction','remark':'claim','example':'counterexample' if 'nonfaithfulness' in lab else 'construction'}.get(u['kind'],u['kind'])
    index_entries.append(dict(eid=record_id,kind=ikind,
        statement_at=u['statement_at'],also_at=joined('cite: supplied prior index/archive locator '+x.strip() for x in joined([old['statement_at'],old['also_at']]).split(' ; ')) if old else '',
        run_ids=joined([old['run_ids'] if old else '', 'STACKS_EXT_01:'+lab]),
        proof_at=u['proof_at'],questions='Q:area-padic-crystalline',
        objects='O:crystalline-cohomology ; O:descent ; O:ordinary-stratification ; O:infinitesimal-crystal',
        provenance=(source_origin[lab] if lab in source_origin else joined([old['provenance'] if old else '', 'ours: STACKS_EXT_01 (GPT-6 Astra Pro at effort not exposed)'])),
        recorded_by=WHO,date=DATE))
    for dep in deps:
        if dep.startswith('stacks:'): target='E:stacks:tag-'+dep.split(':')[1]
        elif dep.startswith('cite:'): target=outside_ids[dep.split(':',1)[1]]
        elif unit_map[dep]['kind']!='section': target=ids[dep]
        else: continue
        link(record_id,'rests_on',target,where=u['proof_at'] or u['statement_at'])

for r in source_reads['stacks']:
    label=r['label']; tag=r['tag']; rr=r['reads'][0]
    path=rr.get('path',rr.get('file'))
    stem=Path(path).stem; short=label[len(stem)+1:]
    aux=(WORK/path).with_suffix('.aux')
    a=aux.read_text()
    m=re.search(r'\\newlabel\{'+re.escape(short)+r'\}\{\{([^}]+)\}',a)
    assert m,(label,aux)
    ss=(WORK/path).read_text().splitlines()
    li=next(i for i,l in enumerate(ss) if '\\label{'+short+'}' in l)
    st=next(j for j in range(li,-1,-1) if re.match(r'\\begin\{',ss[j]))
    kind=re.search(r'\\begin\{([^}]+)\}',ss[st]).group(1)
    cite=f'The Stacks Project, {kind.title()} {chapter_numbers[stem]}.{m.group(1)} (Tag {tag}), pinned commit a04446e, {path}, label {short}'
    se='E:stacks:tag-'+tag
    index_entries.append(dict(eid=se,kind=kind if kind in ['lemma','proposition','theorem'] else 'construction' if kind=='definition' else 'claim',
        statement_at='cite: '+cite,also_at='',run_ids='',proof_at='cite: '+cite,
        questions='Q:area-padic-crystalline',objects='O:descent',provenance='known: The Stacks Project',recorded_by=WHO,date=DATE))
    event('SE01-S-'+tag,se,rr.get('reviewer',rr.get('reader',WHO)),
          'used and rechecked in this run',
          'Exact source statement and application read and checked; see source receipt for scope, line ranges and hashes. Reported errata are isolated in STACKS_ERRATA.tsv.',
          rr.get('exact_scope',rr.get('scope','')),
          'SOURCE_RECEIPTS.json ; '+rr['receipt_file'])

for key,r in published.items():
    pe=outside_ids[key]
    index_entries.append(dict(eid=pe,kind='conjecture' if key=='GrothendieckNotes' else 'claim',
        statement_at='cite: '+r['citation'],also_at='',run_ids='',proof_at='' if key=='GrothendieckNotes' else 'cite: '+r['citation'],
        questions='Q:area-padic-crystalline',objects='O:crystalline-cohomology ; O:descent',
        provenance='outside: '+r['citation'],recorded_by=WHO,date=DATE))
    event('SE01-P-'+key,pe,r['reviewer'],'used and rechecked in this run',
          'Read at the supplied primary source and checked at the stated scope; exact locators and source-build limitations recorded.',
          r['scope'],'SOURCE_RECEIPTS.json ; reviews/tex_bootstrap_and_source_locators.md')

link(ids['theorem-coherent-comparison'],'settles','Q:grothendieck-cote6-qualified-comparison',
     mapping='Ordinary restriction/evaluation is an equivalence for flat locally finitely presented X/S over locally Noetherian S with coherent evaluation, in every characteristic.',
     where=unit_map['theorem-coherent-comparison']['statement_at'])
link(ids['theorem-coherent-comparison'],'partly_settles','Q:area-padic-crystalline',
     mapping='Settles the specified ordinary coherent coefficient comparison, not a general statement about crystalline cohomology or arbitrary inverse limits.',
     where=unit_map['section-scope']['statement_at'])
link(ids['example-relative-node'],'special_case_of',ids['theorem-frobenius-divided'],
     mapping='The explicit source-linear Frobenius splitting makes each relative Frobenius pure.',
     where=unit_map['example-relative-node']['statement_at'])
link(ids['proposition-comparison-over-field'],'special_case_of',ids['theorem-coherent-comparison'],
     via=outside_ids['ToniniZhang'],mapping='Over a field the finite-type hypotheses hold; the additional local freeness uses Tonini--Zhang.',
     where=unit_map['proposition-comparison-over-field']['proof_at'])
link(ids['example-nonnoetherian-nonfaithfulness'],'partly_settles','Q:comparison-weaker-base-hypotheses',
     mapping='Rules out removing the base hypothesis without replacement, even for rank-one locally free coefficients.',
     where=unit_map['example-nonnoetherian-nonfaithfulness']['statement_at'])
link(ids['example-noetherian-nonfaithfulness'],'partly_settles','Q:comparison-arbitrary-coefficients',
     mapping='A regular Noetherian base alone does not suffice for faithfulness with arbitrary quasi-coherent coefficients.',
     where=unit_map['example-noetherian-nonfaithfulness']['statement_at'])
link(ids['proposition-cuspidal-comparison'],'partly_settles','Q:comparison-arbitrary-coefficients',
     mapping='Supplies a class with arbitrary-coefficient equivalence for which the sufficient Frobenius-purity condition fails.',
     where=unit_map['proposition-cuspidal-comparison']['statement_at'])

# Errata are separate suggestions. No source statement or proof is edited.
errata=read_table(OUT/'reviews/core_stacks_errata.tsv')
errata.extend(read_table(OUT/'reviews/nilpotent_connectivity_errata.tsv'))
for r in read_table(OUT/'reviews/discovered_stacks_errata.tsv'):
    path,ln=r.pop('file_and_line').rsplit(':',1)
    r['file']=path;r['line']=ln;errata.append(r)
new_errata=[
 ('0H90','algebra-lemma-principal-parts-diagonal','stacks/algebra.tex','34938-34939',
  'the universal differential operators of order $k$ / to the map given by',
  'the universal differential operator of order $k$ / corresponds to the map given by',
  'One universal operator is identified by the displayed isomorphism; the printed sentence is missing its verb. The mathematical identification is valid.'),
 ('07KQ','crystalline-lemma-homotopy-tensor','stacks/crystalline.tex','2768-2774',
  'If $I_* \\subset A_*$ is a cosimplicial ideal, then the induced maps [between completions] are homotopic.',
  'If $\\varphi_*$ and $\\psi_*$ are homotopic, and $I_* \\subset A_*$ is a cosimplicial ideal, then the induced maps [between completions] are homotopic.',
  'The initial hypotheses require only two homomorphisms. Constant F_2, zero/identity maps, and I=0 refute the unconditional printed clause. Corrected conditional statement and full proof: reviews/additional_errata_review.md, ERRATA:07KQ:item-completion-corrected.'),
 ('07KQ','crystalline-lemma-homotopy-tensor','stacks/crystalline.tex','2780',
  'h : M_* \\longrightarrow \\Hom(\\Delta[1], N_*)',
  'h : K_* \\longrightarrow \\Hom(\\Delta[1], M_*)',
  'The statement has source K_* and target M_*; N_* is undefined.'),
 ('07KQ','crystalline-lemma-homotopy-tensor','stacks/crystalline.tex','2785',
  '\\prod\\nolimits_{\\alpha \\in \\Delta[1]_n} K_n',
  '\\prod\\nolimits_{\\alpha \\in \\Delta[1]_n} M_n',
  'The components of the homotopy have target M_n.'),
 ('07KQ','crystalline-lemma-homotopy-tensor','stacks/crystalline.tex','2792',
  'h_{m, \\alpha} \\circ M_*(f) = N_*(f) \\circ h_{n, \\alpha \\circ f}',
  'h_{m, \\alpha} \\circ K_*(f) = M_*(f) \\circ h_{n, \\alpha \\circ f}',
  'Both sides must have source K_n and target M_m; compare the read homotopy equation Tag07KB.'),
 ('07KQ','crystalline-lemma-homotopy-tensor','stacks/crystalline.tex','2813',
  '\\wedge_{A_n}(K_n)', '\\wedge^i_{A_n}(K_n)',
  'The map is the ith exterior power; the target already has the exponent i.')]
errata_fields=['tag','label','file','line','printed_text','proposed_text','reason']
errata.extend(dict(zip(errata_fields,r)) for r in new_errata)
write_table(OUT/'STACKS_ERRATA.tsv',errata_fields,errata)

def add_errata_source(tag,label,kind='lemma'):
    target='E:stacks:tag-'+tag
    if any(r['eid']==target for r in index_entries):return target
    stem=next(p.stem for p in sorted((WORK/'stacks').glob('*.tex'),key=lambda p:-len(p.stem)) if label.startswith(p.stem+'-'))
    short=label[len(stem)+1:]
    aux=(WORK/'stacks'/f'{stem}.aux').read_text()
    m=re.search(r'\\newlabel\{'+re.escape(short)+r'\}\{\{([^}]+)\}',aux)
    assert m,label
    citation=f'The Stacks Project, {kind.title()} {chapter_numbers[stem]}.{m.group(1)} (Tag {tag}), pinned commit a04446e, stacks/{stem}.tex, label {short}'
    index_entries.append(dict(eid=target,kind=kind if kind!='equation' else 'claim',
       statement_at='cite: '+citation,also_at='',run_ids='',proof_at='cite: '+citation,
       questions='Q:area-padic-crystalline',objects='O:descent',
       provenance='known: The Stacks Project',recorded_by=WHO,date=DATE))
    return target
for tag,label in [('07KQ','crystalline-lemma-homotopy-tensor'),('0EUI','morphisms-lemma-make-universal-homeo')]:
    add_errata_source(tag,label)
add_errata_source('07KB','simplicial-equation-property-homotopy-cosimplicial','equation')
report=(OUT/'reviews/additional_errata_review.md').read_text().splitlines()
cstart=next(i+1 for i,l in enumerate(report) if l=='### Counterexample to the printed assertion')
rstart=next(i+1 for i,l in enumerate(report) if l=='### Corrected statement and complete proof')
rend=next(i for i,l in enumerate(report) if l=='### Original finite computation supporting the counterexample')
counter_id='E:STACKS_EXT_01:erratum-07kq-counterexample'
correct_id='E:STACKS_EXT_01:erratum-07kq-completion-corrected'
for e,kind,start,end,runid in [
 (counter_id,'counterexample',cstart,rstart-1,'ERRATA:07KQ:item-completion'),
 (correct_id,'lemma',rstart,rend,'ERRATA:07KQ:item-completion-corrected')]:
    loc=f'reviews/additional_errata_review.md:{start}-{end}'
    index_entries.append(dict(eid=e,kind=kind,statement_at=loc,also_at='',run_ids='STACKS_EXT_01:'+runid,
      proof_at=loc,questions='Q:area-padic-crystalline',objects='O:descent',
      provenance='ours: STACKS_EXT_01 (GPT-6 Astra Pro at effort not exposed)',recorded_by=WHO,date=DATE))
event('SE01-ERR-07KQ-REFUTED','E:stacks:tag-07KQ',EXPERT,'refuted',
      'Printed item(4) is false without an original homotopy; refined statement id '+correct_id+' (ERRATA:07KQ:item-completion-corrected).',
      'Only item(4), as printed at crystalline.tex2768-2774; no claim that the other conditional items are false.',
      'reviews/additional_errata_review.md ; programs/output/completion_erratum.json')
event('SE01-ERR-07KQ-COUNTER',counter_id,EXPERT,'targeted proof check',
      'Direct degree-zero/degree-one naturality proves constant zero and identity maps are not homotopic; I=0 leaves them unchanged.',
      'Constant F_2 ring/modules, rank one, zero ideal; same argument works over Z.',
      'reviews/additional_errata_review.md')
event('SE01-ERR-07KQ-CORRECTED',correct_id,EXPERT,'targeted proof check',
      'Corrected conditional statement proved by passing every linear homotopy component and its equations to ideal-power quotients and inverse limits.',
      'No Noetherianity, flatness, finite-generation, or exactness-of-limits hypothesis is needed.',
      'reviews/additional_errata_review.md')
event('SE01-ERR-07KQ-COMPUTATION',counter_id,EXPERT,'computation or formal certificate',
      'Exact F_2 enumeration of32 low-degree component assignments permits only equal endpoints; normalized H0 difference1 cannot be a boundary.',
      'Finite arithmetic support for the direct counterexample proof; not formal verification of the full corrected lemma.',
      'programs/output/completion_erratum.json')
for tag in sorted(set(r['tag'] for r in errata)-{'07KQ'}):
    event('SE01-ERR-'+tag,'E:stacks:tag-'+tag,WHO+', /root',
          'used and rechecked in this run','Textual correction verified; statement remains valid at its stated scope.',
          joined(r['file']+':'+r['line'] for r in errata if r['tag']==tag),
          'STACKS_ERRATA.tsv ; reviews/additional_errata_review.md ; reviews/core_stacks_errata.tsv ; reviews/discovered_stacks_errata.tsv')
link(counter_id,'refutes','E:stacks:tag-07KQ',mapping='Refutes only the unconditional printed completion item(4), using I=0 and two distinct constant maps.',where=f'reviews/additional_errata_review.md:{cstart}-{rstart-1}')
link(counter_id,'rests_on','E:stacks:tag-07KB',where=f'reviews/additional_errata_review.md:{cstart}-{rstart-1}')
link(correct_id,'rests_on','E:stacks:tag-07KB',where=f'reviews/additional_errata_review.md:{rstart}-{rend}')

for row in old_units:
    record=next(r for r in records if r['label']==row['chapter_unit'])
    row['index_eid']=record['index_eid']
    row['proof_uses']=joined(record['uses'])
    row['stacks_placement']='No same statement in the pinned Stacks source; see PLACEMENT.tsv. Existing algebra/descent ingredients are cited, not reproved.'
    row['current_check_events']=joined(record['checks'])
    row['state']='checked'
write_table(OUT/'UNITS.tsv',list(old_units[0]),old_units)
(OUT/'RECORDS.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records))

event_fields=['event_id','statement_id','date','who','type','outcome','scope','record_at']
write_table(OUT/'CHECK_EVENTS.tsv',event_fields,events)
type_map={'targeted proof check':'targeted-proof-check','independent re-proof':'independent-re-proof',
          'computation or formal certificate':'computation-or-formal-certificate',
          'used and rechecked in this run':'used-and-rechecked','refuted':'refuted'}
entry_ids={r['eid'] for r in index_entries}
for i,e in enumerate(events,2):
    if e['statement_id'] not in entry_ids: continue
    index_checks.append(dict(eid=e['statement_id'],date=e['date'],who=e['who'],
        type=type_map[e['type']],scope=e['scope'],found=e['outcome'],
        record_at=f'CHECK_EVENTS.tsv:{i}-{i}',recorded_by=WHO))

idx=OUT/'INDEX_STAGING';idx.mkdir(exist_ok=True)
write_table(idx/'ENTRIES.tsv',['eid','kind','statement_at','also_at','run_ids','proof_at','questions','objects','provenance','recorded_by','date'],index_entries)
write_table(idx/'LINKS.tsv',['a','kind','b','via','map','written_at','recorded_by','date'],index_links)
write_table(idx/'CHECKS.tsv',['eid','date','who','type','scope','found','record_at','recorded_by'],index_checks)
questions=[
 ('Q:area-algebraic-geometry','What did our runs prove, reduce or refute in algebraic geometry?','','O:crystalline-cohomology','cite: supplied ours/index/AREAS.md, Q:area-algebraic-geometry'),
 ('Q:area-padic-crystalline','What did our runs prove, reduce or refute about p-adic and crystalline cohomology, divided powers, Frobenius and inertia?','Q:area-algebraic-geometry','O:crystalline-cohomology','cite: supplied ours/index/AREAS.md, Q:area-padic-crystalline'),
 ('Q:grothendieck-cote6-qualified-comparison','Does ordinary restriction identify coherent infinitesimal crystals and coherent stratifications for flat locally finitely presented morphisms over locally Noetherian bases?','Q:area-padic-crystalline','O:infinitesimal-crystal ; O:ordinary-stratification','cite: Grothendieck cote6, section1.8, manuscript pp.4-5, PDF images6-7'),
 ('Q:comparison-arbitrary-coefficients','Which flat finitely presented morphisms have equivalent ordinary crystal and stratification categories for all quasi-coherent coefficients?','Q:area-padic-crystalline','O:infinitesimal-crystal ; O:ordinary-stratification',unit_map['section-scope']['statement_at']),
 ('Q:comparison-weaker-base-hypotheses','Which hypotheses on a non-Noetherian base suffice for ordinary coherent crystal and stratification comparison?','Q:area-padic-crystalline','O:infinitesimal-crystal ; O:ordinary-stratification',unit_map['section-scope']['statement_at']),
]
write_table(idx/'QUESTIONS.tsv',['qid','question','parent','objects','asked_at','recorded_by','date'],[
 dict(qid=q,question=t,parent=p,objects=o,asked_at=a,recorded_by=WHO,date=DATE) for q,t,p,o,a in questions])
objects=[
 ('O:crystalline-cohomology','crystalline cohomology and crystals','H_cris ; crystals ; Dieudonne modules','cite: supplied ours/index/OBJECT_MAP.tsv, O:crystalline-cohomology'),
 ('O:descent','flatness and descent','faithfully flat ; fpqc ; fppf ; descent datum','cite: supplied ours/index/OBJECT_MAP.tsv, O:descent'),
 ('O:ordinary-stratification','ordinary stratification','Strat(X/S) ; epsilon_n',unit_map['definition-stratification']['statement_at']),
 ('O:infinitesimal-crystal','quasi-coherent infinitesimal crystal','Crys(X/S) ; E ; E_T',unit_map['definition-infinitesimal-crystal']['statement_at']),
 ('O:relative-frobenius-divided-module','relative Frobenius divided module','Fdiv(X/S) ; M_n ; X_n ; F_n',unit_map['definition-frobenius-divided']['statement_at'])]
write_table(idx/'OBJECTS.tsv',['oid','name','also_written_as','defined_at','recorded_by','date'],[
 dict(oid=o,name=n,also_written_as=s,defined_at=d,recorded_by=WHO,date=DATE) for o,n,s,d in objects])
write_table(idx/'TODO.tsv',['action','target','owner','why','recorded_by','date'],[
 dict(action='research',target=q,owner='future mathematical work',why=why,recorded_by=WHO,date=DATE)
 for q,why in [
 ('Q:comparison-arbitrary-coefficients','The chapter gives sufficient cases and counterexamples; it does not characterize all morphisms.'),
 ('Q:comparison-weaker-base-hypotheses','The non-Noetherian example excludes an unrestricted extension; weaker sufficient base assumptions are not classified here.')]])

placement=[]
placement_reasons={
 'def:ordinary-crystals-stratifications':'07IS defines crystals on divided-power tests; 0H90 identifies principal-parts quotients. Neither supplies the precise ordinary small/big-site convention and compatible diagonal data used here.',
 'lem:cech':'00MA and00MB supply exact finite-module completion and flatness. The specific arbitrary-coefficient graph-completed augmented Cech statement is obtained by the explicit extra codegeneracy and finite nilpotent filtration.',
 'prop:faithfulness':'00DV,00IP,00HR supply the nilpotent Nakayama, finite-target Krull-intersection and local faithful-flatness inputs. The ordinary coherent-target crystal-faithfulness statement is not those individual algebra assertions.',
 'thm:coherent':'The pinned crystalline chapter treats divided powers. Stacks supplies the completion, Hom, torsion/complete and flatness ingredients, but not this ordinary coherent comparison. Jiang supplies the derived finite-type equivalence; the unbounded-connectivity/H0 and arbitrary-test passages are proved here.',
 'thm:flat':'0H75 is the exact existing nilpotent Tor-amplitude detection theorem and0654 identifies amplitude[0,0] with an ordinary flat module; these replace duplicate algebra arguments. The crystal/stratification equivalence also needs Jiang and the explicit ordinary-site bridges.',
 'cor:field':'The full comparison follows from the chapter coherent theorem; finite local freeness is the published Tonini--Zhang theorem, not an assertion located in the pinned Stacks crystalline chapter.',
 'thm:frobenius':'023T and08XA are the existing exact ordinary module-descent inputs. Relative Frobenius definitions/finiteness are present, but not the stated arbitrary-base equivalence of ordinary crystals and divided systems or its full pure-relative-Frobenius comparison.',
 'cor:node':'The source-linear splitting of this relative node is an explicit application of pure descent08XA and the chapter Frobenius theorem; no identical ordinary-crystal family example was located.',
 'thm:counterexample':'No identical ordinary-crystal nonfaithfulness example was located. A failure at one Frobenius level would not suffice; the chapter proves the section on every test and detects it on a finite square-zero test.',
 'cor:noetherian-counterexample':'00OQ supplies regularity of F_p[t]. The compatible invisible crystal morphism with noncoherent target is the additional example, not a contradiction to any coherent-target or flat-coefficient Stacks assertion.',
 'lem:homeomorphism':'0CNF supplies the existing pointwise p-power assertion. The common-exponent finite-generator step and the shifted inverse on arbitrary divided systems are the extra categorical argument; the long conductor proof is omitted.',
 'lem:flat-homeomorphism':'023T gives effective descent of arbitrary quasi-coherent modules; nilpotent diagonals follow from the read universal-injectivity and Noetherian results. Descent of the whole ordinary stratification needs the four-coordinate compatibility proved here.',
 'cor:cusps':'Ben-Zvi--Nevins already prove the needed ordinary-stratification equivalence along the cuspidal quotient, so that result is cited instead of reproved. The ordinary crystal comparison combines it with the chapter Frobenius/invariance results; the cusp and nonpurity calculation is explicit.'}
for row in old_units:
    lab=row['chapter_unit']
    rec=next(r for r in records if r['label']==lab)
    nearby=('07IS ; 0H90' if row['paper_label'].startswith('def:') else
            joined(d.split(':')[1] for d in rec['uses'] if d.startswith('stacks:')))
    placement.append(dict(item=row['paper_label'],chapter_label=lab,relation='none for the full ordinary statement',
        stacks_tags=nearby,source_labels='See SOURCE_RECEIPTS.json for exact labels and scoped source reads.',
        decision='Render the full paper result; cite the existing source ingredients in its proof.',
        reason=placement_reasons[row['paper_label']],
        checked_by=WHO,date=DATE))
for u in units:
    if u['kind']=='section' or u['label'] in paper_for:continue
    rec=next(r for r in records if r['label']==u['label'])
    placement.append(dict(item=u['label'],chapter_label=u['label'],
        relation='known statement cited' if u['label'] in ['remark-formally-smooth-comparison','remark-derived-comparison','remark-nilpotent-connectivity'] else 'additional definition, bridge or explicit worked form',
        stacks_tags=joined(d.split(':')[1] for d in rec['uses'] if d.startswith('stacks:')),
        source_labels=joined(rec['uses']),
        decision='Cite the established result and explain the required conventions.' if u['kind']=='remark' else 'Give the precise additional form and its full argument; retain existing inputs as citations.',
        reason=('The full upper-bound assertion is already More Algebra0H82(1); the H0 formula is the total-degree-zero specialization of061Z. The duplicated filtration proof was removed and these existing results are cited.' if u['label']=='remark-nilpotent-connectivity' else
                'The unit isolates a form needed by the ordinary comparison or works an explicit calculation. Exact dependencies and complete scope are in the source receipts and whole-chapter reviews.'),
        checked_by=WHO,date=DATE))
for r in source_reads['stacks']:
    rr=r['reads'][0]
    placement.append(dict(item=r['label'],chapter_label='',relation='existing exact ingredient (sometimes more general)',
        stacks_tags=r['tag'],source_labels=r['label'],decision='Cite by label; do not duplicate this proof.',
        reason=rr.get('exact_scope',rr.get('scope','')),checked_by=rr.get('reviewer',rr.get('reader',WHO)),date=DATE))
for key,r in published.items():
    placement.append(dict(item='cite:'+key,chapter_label='',relation='outside source retained' if key!='Mesablishvili' else 'same module-descent result already in Stacks',
        stacks_tags='08XA' if key=='Mesablishvili' else '',source_labels=r['citation'],
        decision='Credit outside source; use Stacks08XA for the proof input.' if key=='Mesablishvili' else 'Use exact published statement and scope; prove only the additional form needed in the chapter.',
        reason=r['scope'],checked_by=r['reviewer'],date=DATE))
write_table(OUT/'PLACEMENT.tsv',['item','chapter_label','relation','stacks_tags','source_labels','decision','reason','checked_by','date'],placement)

assert all(r['b'] in entry_ids or r['b'].startswith('Q:') for r in index_links)
assert len({e['event_id'] for e in events})==len(events)
print(json.dumps({'chapter_sha256':sha(src),'paper_items':len(old_units),'chapter_units':len(units),
  'formal_units':sum(u['kind']!='section' for u in units),'independent_reproof_events':len(independent),
  'check_events':len(events),'index_entries':len(index_entries),'index_links':len(index_links),
  'index_checks':len(index_checks),'placement_rows':len(placement)},indent=2))
