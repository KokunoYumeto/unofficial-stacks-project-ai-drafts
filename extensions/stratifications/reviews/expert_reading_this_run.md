# Whole-chapter expert reading in this run

Reviewer: `/root/independent_core`, GPT-6 Astra Pro; effort not exposed.
Date: 2026-11-27. Check type: targeted expert proof reading after exposure to
the supplied proofs, historical reviews, and the integrated revision.
This is separate from the earlier statement-only independent reconstruction.

## Snapshot and outcome

I read every source line of `chapter/stratifications.tex`, including all 46
labelled units, every complete proof, every literature remark, the introduction,
and the final scope discussion. The checked snapshot has 1835 lines and
SHA-256

`53998343108cc71fbb20ef6b8dd1195da8ce958302cfd1bfc17464e584064d21`.

The local snapshot and detailed reference-resolution receipt are identified in
`expert_reading_receipt_this_run.json`. All 40 external Stacks labels in this
snapshot resolve in the attached source, and every cited bibliography key is
present. That mechanical check is separate from checking what a source says.

**Outcome:** no mathematical error or unresolved proof step was found in the
integrated chapter's asserted results. The core coherent and flat comparison
proofs retain their complete stated scope. No hypothesis or conclusion needs
to be weakened on the basis of this reading. The chapter carefully treats the
deep derived comparison and other external theorems as imported results.
This is an expert reading by another instance of the same model, not a human
review or a proof-assistant certification.

One optional clarity edit was sent to the coordinator: in
`example-cartier-without-stratification`, replace “second term” by “degree-two
term,” since the contradiction uses the module after two Frobenius divisions.
The displayed computation itself is correct as written.

## Scope of primary-source checking

For the derived/coherent/flat core, I independently checked the Jiang,
Bhatt, and Stacks sources itemized in `core_literature.tsv` and
`core_stacks_reads.tsv`, before and after comparison as recorded in
`independent_core_this_run.md`. The newly integrated core references retain
those exact hypotheses. I also directly checked Bhatt and de Jong's local
coefficient description and global formal-cohomology conventions; the
separate report `bhatt_de_jong_scope_check.md` records a scope error in the
literal unrestricted algebraic reading of their Remark 3.9.

For the remaining chapter, this reading checks the written mathematical
arguments, their internal dependencies, and the stated scope of imported
results. I have not independently reread every primary source cited by the
other workers. Their separate source-read receipts, rather than this report,
are the evidence for exact pagination and full hypothesis verification of
those external theorems. In particular, this report does not claim a second
independent proof of Berthelot's lifted theorem, Ben-Zvi–Nevins' equivalence,
or the later derived-operator theorems.

After completing the independent core work, I read the six historical core
review files and all 38 objects of the prior `RECORDS.jsonl` in full.
Their hashes are in `prior_core_review_read_receipt.json`. They provide
historical attribution and evidence, not additional new-run proof checks.
The previous provenance and result identifiers must be retained where the
new chapter renders the same results; the earlier snapshot hashes and check
counts do not certify this revision.

## Core proofs and revisions

### Definitions, site comparison, and formal smoothness

The definition for a nonseparated morphism is given on compatible affine
charts, so subsequent affine reduction does not silently impose global
separatedness. The small and big test definitions distinguish their allowed
reduced maps, and every transition is an ordinary tensor pullback.

The new test-enlargement proof is valid over an arbitrary base. A finite
polynomial presentation provides a receiving small test for an arbitrary
nilpotent test. The product of the **actual** two receiving ambient rings,
followed by a sufficiently large diagonal-ideal quotient, gives a common
receiving refinement without changing either previous order. Its ideal is
finitely generated because the reduced algebra is finitely presented over
the base and the ambient algebra is of finite type. Parallel maps are
equalized by a finitely generated difference ideal, with the refinement
mapping to the source of the parallel pair. These are the correct comma-
category directions. Ordinary pullback of isomorphisms requires no module
flatness. The final finite-presentation conclusion uses Noetherianity only
on the chosen receiving rings, and base change preserves that conclusion on
arbitrary rings.

The formally smooth comparison supplies lifts locally on an arbitrary test.
Two and three lifts factor through finite double and triple diagonal
neighbourhoods, respectively. Their comparisons give canonical gluing and
all test-morphism compatibilities. This direct construction supports the
stated arbitrary-module and big-site scope without using the finite-
presentation hypothesis of the separate test-enlargement lemma.

### Graph completion and ordinary morphism descent

The graph Čech lemma uses Noetherianity exactly for flat completion and
completion of finite quotients. Reduction modulo the nilpotent test ideal
has an extra codegeneracy given by the fixed graph map. Its alternating
identities give a contraction after tensoring with every reduced coefficient
module. The finite filtration by powers of the test ideal then proves the
arbitrary-module assertion, with no tensor/inverse-limit interchange.
The new literature remark correctly distinguishes this from both Bhatt's
complete-flat-complex criterion and his intrinsic-diagonal cohomology formula.

Coherent-target faithfulness correctly applies nilpotent Nakayama without
assuming the target value finite beforehand. Only the target is finite.
Local Krull intersection kills the image at a graph prime over each test
prime, and faithful flatness of the corresponding local map detects zero.
There is no unjustified exchange of localization and infinite intersection.

The full-faithfulness lemma uses finite-module completion and flat Hom base
change with finitely presented source. The transported map respects both
cofaces because the original map is stratified. The Čech equalizer descends
it uniquely. Naturality is checked after the source test's faithfully flat
graph completion, where both maps agree. This avoids treating an arbitrary
coherent ordinary crystal as a derived crystal before a Tor argument.

### Derived input and ordinary lifting

The derived-input remark explicitly gives the enhanced equivalence used,
its classical finite-type test category, and its evaluation convention.
The local flat finitely presented morphism is separated, of finite type,
and of Tor-amplitude zero, so it meets Jiang's verified hypotheses.
The support-to-completion transition calculation is valid: the finite Čech
pieces invert products from the completing ideal, and their completed
pullbacks are zero. Applying the dual finite Čech argument to the cone of
a completion map likewise verifies composition of completed pullbacks.
No unbounded object is excluded in the cited formal-completion category.

For a finite coefficient module, completed vertex pullbacks are ordinary
finite modules; this does not require the finite diagonal neighbourhoods to
be flat over the vertex. For arbitrary flat coefficients, the derived
completion is a derived inverse limit of ordinary flat finite-level
pullbacks; the surjective transitions make it a degree-zero ordinary inverse
limit. The argument never identifies the completion of an arbitrary module
with tensor by the completed ring. Mapping spaces between the resulting
degree-zero objects are discrete, so the ordinary cocycle supplies the
necessary coherent descent data. For nonflat finite coefficients, only H^0
of a finite-neighbourhood derived restriction is asserted to be ordinary.

The nilpotent-connectivity remark uses the exact stated upper-bound result,
Stacks Tag 0H82(1), without a lower cohomological bound. The total-degree-zero
Tor spectral-sequence corner gives the ordinary H^0 base-change formula.
The printed-source proof slips already documented for that tag do not affect
this valid statement; the independent finite-filtration proof repairs the
relevant nilpotent specialization directly.

### Both main comparison theorems

The coherent theorem first proves full faithfulness by ordinary morphism
descent, then constructs a derived crystal from the lifted stratification.
On each test, its reduction is connective. Nilpotent reflection therefore
makes the test value connective, exactly the hypothesis needed for H^0 to
commute with ordinary pullback. Nilpotent Nakayama gives finite values on
Noetherian finite-type tests. The ordinary reduction of the completed
diagonal data recovers the original stratification. Test enlargement gives
finite presentation on all tests, and uniqueness from full faithfulness
gives the gluing cocycle. All claimed assertions are addressed.

The flat theorem applies nilpotent detection of Tor-amplitude [0,0] to
arbitrary unbounded derived test values. This implies both discreteness and
flatness. Conversely, a flat-valued ordinary crystal is derived Cartesian;
the derived equivalence identifies objects and morphisms. Arbitrary tests
are then handled by ordinary base change. For finite locally free
coefficients, coherent comparison supplies finite presentation on every
test and flat comparison supplies flatness. The cited finite-projective
criterion gives the final conclusion.

## Remaining proofs read in full

- **Field comparison:** the field-extension and rational-closed-point
  argument legitimately removes a ground-field perfection assumption from
  local freeness. The coherent comparison supplies finite presentation of
  all test values before the broader fibred-category result is discussed.
  Combining the two main comparisons gives finite local freeness on every
  arbitrary test. No purity hypothesis has been inserted.
- **Frobenius-divided comparison:** the power formula is independent of
  coordinate lifts and large enough Frobenius order. The polynomial
  thickenings are finite faithfully flat over the relative twists even when
  base Frobenius is not flat. Their double and triple products are nilpotent
  tests with the stated pigeonhole bounds. The transition comparison uses
  a map of descent diagrams, without a false Cartesian-square assertion.
  The cover used for the inverse identity is a nilpotent thickening of the
  given reduced test. Pure descent is applied only after cofinality of
  Frobenius kernel pairs with diagonal neighbourhoods has been proved.
- **Cartier example and node:** one Cartier division does not supply an
  infinite divided system. The degree argument on the projective line is
  correct. The node retraction is linear over the source of relative
  Frobenius, fixes the base ring, and establishes purity without flatness.
  Its fibre length and generic ranks correctly show nonflatness.
- **Smooth lifted Frobenius:** the statement retains smoothness, a
  nilpotent ideal containing p, and chosen base and relative Frobenius
  liftings. Its proof composes the stated external operator equivalence
  with the checked formally smooth ordinary comparison; it makes no
  nonsmooth mixed-characteristic claim.
- **Universal homeomorphisms:** the local p-power factorization gives the
  explicit inverse on arbitrary divided modules, with no uniform global
  exponent required. For the faithfully flat stratification lemma, the
  relevant diagonals are nilpotent by Noetherianity; the four-coordinate
  cocycle equation is exactly compatibility with descent of the diagonal
  comparison. Both inverse identities and morphism descent are supplied.
- **Cuspidal comparison:** the commutative square uses ordinary pullback
  on both sides, with the coefficient convention in Ben-Zvi–Nevins
  explained separately. The elementary cusp is a finite universal
  homeomorphism from the affine line and is a hypersurface. The class of
  t^3 modulo (t^2) gives the stated Frobenius-purity obstruction for every
  prime, including 2 and 3.
- **Invisible sections and counterexamples:** the lift and Frobenius-order
  identities prove naturality on every test, rather than on one isolated
  thickening. The detecting ring has the monic basis of length 2p, so the
  nonzero coefficient survives without a flatness assumption on the
  coefficient module. The square-zero base yields a nontrivial rank-one
  automorphism; the regular base keeps a noncoherent, nonflat target.
  These properties are proved explicitly and the examples do not
  contradict either coefficient theorem.

## Literature boundaries and final scope

The integrated remarks distinguish ordinary, PD, hyper-PD, and finite-level
operator constructions. Cohomological and pro-coherent results are not
silently converted into arbitrary ordinary coefficient equivalences.
Bhatt's characteristic-zero derived de Rham statements and lci
positive-characteristic PD statement retain their separate hypotheses.
The Bhatt–de Jong paragraph uses the safe formal PD cohomology conclusion,
not its problematic unrestricted algebraic coefficient remark.

The discussion of differential smoothness supplies an operator theorem,
not an unproved crystal-effectivity theorem. The log comparison retains
coefficient and log-smoothness hypotheses; the later derived-operator
remarks retain their own coefficient assumptions. The final open questions
are genuine unasserted extensions, not unresolved steps of a theorem in the
chapter.

The finite checks in `core_finite_checks_this_run.md` independently confirm
Čech signs and a finite family of square-zero nilpotence exponents. They
are not used to promote this reading to formal verification.


## Final editorial-diff check

Recorded 2026-11-27T23:54:53.727445+00:00 (28 November 2026, Europe/Berlin). I read the
complete diff from the expert snapshot above to the final 1,846-line chapter,
SHA-256 `5c4c622c5ad168531b29a67ec70da89e8c3b91fed174b8ffcb2e97a041e07eb9`.
The two literature paragraphs moved outside lemma environments retain their
meaning and citations. The rephrased implication from formal to differential
smoothness and the H^0 reduction paragraph preserve the mathematical
assertions. Source line wrapping changes no tokens of mathematical content.
The Cartier example now says “degree-two term,” resolving the optional
clarity suggestion. No mathematical correction is needed after these edits.
The original whole-reading receipt remains intact; this addendum records the
separate final-diff check rather than silently replacing its snapshot.


### Last morphism/object wording clarification

At 2026-11-28T00:03:10.600137+00:00 I read the amended Tonini--Zhang predecessor paragraph in
its full counterexample-section context. It now says that the **induced
morphism of ordinary stratifications** is zero, rather than ambiguously
calling the stratification zero. This accurately states the nonfaithfulness
example and changes no mathematical hypothesis, conclusion, or proof.
The resulting 1,847-line chapter has SHA-256 `61f17e7540495652ad33740f00ffab6bad11421e28f97b6b8023494be8da5930`.


## Final source-credit update, 28 November 2026

I read the complete final diff from the original whole-read snapshot, and reread
the introduction, the field-coefficient section including the entire proposition
and proof, and the universal-homeomorphism context in their current surrounding
text. The final snapshot has 1853 source lines and SHA-256

`422bad353ef7f25dba64593b67af450e448ca9dcde759fdbece6f66d2b2e8564`.

The substantive final change credits Saavedra Rivano, VI §1.2.1, p. 314, as an
earlier arbitrary-field local-freeness source and replaces the redundant
algebraic-closure explanation by an explicit use of this known result. The
field proposition's proof remains complete: the coherent theorem gives the
equivalence, the published result makes the evaluation finite locally free,
and the flat theorem plus coherent full faithfulness controls every test.
The exact hypotheses of Saavedra's assertion were directly read and match
this application. No modern Tannakian conclusion from the book's different
conventions is asserted.

The added Bhatt h-descent paragraph precisely identifies the author-authorized
reproduction in Langer–Zhang Theorem 2.2, pp. 6–7: absolute Frobenius divided
finite locally free sheaves on locally Noetherian F_p-schemes. It is contextual
literature, not an imported arbitrary-coefficient proof step. I read that
statement and its complete printed proof, but did not independently verify
its transitive derived h-descent and Frobenius inputs. These actual new
source reads and their limits are recorded in
`reviews/core_final_source_addendum.md`.

The main coherent, flat, and Frobenius theorem statements and proofs are
unchanged by this update. All 46 labelled units remain. No new mathematical
correction is needed. This is a targeted final-source and diff check following
the earlier complete expert read, not another independent reconstruction.

Receipt UTC: 2026-11-28T00:19:49.667170+00:00.
