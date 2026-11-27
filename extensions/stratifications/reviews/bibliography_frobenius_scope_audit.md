# Bibliography and Frobenius-source scope audit

Reader: GPT-6 Astra Pro, separate instance
`/root/independent_frobenius`, inherited/unreported effort.
Run: `STACKS_EXT_01`, 27 November 2026.

This is a post-assembly citation and source-scope check. It supplements
the frozen statement-only proof and the whole-chapter reader report; it
is not another independent reconstruction. No chapter, bibliography, or
third-party source was edited during this audit.

## Files and mechanical check

At the metadata check the chapter SHA256 was
`446792c3ae1168b0c11eb64f7bdb7115c6aa7320f5d5b535d2763345686dae7b`
and the bibliography SHA256 was
`b0c2e045a7e657a43968e2ea646efa9f10a3662746bec3bf49dfded94a577b89`.

All six bibliography keys cited by the assembled chapter resolve:
`GrothendieckNotes`, `Grothendieck1968`, `Jiang`, `Mesablishvili`,
`ToniniZhang`, and `BenZviNevins`. The bibliography expressly says that
the page and statement locators for Jiang, Tonini--Zhang, and
Ben-Zvi--Nevins refer to their specified arXiv versions. Consequently the
preprint page numbers are not confused with the journal pagination.

The fourteen actual Stacks labels in the relative-Frobenius and
universal-homeomorphism sections are exactly the fourteen labels in
`SOURCE_RECEIPTS_FROBENIUS.json`. The corresponding tags, whole-source
hashes, and normalized read-block hashes were recomputed and matched.
The supplied Ben-Zvi--Nevins and Tonini--Zhang source hashes also matched
their published-source receipts. This check validates citation coverage
and source identity; it does not itself validate the mathematics.

The reproducing command, from the workspace root, was:

```sh
python deliverable/programs/verify_frobenius_citation_receipts.py \
  --chapter deliverable/chapter/stratifications.tex \
  --bibliography deliverable/chapter/stratifications.bib \
  --stacks work/stacks \
  --receipts deliverable/reviews/SOURCE_RECEIPTS_FROBENIUS.json \
  --published-receipts deliverable/reviews/SOURCE_RECEIPTS_FROBENIUS_PUBLISHED.json \
  --source-root work \
  > deliverable/program_outputs/frobenius_citation_receipts_verification.json
```

## Published inputs

| Input | Exact supplied-version locator | Scope checked against the assembled use |
| --- | --- | --- |
| Mesablishvili, effective module descent | Theorem 4, printed p. 41 | Purity as an underlying module map is equivalent to effective descent for all modules. No flatness or finite-generation hypothesis on modules is present. The assembled chapter visibly attributes the result and uses the exact Stacks formulation. |
| Tonini--Zhang, local freeness | Theorem 6.8(3),(4), statement p. 22 and proof through p. 25; Axiom A in Axioms 5.2, p. 13 | Axiom A concerns finitely presented quasi-coherent values versus vector bundles. The affine perfect-closure cover supplies part (3)'s hypothesis over an arbitrary field. Part (4) concerns all big-test values and cannot be invoked from coherent evaluation without the finite-presentation bridge. The assembled paragraph now names the coherent comparison as that bridge. |
| Tonini--Zhang, classical stratifications | Proposition 6.12, pp. 23--24, statement starts p. 23 | Identifies the extendable-test formulation with compatible ordinary finite-diagonal data. The assembled locator correctly includes both pages. |
| Ben-Zvi--Nevins, geometric convention | Convention 2.1 and Definition 2.3, p. 5 | Ground field has arbitrary characteristic; varieties are integral, separated, finite type, and a cuspidal quotient is a universal homeomorphism between Cohen--Macaulay varieties. The assembled cusp proposition meets these hypotheses. |
| Ben-Zvi--Nevins, full diagonal and tensor convention | Remarks 2.6 and 2.7, p. 6 | All ordinary diagonal orders are used in characteristic p. Tensor operations with a quasi-coherent module are interpreted levelwise in the pro-category, without a finite-generation requirement. Remark 2.7 is the explicit citation in the chapter; Remark 2.6 was also read to check the characteristic-p scope. |
| Ben-Zvi--Nevins, goodness | Proposition 2.11(1),(2), pp. 7--8 | Smooth source is very good, and very goodness passes between source, cuspidal morphism, and target. The assembled theorem input does not assume the target is smooth or that the finite homeomorphism is flat. |
| Ben-Zvi--Nevins, stratifications and differential operators | Definition 3.9, p. 11; Theorem 3.11(2), pp. 11--12 | Ordinary stratifications correspond to left differential-operator modules, with quasi-coherence over the structure sheaf and no coherence restriction. The chapter uses the left-module assertion, not the right-module/costratification assertion. |
| Ben-Zvi--Nevins, invariance and its functor | Theorem 4.3, pp. 14--15; Remark 4.5, p. 16 | Morita equivalence holds for good cuspidal maps between good CM varieties. The remark identifies the left-module functor with ordinary pullback. This is the functor needed in the commuting comparison square. |

The specified statement pages were previously checked against the PDFs
compiled from the supplied source files, and the principal statements
and relevant conventions were read again for this audit. The existing
receipts distinguish those reads from the earlier statement-only freeze.

The assembled proof correctly avoids using Ben-Zvi--Nevins'
`!`-crystal descent as an ordinary-crystal theorem. Its ordinary crystal
invariance comes instead from the new Frobenius-divided comparison and
the finite-homeomorphism lemma. Thus the two categories of crystals are
not conflated.

## Bibliographical metadata

The Mesablishvili entry agrees with the supplied journal PDF's first
page: Theory and Applications of Categories 7, no. 3 (2000), pp. 38--42.
The theorem itself is visibly numbered 4 on printed p. 41.

The Tonini--Zhang entry agrees with the publisher's article record:
Journal of the Institute of Mathematics of Jussieu 18, no. 4 (July 2019),
pp. 855--897, DOI `10.1017/S147474801700024X`. The online-publication
date is in 2017; using the journal issue year 2019 is correct. Source:
[Cambridge University Press article record](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/abs/algebraic-and-nori-fundamental-gerbes/7531D9B8B0AEEEC3921F03FE110D17C0).

The Ben-Zvi--Nevins entry agrees with the author's publication list and
the coauthor's institutional publication record: Journal of the American
Mathematical Society 17, no. 1 (2004), pp. 155--179, DOI
`10.1090/S0894-0347-03-00439-9`. Sources:
[Ben-Zvi's publication list](https://web.ma.utexas.edu/users/benzvi/papers.html)
and [University of Illinois publication record](https://experts.illinois.edu/en/publications/cusps-and-d-modules/).
An attempted direct fetch of the AMS journal page returned HTTP 403;
this is recorded as an access failure, not as a successful read. The
mathematical statements were checked in the supplied primary TeX and its
compiled PDF, independently of that web access failure.

No independent bibliographical/source reread of the two Grothendieck
items or Jiang is claimed in this particular audit. Their keys and
version notes were inspected; their exact mathematical source checks
belong to the other recorded worker and parent audits.

## Stacks inputs and scope

| Tags | Use in the assembled text | Scope check |
| --- | --- | --- |
| 0CC9, 0CCG | Relative twists and iterated relative Frobenius | Arbitrary characteristic-p base; no perfectness or reducedness imposed on the base. |
| 0CCD | Finiteness of the relative Frobenius maps | Local finite type suffices; local finite presentation in the theorem is stronger. No Noetherian or perfect-base assumption is added. |
| 08WL, 08XA | Module purity and effective descent | Module-theoretic universal injectivity is distinguished from radiciality. Effective descent and full faithfulness apply to arbitrary modules. The wrong manuscript locator 08WE has been replaced by the exact theorem label. |
| 023T | Descent on polynomial thickening covers and finite faithfully flat covers | The covers actually used are fpqc. The result is for arbitrary quasi-coherent modules, including the full faithfulness needed to descend transitions and morphisms. |
| 0CNF | p-power factorization of a finite universal homeomorphism | Its inversion-of-p hypothesis holds automatically in characteristic p. It supplies pointwise p-powers in the image. The chapter supplies the separate finite-generator argument for a uniform exponent on each affine chart. |
| 01S4, 01T6, 00IM | Nilpotent diagonal thickening in the flat-homeomorphism lemma | Universal injectivity makes the diagonal surjective; separatedness makes it closed; finite type over a field gives Noetherian schemes; the ideal is therefore nilpotent. These hypotheses are stated in the lemma. |
| 056S, 00NP | Reducedness of the smooth source in the cusp proof | Smooth over a field implies regular, and regular local rings are domains. Homeomorphism to integral X then gives irreducibility. |
| 04DF | Universal homeomorphism of the elementary cusp normalization | Finiteness supplies integrality; the fibre and residue-field calculation supplies universal injectivity and surjectivity. |
| 00SB | Cohen--Macaulay property of the cusp | The explicitly identified hypersurface is a finite-type local complete intersection over the field. |

These are existing results that the chapter cites rather than reproves.
The new arguments supply the presentation construction, the compatible
Frobenius transition descent, common-cover inverse comparison,
cofinality of diagonal ideals, and the finite-generator factorization
bridge. No missing finite-type or coefficient-flatness hypothesis was
found in the assembled uses.

## Disposition

No bibliographical correction or theorem-input scope correction is
required by this audit. The precise source-use boundaries are as above;
the mechanical verification output is retained in
`program_outputs/frobenius_citation_receipts_verification.json`.
