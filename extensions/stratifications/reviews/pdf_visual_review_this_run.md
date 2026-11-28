# Final PDF inspection

Reviewer: `/root`, GPT-6 Astra Pro; effort not exposed.
Date: 28 November 2026 (Europe/Berlin).

The inspected PDF has 27 pages and SHA-256
`bbf59f13744cea02bb87d77ffd39482df6e4520d5ce41747950cd83e75bfbb1f`.
Its source SHA-256 is
`5c4c622c5ad168531b29a67ec70da89e8c3b91fed174b8ffcb2e97a041e07eb9`.

All 27 pages were rendered individually at 1.5 times PDF resolution and
inspected in nine consecutive, clearly numbered three-page sheets. The
inspection covered pages 1–3, 4–6, 7–9, 10–12, 13–15, 16–18, 19–21,
22–24, and 25–27; no page was skipped.

The title and contents, all statements and proofs, displayed formulas,
page transitions, chapter list, and bibliography were visually checked for
clipping, overlap, missing symbols, unresolved reference markers, and
unacceptable line overflow. The final rendering has none of these defects.
The dense conventional Stacks layout and the split “Other chapters” list
are intentional uses of the pinned project's document class.

The first revised build exposed three overfull lines, with widths 6.56789,
4.82407, and 11.22528 points. The offending prose was rephrased without a
mathematical change. The final Makefile build's chapter log contains no
overfull-box report at all, no undefined citation/reference, no rerun warning,
and no BibTeX warning. In particular, the requested threshold of 2 points
is met. Page 3's differential-smoothness citation and page 11's finite
neighbourhood paragraph are visibly within their margins after correction.

The source was separately read twice in full as documented in the expert
and reader reports. This visual receipt certifies the inspection performed,
not an additional independent mathematical proof or a formal verification.

## Final clarification and recheck

The final text clarifies that Tonini–Zhang’s invisible object is an induced morphism of ordinary stratifications, not a zero structure sheaf. This exact paragraph was reread against the source-scope audit. It changes no theorem, proof, hypothesis, or conclusion. The final source has 1,847 lines and SHA-256 `61f17e7540495652ad33740f00ffab6bad11421e28f97b6b8023494be8da5930`.

After rebuilding, PDF pages 19–27 were rendered and visually inspected again, including every page potentially affected by this change. The final PDF still has 27 pages and no overfull box, unresolved reference, or warning. Its SHA-256 is `d433be8ce8842afeb9e80652617d4f866e0addbe7997401b30c36a74210c2af7`. The earlier complete inspection and this final affected-page inspection jointly cover the delivered document.

## Delivered PDF: complete repeat inspection (28 November 2026, 00:23 UTC)

After the final Saavedra Rivano and Bhatt/Langer–Zhang credit revisions,
I inspected every page of the rebuilt PDF again, using the nine successive
three-page sheets 1–3, 4–6, 7–9, 10–12, 13–15, 16–18, 19–21, 22–24,
and 25–27. Each sheet was opened separately. No page was omitted.

The delivered source has 1,853 lines and SHA-256
`422bad353ef7f25dba64593b67af450e448ca9dcde759fdbece6f66d2b2e8564`.
The delivered 27-page PDF has SHA-256
`7a53eba966ee2b276843e35d7de7fbefb04517c1bb6766cd488e0a6e70d8f7d3`.

The complete inspection confirms intact displayed formulas, readable
citations and bibliography, resolved references, consistent margins,
unobstructed page transitions, and no clipped or overlapping material.
In particular, the new field credit on pages 12–13, the descent paragraph
on page 18, and the added bibliography entry on page 27 fit correctly.
The final build log reports no overfull box or unresolved reference.
This complete repeat inspection supersedes the earlier PDF hashes for the
delivered artifact while preserving the earlier review history.
