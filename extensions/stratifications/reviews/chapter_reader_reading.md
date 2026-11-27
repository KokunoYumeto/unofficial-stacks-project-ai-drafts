# Whole-chapter reader review

## Identity, material, and limits

- Run: `STACKS_EXT_01`.
- Reader: GPT-6 Astra Pro, separate instance
  `/root/independent_frobenius`; effort inherited and not exposed.
- Date: 27 November 2026.
- Role: second whole-chapter reading as a prospective Stacks reader.
- File: `chapter/stratifications.tex`.
- The first complete assembled reading covered all 1,228 lines at SHA256
  `024ad8e1cbbc17f4231073ca9db31e55cadcb23fc0b913ca925118038c82edf3`.
- A fresh complete reading then covered all 1,229 lines at SHA256
  `12a2739cc6f9173cf98d21005d445e588e587f5bf7597957ea9b057eb0cc98ce`.
- The final two reader clarifications were actually inspected after the
  root agent applied them, at SHA256
  `7ababaa7b4a330db2300d75c69d467e98af6503fb37b14e4c2993af9825b17f4`.

This is a textual mathematical-reader review, not a human review, a
formal proof certificate, a visual PDF review, or a newly independent
reconstruction of the entire chapter. In particular, this reader wrote
the Frobenius and universal-homeomorphism fragment after freezing a
statement-only reconstruction of its principal results. That prior
exposure is relevant and is not concealed here. The frozen reconstruction
is `reviews/independent_frobenius.md`; its SHA256 remains
`1c880dbd96c5c4521c689e56a2080dad0d4f2fc5385d9b6c80574d40c6592533`.

The independent expert worker, rather than this reader pass, bears the
source-level check of Jiang's supported-category comparison and the
bridge to completed formal diagonal data. This reader checked that the
chapter states that input and its geometric scope before using it, and
checked the subsequent ordinary arguments conditional on that input.
The published-source checks within this reader's own remit are recorded
separately in `SOURCE_RECEIPTS_FROBENIUS_PUBLISHED.json` and the Stacks
checks in `SOURCE_RECEIPTS_FROBENIUS.json`.

## Outcome and actual findings

No additional theorem-level obstruction was found in the complete reader
pass. Four concrete corrections were raised; all four have now been
seen in the assembled chapter.

| Location | Finding | Verified disposition |
| --- | --- | --- |
| Frobenius theorem, power-map formula | The assembled file initially retained `\widetilde a^{,q}` although the fragment had been corrected. | The formula now reads `\widetilde{a}^{q}`. It has the correct exponent. |
| `remark-restriction` | A general claim that a coherent torsion module on the base gives a nonflat coherent evaluation was too broad: pullback can kill the torsion, and coherence requires care over general bases. | It is now the explicit example `X=S=Spec(Z)`, `N=Z/pZ`, which has the stated coherent nonflat evaluation. |
| `remark-formally-smooth-comparison` | Saying that the stratifying and infinitesimal sites “agree” was stronger than the local lifting argument supplies. | It now says every infinitesimal test is locally stratifying, which gives the comparison of categories. |
| Before `lemma-invisible-section` | The later notation for the structure crystal was not previously introduced. | The text now defines `O_inf` by its values `O_T` before the construction is used. |

These are actual reader findings, not hypothetical warnings. The first
was a transcription defect; the second was a scope defect in an example;
the last two improve the precision and usability of the exposition.
The parent agent applied all source edits. This reader made no direct
edits to the assembled chapter.

## Definitions, chronology, and usable statements

The reader encounters ordinary finite diagonal neighbourhoods before
stratifications, the small and big nilpotent sites before crystals, and
the restriction functor before any comparison theorem. Nonseparated
schemes are handled through affine charts at the definition stage, so a
global closed diagonal is not silently required. All orders of the
diagonal, including the triple neighbourhoods for the cocycle, are part
of the definition; first-order connection data are not substituted.

The crystal definition specifies ordinary tensor pullback, Zariski
gluing, arbitrary classical nilpotent tests, and the distinction between
coherent evaluation and flatness or finite local freeness at every test.
The test-enlargement lemma precedes every argument that evaluates a small
crystal on an arbitrary big test. Its proof explains the finite
polynomial thickening, independence of lifts, three-choice coherence,
and the finite-presentation conclusion over a Noetherian base. In
particular, no finite-presentation condition on arbitrary coefficient
modules is smuggled into the enlargement equivalence.

The main statements are directly usable:

1. Coherent-target faithfulness permits an arbitrary source crystal and
   requires coherent evaluation only for the target.
2. The coherent comparison states a locally Noetherian base, a flat
   morphism locally of finite presentation, coherent evaluation, both
   sites, and arbitrary tests. It explicitly distinguishes coherent
   values on Noetherian tests from finitely presented values on general
   tests.
3. The flat comparison requires flat values on all tests, permits
   arbitrary rank, and states the finite locally free restriction.
4. The field statement requires only local finite type over an arbitrary
   field. Smoothness, reducedness, and Frobenius purity are not added.
5. The Frobenius theorem uses a general characteristic-p base, local
   finite presentation of the morphism, and arbitrary quasi-coherent
   coefficients. Its additional purity hypothesis is explicitly module
   purity, not geometric universal injectivity.
6. The two universal-homeomorphism lemmas have their distinct hypotheses
   stated separately. The stratification lemma assumes finite faithful
   flatness and finite type; the Frobenius-divided lemma does not require
   flatness of the homeomorphism.
7. The cusp proposition states its integral Cohen--Macaulay variety and
   smooth finite universal-homeomorphic cover hypotheses, and makes an
   assertion for every prime in the elementary cusp example.
8. The two nonfaithfulness examples identify their bases and coefficients
   explicitly. The Noetherian-base example proves that the target fails
   both coherence and flatness. The other gives a rank-one locally free
   automorphism over a non-Noetherian base.

Proof dependencies occur before their uses. The introduction contains
ordinary forward references to results, but the proof order has no
detected circular dependence. The external results of Grothendieck,
Jiang, Tonini--Zhang, Mesablishvili, and Ben-Zvi--Nevins are visible prose
inputs, not information confined to a hidden attribution environment.
The concluding questions remain questions; they do not imply a theorem
for all coherent or weakly proregular bases.

## Ordinary and derived distinctions

The completed-descent section restricts completions to Noetherian rings.
The augmented completed Cech complex is proved exact by a finite
nilpotent filtration and a contraction after reduction. The proof does
not exchange an arbitrary tensor product with an inverse limit. The
finite-module identification used in full faithfulness is stated
separately from the arbitrary-module exactness assertion.

The derived section fixes cohomological grading and explains that its
limits use enhanced derived categories. The source hypotheses are
listed at the point where Jiang is invoked. The lifting lemma separates
finite modules, where ordinary completed modules may be used, from
arbitrary flat modules, where it works at finite levels. It explicitly
avoids claiming that finite diagonal rings are flat over the evaluation
ring.

For ordinary extraction, the nilpotent-connectivity lemma is proved for
initially unbounded complexes using a finite filtration. The subsequent
H^0 pullback formula therefore has the upper bound it needs. The coherent
comparison does not declare the derived crystal discrete on arbitrary
tests; the degree-zero remark expressly allows negative cohomology for
nonflat coefficients. The flat comparison instead uses the stated
nilpotent Tor-amplitude result to obtain actual degree-zero flat values.
The argument about discrete mapping spaces is applied to degree-zero
module objects, where positive homotopy groups are negative Ext groups.

This is the right separation of the ordinary and derived assertions.
As noted above, the exact Jiang-to-completion bridge is the separate
expert source check, rather than a new independent assertion of this
reader report.

## Frobenius and descent checks in the assembled text

The relative tensor relation in the map
`A tensor_(R,F_R^n) R -> B` is respected even when the base is nonreduced
or imperfect. The polynomial Frobenius is free on the usual bounded
monomial basis over its relative twist. The equality of its base change
with `P/(f_1^q,...,f_s^q)` is justified without asserting that base
Frobenius is flat.

The Cech products used to descend a crystal are explicitly nilpotent
thickenings, with the generator count giving the stated power bound.
The transition immersion `T_n -> T_(n+1)` is explicitly not treated as a
Cartesian cover square. Instead its map on kernel pairs and the crystal
composition law provide compatibility of the two descent data; full
faithfulness then descends the transition isomorphism.

For the inverse comparison on an arbitrary test, the text invokes the
finite faithfully flat common cover `Z`. It proves that `U -> Z` and the
corresponding double cover are legitimate nilpotent big tests. The
initial use of test enlargement makes this valid for either small or big
crystals. The checks then give canonical identifications, presentation
independence, and gluing. Thus the proof contains the needed argument for
arbitrary test schemes rather than only tests of finite type.

The purity proof uses cofinal ordinary diagonal ideals and the exact
effective-descent theorem for arbitrary modules. The finite-generation
assumption used here is on the presentation of the algebra, not on the
coefficient modules. The relative node splitting is linear over the
relative Frobenius source and does not assume any purity or flatness of
the base Frobenius.

## Source-scope checks at their points of use

- The pure descent theorem is visibly credited as Mesablishvili,
  Theorem 4, printed p. 41. The actual Stacks dependency is
  `descent-theorem-descent`, Tag 08XA, which treats all modules. The
  manuscript's earlier 08WE locator is not used as the theorem locator.
- The universal-homeomorphism proof invokes Tag 0CNF for pointwise
  p-power inclusion, then supplies the finite-generator argument for a
  common exponent. It does not misstate the Stacks lemma as already
  providing a uniform exponent on every non-quasi-compact scheme.
- Tonini--Zhang Theorem 6.8(3),(4), pp. 22--25, is used with its actual
  finite-presentation convention. The paragraph now obtains finitely
  presented test values from the coherent comparison. Proposition 6.12
  is correctly located at pp. 23--24, with its statement starting on
  p. 23. Passing to the perfect closure on affine opens supplies the
  relevant hypothesis for schemes over arbitrary fields.
- Ben-Zvi--Nevins Proposition 2.11(1),(2), pp. 7--8, supplies goodness
  for the smooth source, the cuspidal morphism, and the target. Theorem
  3.11(2), pp. 11--12, is the left-D-module/ordinary-stratification
  comparison; Theorem 4.3, pp. 14--15, is the Morita equivalence;
  Remark 4.5, p. 16, identifies the left-module functor with ordinary
  pullback. Remark 2.7, p. 6, supplies the pro-category tensor convention.
  None of these statements restricts the coefficients to coherent
  modules. The characteristic-p full-diagonal convention was also read
  in Remark 2.6, p. 6.
- The cusp argument uses those ordinary stratification results together
  with Frobenius-divided invariance. It does not identify the
  Ben-Zvi--Nevins category of `!`-crystals with this chapter's ordinary
  tensor crystals.

The complete list of fourteen Stacks references in the Frobenius and
universal-homeomorphism fragment, including precise source ranges and
hashes, is in `SOURCE_RECEIPTS_FROBENIUS.json`. They were read from the
supplied Stacks source. No Stacks source was changed.

## Counterexamples as a reader check

The invisible-section lemma establishes independence of both lift and
sufficiently large Frobenius exponent, naturality for test morphisms,
and gluing. It therefore constructs an actual crystal morphism, rather
than merely a failure of injectivity at one level. The detecting test is
small and square-zero, and its monic basis proves nonvanishing without
flatness of the coefficient module.

The recurrence of the pole orders is correct for every prime. In the
square-zero extension of the base, all values of the endomorphism square
to zero, so its shift by the identity is a compatible automorphism. In
the regular-base example the same construction is a morphism to the
nonfinite coefficient crystal; the displayed annihilation by `t` proves
nonflatness. The characteristic-two example records which interpretation
is used over each base and gives a concrete involution in the first
case. This pass is a reader check of those arguments, not a replacement
for the separate statement-only counterexample reconstruction.

## Final status

All four reader findings above were corrected and their corrections
were actually inspected. No unresolved theorem-level issue was found
within the stated remit. Final compilation, every-page visual review,
the exact assembled-source audit outside this reader's remit, and the
final archive checks remain the parent workflow's responsibilities.
