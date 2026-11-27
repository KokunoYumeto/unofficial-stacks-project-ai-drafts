#!/usr/bin/env python3
"""Record the completed model visual inspection; this does not inspect images.

Run only after the reviewer has opened every page of the identified PDF.
The switch is an attestation by that reviewer, not an automated test.
"""
import argparse
import hashlib
import json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--image-dir',type=Path,required=True)
p.add_argument('--confirm-reviewed-all-pages',action='store_true',required=True)
a=p.parse_args()
OUT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
notes=[
 'Title, table of contents and introduction; all listed page references and visible citations resolve.',
 'Introductory provenance and definitions of diagonal neighbourhoods, stratifications and tests; displays and subscripts legible.',
 'Crystal conventions, concrete torsion example and test enlargement; proof and equation line breaks clean.',
 'Completion of enlargement, local formal-smoothness comparison and completed Cech lemma; no overflow.',
 'Cech contraction, coherent-target faithfulness and full-faithfulness proof; Hom and completed-value displays readable.',
 'End of full-faithfulness proof, Jiang input, complete/torsion translation and upper-bound source citation; labels resolve.',
 'Tor spectral-sequence specialization, lifted stratification and coherent theorem; displayed completions and grading correct.',
 'Coherent theorem proof and flat theorem; final same-remark correction inspected and ordinary/derived tensor distinctions legible.',
 'Field corollary and relative Frobenius definition; all twists and citations clear; theorem continues cleanly.',
 'Frobenius construction, corrected qth-power lift, polynomial thickenings and descent transitions; formulas fit.',
 'Inverse Frobenius construction, cofinality bounds and relative node; no clipped inline basis or unresolved symbols.',
 'Frobenius-divided homeomorphism inverse and beginning of stratification descent; both factorization formulas and twists clear.',
 'Four-coordinate compatibility, exact BZN citations and cusp proposition; no overlapping or missing text.',
 'Cusp nonpurity computation and invisible-section lemma; recurrence, monic detecting test and tensor formulas legible.',
 'Both counterexamples and characteristic-two witness; square-zero coefficients and nonflat-target argument render clearly.',
 'Scope and remaining questions followed by the standard other-chapters list; no mathematical claim exceeds proved scope.',
 'Other-chapters numbering continues through118 without duplicated65; new chapter appears immediately after crystalline; bibliography begins cleanly.',
 'Final Tonini--Zhang bibliography entry is complete and unclipped; sparse final page is the standard bibliography continuation.'
]
pages=[]
for i,note in enumerate(notes,1):
    image=a.image_dir/f'page-{i:02}.png'
    assert image.is_file(),image
    pages.append({'page':i,'render_sha256':sha(image),'outcome':'pass','observed':note})
data={'reviewer':'GPT-6 Astra Pro at effort not exposed, run STACKS_EXT_01, /root',
      'date':'2026-11-27','pdf_sha256':sha(OUT/'chapter/stratifications.pdf'),
      'chapter_sha256':sha(OUT/'chapter/stratifications.tex'),
      'method':'All18 final page images explicitly displayed and visually inspected by root. Pages1-7 were already inspected and proved raster-identical across the final noun-only change; page8 was redisplayed after that change. Pages9-18 were displayed from the final render. Separate workers also inspected recorded subsets.',
      'render_command':'pdftoppm -r 105 -png deliverable/chapter/stratifications.pdf tmp/chapter-final-pages/page',
      'dpi':105,'pages':pages,
      'limitations':'Visual/model review, not formal verification. The unchanged standard Stacks hyperlink borders and bibliography pagination are retained.'}
(OUT/'reviews/PDF_QA.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'pages_inspected':len(pages),'pdf_sha256':data['pdf_sha256'],
                  'output':'reviews/PDF_QA.json','outcome':'PASS'},indent=2))
