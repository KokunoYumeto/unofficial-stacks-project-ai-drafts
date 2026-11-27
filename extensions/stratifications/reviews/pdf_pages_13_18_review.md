# Independent visual review of PDF pages 13–18

Run STACKS_EXT_01; reviewer /root/independent_counterexamples.
Model GPT-6 Astra Pro; inherited effort not separately exposed.
Review date: 2026-11-27, Europe/Berlin.

## Reviewed version and method

The reviewed PDF was `work/stacks/stratifications.pdf`, 18 pages and
385893 bytes, SHA-256
`71dd9e5d5ea5606fee9704d1f8b3830e37a0ff78564c58585b60b66c317bb77d`.
The reviewer displayed and read each of the existing 105 dpi renders
`tmp/chapter-pages/page-13.png` through `page-18.png` in full. No TeX was
edited during that visual inspection. The root reviewer independently
inspected all pages as well.

This is a visual and rendered-formula check. It supplements the earlier
whole-proof reviews; it is not a fresh statement-only reconstruction.

## Page-by-page findings

| Page | Material inspected | Layout, references and symbols | Formula/content check |
|---|---|---|---|
| 13 | End of the flat-homeomorphism descent proof; published cuspidal input; Proposition 9.3 and start of proof | No clipping, overlap, missing glyph, unresolved reference or unreadable equation. External and local links have numeric labels. The proposition and proof continue cleanly onto the next page. | The displayed compatibility `epsilon_12 epsilon_24 = epsilon_14 = epsilon_13 epsilon_34` has the correct source and target for the stated convention. The arbitrary-coefficient qualification and characteristic-p hypotheses are visible. |
| 14 | End of cusp proof; Section 10; invisible-section lemma and construction | No clipping or overlap. The cusp equations and iterated exponents are readable. The section heading and lemma have adequate following text. | The cusp calculation is `t^(3p)=t^(2p)t^p`; the p=2 and p=3 cases are correct. The test is defined by `(z^p-tz)^2`. The section `z^(p^n) tensor b_n` and the compatibility identity have the correct indices and signs. |
| 15 | Completion of the invisible-section proof; both nonfaithfulness examples; start of the smallest case | No clipping, missing symbols or unresolved references. Example 10.4 starts with two lines of text and continues on page 16; no isolated heading occurs. | The monic test has rank `2p`; the coefficient recurrence is `t^(p^n)b_(n+1)=b_n`. The square-zero scalar gives inverse `1-sigma`. The regular-base target is shown nonfinite and nonflat, consistently with the two positive comparison scopes. |
| 16 | Smallest p=2 case; scope and remaining questions; start of chapter list | No clipping or missing glyph. The displayed quotient and monic basis are readable. The two-column list stays within both margins. | In characteristic two, `(z^2-tz)^2=z^4+t^2z^2`; `b_1z^2` is nonzero in the rank-four basis and vanishes on X. The involution identity and the tensor-valued regular-base interpretation are correct. |
| 17 | Continuation of chapter list; references heading and first bibliography entry | No clipping or missing glyph. Long links wrap within the columns. One numbering defect was found: the list showed both Trace Formula and Algebraic Spaces as item 65. The first bibliography entry fits without clipping. | No mathematical formula issue. The chapter-list defect was introduced by extension registration and required the explicit-reset repair described below. |
| 18 | Remaining five bibliography entries | No clipping, overlap, missing character or unresolved citation marker. The long titles and version notes wrap within the text area. The sparse last page is a normal bibliography continuation. | Author/work/version/page information is legible. No new mathematical formula is present. |

## Numbering defect found and repair

Adding the new chapter increased Trace Formula to item 65, but the next
list retained its original `setcounter{enumi}{64}`. Subsequent subject
groups also retained their original hardcoded offsets. This was an
extension-integration error, not an error in the supplied Stacks text.

The root authorized a repair to `programs/integrate_chapter.py` after the
finding was reported. The program now recomputes each explicit reset
from the actual number of preceding chapter items and preserves CRLF.
The six changed reset values are:

| Original reset | Correct reset after insertion |
|---:|---:|
| 64 | 65 |
| 81 | 82 |
| 89 | 90 |
| 93 | 94 |
| 107 | 108 |
| 109 | 110 |

The integration pass wrote the changed `chapter/chapters.tex`, regenerated
the full baseline `integration.patch`, and recorded its result in
`outputs/integration_numbering_fix.json`. A direct count found 118
chapter-list items; every reset equals the preceding item count. The
program avoids recopying identical chapter/bibliography bytes and can
regenerate the full patch directly from the original input ZIP.

A Makefile dry run after this repair scheduled only the extension's
passes and bibliography, plus the index prerequisite. It did not
schedule recompilation of the 115 original chapter auxiliaries. The
root owns the subsequent actual build and review of the corrected
page 17. That final version must be identified by its own PDF hash;
the hash above intentionally identifies the version on which the defect
was found.

## Disposition of this inspection

Pages 13–16 and 18 passed this visual review, including the rendered
formulas checked above. Page 17 had no clipping or unresolved content,
but required the chapter-list numbering correction. That correction was
implemented and checked in the registration source, and its final PDF
verification is recorded by the final QA pass.


## Final rebuilt PDF acknowledgement

The final inspected PDF is `work/stacks/stratifications.pdf`, 18 pages,
385067 bytes, SHA-256
`6490f3a2735ec79bb6d2276733dfe814fe3194d2c81d185167582a6cbf48c70a`.
The earlier final-build identity reported by the root was
`a94a9f307c89615a67a34b79d3e57439c8d16488c6a5d651a1d456f197841db0`;
the root confirmed that the subsequent edit changes “the same lemma”
to “the same remark” in the coherent comparison proof after the cited
unit became Remark 5.2. The identity above is the current release
candidate, and supersedes that intermediate PDF identity.

I displayed and read all six final 105 dpi images,
`tmp/chapter-final-pages/page-13.png` through `page-18.png`. To establish
that these images belong to the latest PDF, I independently rendered
pages 13–18 of the current PDF with:

```bash
pdftoppm -f 13 -l 18 -r 105 -png work/stacks/stratifications.pdf \
  tmp/independent-final-pages/page
```

SHA-256 comparison found each of the six independently rendered PNGs
byte-identical to its inspected counterpart. The PDF hash was unchanged
before and after that render. This is direct image-identity evidence for
these six pages; it is not a claim that different PDF byte hashes imply
identical files or that pages 1–12 were inspected by this worker.

| Final page | Final-version inspection and disposition |
|---|---|
| 13 | Descent-proof ending, the published cuspidal input and Proposition 9.3 remain readable. The displayed cocycle and the equivalence arrow have intact symbols. The proof now ends on this page. No clipping, overlap, unresolved reference or formula issue was found. |
| 14 | The cusp calculation, Section 10 and all of Lemma 10.1 fit cleanly. The characteristic-two and characteristic-three equations, square-zero test, recurrence and monic-basis argument have intact symbols and correct displayed indices. No clipping or unresolved marker was found. |
| 15 | Examples 10.2–10.4, including the complete smallest-characteristic calculation, are now on this page. The square-zero ring, regular-base target, inverse `1-sigma` and characteristic-two quotient and basis are readable and consistent with the prior proof review. No clipping or formula issue was found. |
| 16 | Section 11 and the beginning of the chapter list occupy the page. All references resolve visibly; the two-column list runs consecutively from 1 through 59 and fits within the margins. No clipping or missing symbol was found. |
| 17 | The repaired continuation is consecutive from 60 through 118. The new chapter is 61, Trace Formula is 65, Algebraic Spaces begins at 66, Geometry at 83, Deformation Theory at 91, Algebraic Stacks at 95, Moduli at 109 and Miscellany at 111. The final item is Auto Generated Index, 118. No duplicate/skipped number, overlap, clipped link or missing glyph remains. The references heading and first five bibliography entries fit cleanly below the list. |
| 18 | The remaining Tonini–Zhang bibliography entry occupies three clean lines at the top. Its author, title, journal, pages and arXiv-version locator are readable. The rest of the page is blank as a normal bibliography continuation. No clipping, missing character or unresolved citation marker was found. |

The current `work/stacks/stratifications.log` has no undefined reference,
undefined citation, overfull-box message or warning. The bibliography
log reports `warning$ -- 0`. These claims concern the final chapter's
logs, rather than every prerequisite's messages in the aggregate Make
output. No TeX was edited during this final inspection.

The chapter-list defect is resolved in the final rendered PDF. All six
final pages pass this worker's visual and rendered-formula check. The
root separately owns the complete 18-page review and the final package
identity check.
