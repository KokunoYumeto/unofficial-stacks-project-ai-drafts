# Secondary adversarial read of the chapter core

Checker: GPT-6 Astra Pro, inherited/unreported effort, run STACKS_EXT_01,
worker independent_frobenius. Date: 2026-11-27. This is a targeted proof
check after reading the chapter text, not a statement-only independent
re-proof. Input: chapter/stratifications.tex as present before the Frobenius
and counterexample fragments were appended.

Scope: definitions and ordinary test enlargement; the completed Cech
lemma; coherent-target faithfulness; coherent morphism descent; nilpotent
connectivity; the use of these in coherent/flat/field comparison. This
worker has not independently verified the translation of Jiang's supported
derived categories to completed categories. That external bridge and the
coherent lift's completed derived pullback are outside this secondary
check; root and the comparison worker check them separately.

## Checks completed without a mathematical fault

1. **Test enlargement.** Every affine big test receives the polynomial
presentation map P/K^e after lifting finitely many coordinates. To compare
choices, the diagonal-copy ideal in P tensor_R P maps to the nilpotent
test ideal. Its sufficiently small quotient is a small finite-presentation
test. The orders of the two chosen P/K^e targets can be increased until
both projections factor through them. Three sets of coordinates give the
required cocycle. This produces transitions for arbitrary test maps, not
only isomorphisms. Since the closed test and ambient test have the same
underlying topology, affine covering and changes of X/S charts glue.
Finite presentation on all tests follows from finite values on these
Noetherian polynomial tests, then ordinary base change.

2. **Completed Cech exactness.** Each D^q is flat over B because A is flat
over R. Its Noetherian completion P^q is flat over D^q, hence over B.
Reduction modulo I commutes with completion because D^q/ID^q is a finite
D^q-module. Evaluating the first A-factor over C=B/I supplies an extra
degeneracy on the completed augmented nerve; it is continuous because
it preserves the graph ideal. The displayed identities h d_0=id and
h d_i=d_{i-1}h give h d+d h=id. They are C-linear and hence survive tensor
with arbitrary C-modules. The finite filtration I^jN gives termwise
short exact sequences because the P^q are B-flat. Finite induction yields
exactness for arbitrary N without any tensor/inverse-limit interchange.

3. **Coherent-target faithfulness.** The target value F_B is finite by
the nilpotent form of Nakayama, although no finiteness is assumed before
that argument. D tensor_B F_B is finite over Noetherian D. The image of
a morphism zero after each D/J^m lies in every J^m of this finite target.
For every prime q of B, the quotient D->C gives a prime p over q containing
J. Local Krull intersection kills the image after localizing at p. The
flat local map B_q->D_p is faithfully flat and detects its vanishing.
The source need not be finite. This handles all test rings after the
test-enlargement lemma.

4. **Coherent full faithfulness.** Finite module completion turns the
crystal identifications at all finite graph neighbourhoods into the
completed identifications written in the chapter. The map v at X respects
both A-factor descriptions exactly because it is stratified. Flat base
change for Hom applies since E_B is finitely presented over the Noetherian
ring B. Apply the previous completed Cech exactness to Hom_B(E_B,F_B)
to obtain the unique map on B. For an arbitrary map of finite-type tests,
the completed graph algebra of the target maps continuously to every
finite graph algebra of the source; therefore both proposed transition
maps become the pullback of v on those quotients and on the source
completion. That source completion is faithfully flat over B: flatness
is known and its quotient C has the same spectrum as B. This justifies
the compatibility argument even for nonflat maps of tests.

5. **Nilpotent connectivity.** Associativity of derived tensor first
bounds K tensor_B V above for every C-module V. The finite filtration of
B by powers of I then bounds K itself, using finitely many triangles.
This does not require K bounded below. Tensoring the truncation triangle
preserves the strict upper bound on tau_{<=-1}K, yielding the H^0 ordinary
base-change formula. There is no implicit claim that a nonflat coherent
coefficient gives a discrete derived crystal.

6. **Ordinary extraction and gluing.** Once the stated derived input is
granted, the coherent construction uses exactly the upper bound needed
to obtain ordinary pullback on H^0. Nilpotent Nakayama makes its finite-type
test values finite; test enlargement then makes arbitrary values finitely
presented. Full faithfulness glues the local constructions canonically.
For flat coefficients, Tor-amplitude [0,0] implies both discreteness and
flatness, and flat-valued ordinary crystal maps are the same as derived
maps. Finite locally free scope follows by combining this with finite
presentation from coherent comparison. The field proposition's proof
correctly uses these two theorems plus published local freeness, rather
than inferring flatness of an arbitrary crystal from its evaluation alone.

## Editorial precision sent to root

The field section's sentence attributing finite presentation of all test
values from coherent evaluation to the test-enlargement lemma alone should
cite the coherent comparison, or explicitly insert nilpotent Nakayama on
finite-type tests. The lemma as stated assumes finite values on those
tests. The proposition's actual proof already uses the coherent theorem
correctly. Tonini--Zhang Proposition 6.12 begins on preprint p.23 and its
proof continues on p.24; the complete locator is pp.23--24.
