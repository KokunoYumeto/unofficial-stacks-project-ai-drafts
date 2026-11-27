# Independent PDF layout and formula review: pages 7--12

## Snapshot and reader

- Run: `STACKS_EXT_01`.
- Reader: GPT-6 Astra Pro, separate instance
  `/root/independent_frobenius`; effort inherited and unreported.
- Date: 27 November 2026.
- PDF inspected: `work/stacks/stratifications.pdf`, 18 pages, PDF 1.7,
  US Letter (612 by 792 points), 385,893 bytes.
- PDF SHA256:
  `71dd9e5d5ea5606fee9704d1f8b3830e37a0ff78564c58585b60b66c317bb77d`.
- This hash was checked before and after the visual inspection and did
  not change.
- Pages actually viewed: 7, 8, 9, 10, 11, and 12, using the existing
  105-dpi images `tmp/chapter-pages/page-07.png` through `page-12.png`.

I read the PDF skill and visually opened all six page images individually
in three two-image batches. No chapter source edits, PDF edits, or new
TeX build were performed. This report does not claim visual inspection
of the other twelve pages. It is independent of the parent's PDF
inspection, but not independent of my earlier mathematical work on the
Frobenius section, which I had written and reviewed before this layout
pass.

## Result

**Pass on all six inspected pages.** I found no clipped text, formulas
extending beyond the text block, overlapping text, missing glyphs,
unresolved references, or illegible displays. Headers and page numbers
are consistent. The colored reference rectangles are the ordinary
hyperref link styling; they do not obscure the linked text.

Paragraph and theorem continuations at page boundaries are readable.
Section headings have following text rather than being stranded at a
page foot. Theorem 6.1 begins near the end of page 7 and continues on page
8, but several lines of its statement remain with its heading. No layout
correction is requested.

## Page-by-page observations

| PDF page | Material actually inspected | Formula and layout observations |
| --- | --- | --- |
| 7 | End of the nilpotent-connectivity proof; Lemma 5.3 and its proof; beginning of Theorem 6.1 | Derived tensor superscripts and degree bounds are legible. The completion formula `L Lambda_(J_q)(B_q tensor_A^L M) = Q_q tensor_A M[0]` has the correct subscripts and degree-zero notation. The displayed equation and the following finite-module discussion fit the text block. No reference placeholders appear. |
| 8 | Completion of Theorem 6.1; Remark 6.2; Theorem 6.3 and most of its proof | The reduction formula for `K_B` and the upper bound `D^{<=0}` render correctly. The reference to nilpotent Tor-amplitude, the interval `[0,0]`, and the ordinary flat-module conclusion are clear. The distinction between an upper-bounded coherent construction and a discrete flat construction remains readable in the rendered text. |
| 9 | End of Theorem 6.3; coefficients over a field; Proposition 7.1; relative Frobenius definition and pure-descent attribution | Tonini--Zhang references render with statement numbers and page ranges, including Proposition 6.12 at pp. 23--24. The twists `X_n` and relative maps `F_n` are legible. Mesablishvili Theorem 4, p. 41, and the Descent theorem reference are visible at the point of use. Nothing is clipped at the page foot. |
| 10 | Theorem 8.2; canonical power-map construction; polynomial covers and descent; beginning of transition compatibility | The two equivalence displays fit. In the `h_n` formula the lift has the intended exponent `q`, with no stray comma. The relative tensor twist, `C_n=P/(f_1^q,...,f_s^q)`, `q=p^n`, and both nilpotence bounds are clear. The transition immersion and its two descent comparisons render without collapsed indices. |
| 11 | Completion of transition compatibility; common-cover inverse; cofinal diagonal ideals; purity argument; relative-node example | The common cover `Z=T_n times_(X_n,h_n) T` is readable. The bound `m+d(q-1)` and inclusions `D^{d(q-1)+1} subset D^[q] subset D^q` show their distinct ordinary and Frobenius powers. The explicit statement that the cover square need not be Cartesian is preserved. The relative-node equation and splitting discussion fit the column. |
| 12 | End of the node example; universal-homeomorphism section; Lemma 9.1 and proof; beginning of Lemma 9.2 | The p-power inclusion, relative ring map defining `g`, equations `gf=F_(Y/k,N)` and `f_N g=F_(X/k,N)`, and inverse-system formula `Q(N)_r=(g_r)^*N_(r+N)` render correctly. The universal-homeomorphism and stratification equivalence displays are readable. The first proof lines of Lemma 9.2 continue normally to the next page. |

The mathematical formulas mentioned above were compared with their
intended formulas already read in the source review. No formula in these
images required a source correction. The visible internal and external
references are resolved to numbers or bibliography labels, including the
relative-Frobenius, effective-descent, and universal-homeomorphism inputs.

## Supplementary text check

After the visual reading, `pdftotext -f 7 -l 12 -layout` was run on the
same unchanged PDF. Its output contained six page breaks and zero `??`
markers. This was only a supplementary unresolved-reference check; the
layout conclusions above come from the page images, not text extraction.

## Image identities

| Render | SHA256 |
| --- | --- |
| `page-07.png` | `42186d3cf1f3be1ae2db9b7e065c900b5841e4bc0e73a0107a72c3bf7c501540` |
| `page-08.png` | `7e1cd17bd4e5dfe70a3d99de721c2afa348ea8b06b243785bea469d0c1d133ed` |
| `page-09.png` | `e1e3ff60fb8ca501db0baf4735ba1e686ef80486e79af5e09d202deba98aa0dd` |
| `page-10.png` | `991a3280ef85e98c2b86a6520030dfbd40c546991b074058289fe90e80c5b1aa` |
| `page-11.png` | `9a78ba9cbcaf9a4954d91e2c4328777883efcae20354f069f8dc86c1641a34c5` |
| `page-12.png` | `92fa444d02e218791f77266157f3896dd2de61bee589fab556e65e333cb7a267` |

This is a visual and formula-transcription review of the specified
snapshot, not a new proof certificate or an assertion about later PDF
revisions.
