#!/usr/bin/env python3
"""Emit metadata-only receipts for source units actually read by the worker.
Run from the top working folder containing work/stacks and deliverable/.
No source extraction is included in the emitted deliverables.
"""
from pathlib import Path
import hashlib,json,re,csv
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'work'
OUT=ROOT/'deliverable'/'reviews'
OUT.mkdir(parents=True,exist_ok=True)
scopes={
'algebra-lemma-NAK': 'Nakayama in twelve forms; parts (9)-(12) require a nilpotent ideal and impose no prior finiteness on the module. Part (12) lifts generators of M/IM, giving finiteness from a finite quotient generating set.',
'algebra-lemma-completion-tensor': 'For a Noetherian ring and any ideal, adic completion preserves injections and short exact sequences of finite modules, and the completion of a finite module is its tensor product with the completed ring.',
'algebra-lemma-completion-flat': 'For a Noetherian ring and any ideal, the ring completion is flat and completion is exact on finite modules.',
'algebra-lemma-completion-complete': 'For a Noetherian ring and any module, adic completion is complete and has the expected quotients modulo powers of the ideal; no coefficient finiteness is required.',
'algebra-lemma-completion-Noetherian': 'If I is finitely generated and R/I is Noetherian, the I-adic completion is Noetherian and complete. R itself need not be Noetherian.',
'algebra-lemma-completion-faithfully-flat': 'Noetherian adic completion is faithfully flat when the completing ideal lies in the Jacobson radical; in particular the maximal-ideal completion of a Noetherian local ring is faithfully flat.',
'algebra-lemma-local-flat-ff': 'A flat local homomorphism of local rings is faithfully flat.',
'algebra-lemma-ff-rings': 'For a flat ring map, faithful flatness is equivalent to surjectivity on spectra, and it suffices to hit all closed points.',
'algebra-lemma-Noetherian-basic': 'Over a Noetherian ring a finite module is finitely presented, its submodules are finite, and its submodules satisfy the ascending chain condition.',
'algebra-lemma-Noetherian-permanence': 'Finite-type algebras over Noetherian rings, and localizations of Noetherian rings, are Noetherian; its proof includes the polynomial-ring Hilbert basis argument.',
'algebra-lemma-Noetherian-finite-type-is-finite-presentation': 'Over a Noetherian ring finite modules are finitely presented, submodules of finite modules are finite, and finite-type algebras are finitely presented.',
'algebra-lemma-finite-projective': 'Over any ring, finitely presented flat, finite projective, direct summand of finite free, and finite locally free are equivalent conditions.',
'algebra-lemma-compose-finite-type': 'Composition preserves finite type and finite presentation; part (4) says R->S finitely presented and R->Sprime finite type imply Sprime->S finitely presented.',
'algebra-lemma-limit-complete': 'For a finitely generated ideal I, a compatible inverse system with M_n=M_{n+1}/I^n M_{n+1} has complete limit M with M/I^nM=M_n; no Noetherian hypothesis.',
'algebra-lemma-finite-over-complete-ring': 'If R is I-complete, M is I-separated, and M/IM is finite, then M is finite over R; no prior completeness of M is required.',
'algebra-lemma-complete-by-sub': 'If I is finitely generated and contained in J, a J-complete module is I-complete.',
'more-algebra-lemma-pseudo-coherence-and-base-change-ext': 'Part (1) is exactly flat base change for Hom from a finitely presented module; the second module is arbitrary. Higher Ext requires pseudo-coherence, or Noetherianity and finiteness.',
'more-algebra-lemma-pseudo-coherence-and-ext': 'Hom from a finitely presented module commutes with tensoring the second variable by any flat module; higher Ext has the stated pseudo-coherence bound.',
'more-algebra-lemma-derived-completion-pseudo-coherent': 'For a Noetherian ring and a complex with finite cohomology in every degree, derived-completion cohomology is the ordinary completion of the cohomology modules; no global boundedness assumption.',
'more-algebra-proposition-noetherian-naive-completion-is-completion': 'For a Noetherian ring, Rlim of derived tensor products with the quotients by ideal powers is the derived-completion left adjoint on the unbounded derived category.',
'more-algebra-lemma-restriction-derived-complete-equivalence': 'A flat ring map inducing an isomorphism modulo a finitely generated ideal identifies the derived-complete categories by restriction. Applied to a Noetherian ring and its adic completion.',
'more-algebra-lemma-check-tor-dimension-modulo-nilpotent': 'For a surjective ring map with nilpotent kernel, an arbitrary complex has Tor-amplitude in [a,b] exactly when its derived reduction does; no Noetherianity or boundedness hypothesis.',
'more-algebra-lemma-tor-amplitude': 'Tor-amplitude in [a,b] is equivalent to representation by a flat-module complex supported in those degrees. At [0,0] this says precisely that the complex is a flat ordinary module.',
'more-algebra-lemma-limit-flat': 'Over a Noetherian ring, the inverse limit of a surjective system of flat A/I^n-modules is A-flat; tensoring that limit with a finite A-module commutes with the inverse limit.',
'more-algebra-lemma-when-derived-completion-is-completion': 'For a Noetherian ring, a tensor product of a finite module with a flat module has its derived completion concentrated in degree zero and equal to ordinary completion.',
'dualizing-proposition-torsion-complete': 'For any ring and finitely generated ideal, local cohomology and derived completion are inverse equivalences between the derived torsion and derived complete subcategories.',
'dualizing-lemma-complete-and-local': 'Local cohomology of a derived completion equals local cohomology of the original complex, and derived completion of local cohomology equals derived completion of the original complex. The statement is sound; two proof index bounds omit singleton localizations and require correction.'
}
tags={label:tag for tag,label in (line.split(',',1) for line in (BASE/'stacks/tags/tags').read_text().splitlines() if ',' in line)}
receipts=[]
for label,scope in scopes.items():
    chapter=next(c for c in ['more-algebra','dualizing','algebra'] if label.startswith(c+'-'))
    short=label[len(chapter)+1:]
    p=BASE/'stacks'/f'{chapter}.tex'
    data=p.read_bytes(); raw=data.splitlines(keepends=True); lines=data.decode().splitlines()
    i=lines.index('\\label{'+short+'}')
    a=i
    while a>=0 and not re.match(r'\\begin\{(?:lemma|proposition|theorem)\}',lines[a]): a-=1
    if a<0:raise RuntimeError(label)
    kind=re.search(r'\\begin\{([^}]+)\}',lines[a]).group(1)
    statement_end=next(k for k in range(i,len(lines)) if lines[k]=='\\end{'+kind+'}')
    proof_start=next(k for k in range(statement_end+1,len(lines)) if lines[k].startswith('\\begin{proof}'))
    proof_end=next(k for k in range(proof_start,len(lines)) if lines[k]=='\\end{proof}')
    rec={'label':label,'tag':tags[label],'kind':kind,'path':f'stacks/{chapter}.tex','statement_lines':[a+1,statement_end+1],'proof_lines':[proof_start+1,proof_end+1],
         'source_sha256':hashlib.sha256(data).hexdigest(),'unit_sha256':hashlib.sha256(b''.join(raw[a:proof_end+1])).hexdigest(),'exact_scope':scope,
         'reviewer':'/root/independent_comparison; GPT-6 Astra Pro; effort inherited/not exposed; run STACKS_EXT_01','date':'2026-11-27',
         'check_type':'used-and-rechecked','method':'Read exact statement and full printed proof in attached pinned source; checked applicability to the chapter and compared the required mathematical form.',
         'outcome':'Statement and application checked; no fault found.'}
    if label=='dualizing-lemma-complete-and-local':rec['outcome']='Statement checked. Two proof index bounds require p>=0; see core_stacks_errata.tsv. Source not edited.'
    receipts.append(rec)
(OUT/'core_source_receipts.json').write_text(json.dumps(receipts,indent=2,ensure_ascii=False)+'\n')
errata=[{'tag':'0A6W','label':'dualizing-lemma-complete-and-local','file':'stacks/dualizing.tex','line':'1986; 2005','printed_text':r'\quad p > 0','proposed_text':r'\quad p \geq 0',
'reason':'The displayed products are indexed by i_0,...,i_p, so singleton localizations have p=0. The nonaugmented Cech construction includes them. With one generator f, the printed range is empty; for K=A_f the second cone is K, since RΓ_(f)(A_f)=0, and is nonzero. Both filtrations must include p=0 (with their usual cohomological shifts). The lemma statement and proof after this textual correction are valid. Original source left unchanged.'}]
with (OUT/'core_stacks_errata.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['tag','label','file','line','printed_text','proposed_text','reason'],delimiter='\t');w.writeheader();w.writerows(errata)
for x in receipts:print(x['tag'],x['label'],x['path'],str(x['statement_lines'][0])+'-'+str(x['proof_lines'][1]))
print('SOURCE_RECEIPTS',len(receipts))
print('ERRATA',len(errata))
print('No source text or source files copied into the outputs; original sources unchanged.')
