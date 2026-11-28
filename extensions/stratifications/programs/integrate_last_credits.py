#!/usr/bin/env python3
"""Integrate the final two verified literature credits into revision inputs."""
from pathlib import Path
import hashlib
import json

root=Path(__file__).resolve().parents[1]
sinpath=root/'reviews/singular_revision.tex'
sin=sinpath.read_text()
start=sin.index('\\noindent')
end=sin.index('\\medskip\\noindent',start)
new=(root/'reviews/saavedra_credit_revision.tex').read_text()
new=new[new.index('\\noindent'):].strip()+'\n\n'
sin=sin[:start]+new+sin[end:]
bhatt=r'''\noindent
For finite locally free coefficients, a further descent theorem is due
to Bhatt and is reproduced with its proof in
\cite[Theorem 2.2, pp. 6--7]{LangerZhang2025}:
absolute Frobenius divided vector bundles satisfy descent for
$h$-coverings of locally Noetherian $\mathbf F_p$-schemes.
This enlarges the class of covers while retaining finite-rank flat
coefficients. It does not give the arbitrary quasi-coherent
coefficient assertion of the following lemma.

'''
if '\\cite[Theorem 2.2, pp. 6--7]{LangerZhang2025}' not in sin:
    at=sin.index('% REPLACE the Ben-Zvi--Nevins')
    sin=sin[:at]+bhatt+sin[at:]
sinpath.write_text(sin)
bibpath=root/'reviews/singular_bibliography.bib'
bib=bibpath.read_text()
if '@book{SaavedraRivano1972,' not in bib:
    bib+='\n'+(root/'reviews/saavedra_bibliography.bib').read_text()
bibpath.write_text(bib)
program=root/'programs/integrate_revision.py'
text=program.read_text()
old=r'''Finite local freeness over a field is already in
\cite[Note 2.17, p. 2.22]{BerthelotOgus1978}, with a broader'''
new=r'''Finite local freeness over an arbitrary field is already stated by
Saavedra Rivano \cite[VI, Section 1.2.1, p. 314]{SaavedraRivano1972};
see also \cite[Note 2.17, p. 2.22]{BerthelotOgus1978}, and the broader'''
if old in text:
    text=text.replace(old,new,1)
elif new not in text:
    raise RuntimeError('Cannot find the introduction credit target')
program.write_text(text)
receipt={'changes':['Exact earlier Saavedra local-freeness credit',
                    'Removed redundant field-extension proof of a known result',
                    'Added credited finite-rank absolute-Frobenius h-descent context'],
         'theorem_statements_changed':False,
         'chapter_labels_added':0,
         'new_source_bibkey':'SaavedraRivano1972'}
(root/'program_outputs/last_credits.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
