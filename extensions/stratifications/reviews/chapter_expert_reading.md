# Complete adversarial expert reading of the assembled chapter

Run: STACKS_EXT_01. Worker: /root/independent_comparison.
Model: GPT-6 Astra Pro; effort inherited and not exposed.
Check type: targeted full-chapter proof review, not independent re-proof.
Date: 2026-11-27.

## Exact reviewed artifact

Path: chapter/stratifications.tex.
Snapshot taken: 2026-11-27T20:00:20.827908+00:00.
Length: 1228 lines.
SHA256: 024ad8e1cbbc17f4231073ca9db31e55cadcb23fc0b913ca925118038c82edf3.

I read the entire actual file in this snapshot, including every definition,
remark, lemma, proposition, theorem, example, introduction, and closing
scope discussion. I checked every proof against its hypotheses and the
objects constructed in it, and compared coverage with all thirteen rows
of the attached STATEMENTS.tsv. I did not edit the chapter. A later source
revision must be checked against this snapshot before this event is
attributed to that revision.

## Outcome and required change

No mathematical gap or false assertion was found. All thirteen original
formal items are represented. The new bridges supply the scope required
by the main results; no claim that finite diagonal neighborhoods are flat
is used. There is one concrete formula typo to correct:

- Frozen line 729: `\widetilde a^{,q}` must be
  `\widetilde a^{\,q}` or simply `\widetilde a^q`.
  The formula is the qth power of a lift. The surrounding sentences and
  proof use this correct meaning, so no mathematical result changes.

The independent initial proof checks and computational certificates are
separate events. This review is not formal verification and is not a new
statement-only reconstruction. It is also not a PDF layout review.

## Per-unit review

| Unit | Checked scope and result |
|---|---|
| definition-diagonal-neighbourhoods | Products, powers, indexing n+1, and affine-chart interpretation for nonseparated morphisms are consistent. |
| definition-stratification | Orientation p1-to-p0, restriction compatibility, identity and triple cocycle are consistent with all subsequent uses. |
| definition-infinitesimal-crystal | Small versus big tests, ordinary pullback, quasi-coherence, value at X, and coefficient adjectives are explicit. |
| remark-restriction | Construction from two crystal maps and triple composition gives exactly the defined stratification. Constant-base examples use ordinary tensor associativity. |
| lemma-test-enlargement | Checked existence of polynomial lifts, finite presentation of P/K^e, independence via double neighborhoods, triple transitivity, functoriality, presentation changes, gluing, and finite presentation of arbitrary values. No Noetherian assumption is used until the last paragraph. |
| remark-formally-smooth-comparison | Used as the classical published comparison, with lifting condition stated. It is not presented as a new result. |
| lemma-completed-cech | Completion flatness, finite quotient identification, extra codegeneracy identities and finite nilpotent filtration establish exactness for every module N. |
| proposition-coherent-target-faithfulness | Nilpotent Nakayama requires no prior finiteness; Krull intersection is used only on the finite target. Localization does not assume interchange with infinite intersections. Source coefficients remain arbitrary. |
| lemma-coherent-full-faithfulness | Finite completion identities, exact Hom base change, equalizer descent, faithful-flat uniqueness and compatibility across tests all check. |
| remark-derived-comparison | Jiang is used only for affine separated finite-type finite-Tor-amplitude schemes over a Noetherian base and finite-type tests. Completion/support translation uses earlier Stacks results with the appropriate pullback convention. |
| lemma-nilpotent-connectivity | The finite ideal filtration proves the upper bound for initially unbounded complexes. The truncation triangle gives ordinary H0 pullback. |
| lemma-lift-stratification | Finite case works on complete finite modules and uses flatness of the completed vertex maps. Flat arbitrary-rank case works at the finite levels. Discrete mapping spaces are invoked only after the relevant derived objects/pullbacks are modules. |
| theorem-coherent-comparison | Full faithfulness, derived essential surjectivity, nilpotent connectivity, H0 crystal, finite generation, extension to arbitrary tests and global gluing all check. |
| remark-degree-zero | Correctly warns that the intermediate derived coherent crystal need not be discrete on arbitrary big tests. |
| theorem-flat-comparison | Uses the exact Stacks nilpotent Tor-amplitude result, with [0,0] interpreted as an ordinary flat module. Converse, morphisms, arbitrary tests and finite locally free restriction check. |
| proposition-comparison-over-field | The application of Tonini--Zhang over arbitrary k is justified affine-locally by the fpqc perfect-closure cover. Coherent and flat comparison then identify all test values as finite locally free. |
| definition-frobenius-divided | Twist, direction of relative Frobenius and transition pullback conventions are consistent. |
| theorem-frobenius-divided | Both inverse constructions, finite-free test covers, descent cocycles, noncartesian transition square, arbitrary-test recovery and pure descent check. One qth-power TeX typo is listed above. |
| example-relative-node | Monic branch basis, relative Frobenius twists and source-linear splitting check in every characteristic p and over arbitrary R. |
| lemma-frobenius-divided-homeomorphism | Reducedness gives injectivity; finite generation gives a local common power; the reverse factor and twisted shifted inverse check. The gluing argument does not assume a global exponent on a nonquasicompact scheme. |
| lemma-stratifications-flat-homeomorphism | Nilpotent kernel pair, effectiveness of module descent, descended diagonal comparison, four-coordinate compatibility and triple cocycle check for arbitrary coefficients. |
| proposition-cuspidal-comparison | Published BZN hypotheses are supplied by smoothness and goodness propagation. Crystal invariance and the commuting comparison square imply the assertion. The cusp calculation and nonpurity witness check. |
| lemma-invisible-section | Lift independence, independence of n, naturality, sheaf gluing, zero evaluation and the monic-basis nonzero detector all check without flatness of L. |
| example-nonnoetherian-nonfaithfulness | Square-zero extension, pole recurrence, non-Noetherianity, finite-free rank p, complete-intersection fibres and nonidentity rank-one automorphism check. |
| example-noetherian-nonfaithfulness | Same section construction over the regular base, quasi-coherence, noncoherence and nonflatness of the target check. |
| example-characteristic-two-witness | Pole orders, polynomial expansion, basis independence and the involution calculation check. |

The introductory claims match the proved results. The final section makes
no claim that coherence of the base ring, weak proregularity, or
Noetherianity alone establishes comparison for arbitrary coefficients.

## High-risk steps checked in detail

### 1. Test enlargement over an arbitrary base

For A=P/K finitely presented over R, K and K^e are finitely generated, so
the canonical ambient rings P/K^e are finitely presented. Coordinate
lifts send K into a nilpotent ideal, so a common power is killed even
when the test is not Noetherian. Two lift systems produce a map from the
tensor product of the polynomial algebras. Its graph ideal maps to the
nilpotent test ideal. One can increase the orders of the receiving tests
until the chosen graph neighborhood maps to both; compatibility with
these increases is already part of the crystal. Triple products give
canonical transitivity, and the repeated-choice case gives the identity.
The same argument handles morphisms and two presentations. This supplies
both site-size enlargement and arbitrary-test extension, without relying
on an unproved extension of Jiang's scope.

A reader might prefer the cofiltered-category formulation, but it is not
required for this direct double/triple construction. If that formulation
is introduced, parallel maps must be equalized by precomposition with a
closed equalizer, not by postcomposition.

### 2. Coherent full faithfulness

For a Noetherian test, the target and source values become finite by
nilpotent Nakayama. Tensoring each with D^q gives finite D^q-modules,
so passing to completion uses exactly the finite-module version of
completion/tensor compatibility. The double graph comparison restricts
the ordinary stratification, because the two vertex maps agree after
reduction to U and hence factor through a finite intrinsic diagonal
neighborhood. Flat Hom base change from Stacks 087R identifies a
transported map with an element of P^0 tensor_B Hom(E_B,F_B). Its two
cofaces agree, and the completed Cech equalizer supplies the descended
map. B -> P^0 is flat and hits all primes via the nilpotent quotient C,
so it is faithfully flat. This detects compatibility with all test maps.
The argument does not require P^1 to be an uncompleted tensor square of
P^0.

### 3. The derived/ordinary interface

The finite coefficient construction uses Q_q tensor_A M, where Q_q is
the Noetherian completed tensor power and is flat over every vertex A.
The finite quotients B_q/J_q^m need not be A-flat; the proof explicitly
avoids that false claim. Completed derived pullback of the displayed
object is the completed vertex pullback at the target, by associativity.
It is again a finite complete ordinary module. Consequently the ordinary
cocycle gives all the required coherent identifications because the
mapping spaces between the relevant modules are discrete.

In the arbitrary-flat case, the finite-level pullbacks are themselves
flat over the finite neighborhood. This directly gives the derived
formal object; no unjustified interchange of infinite completed tensor
products occurs.

Jiang's theorem is not assumed to preserve hearts. The separate finite
nilpotent filtration proves connectivity, and only then does H0 commute
with ordinary pullback. In the flat case, Stacks 0H75 and 0654 prove
discreteness and flatness without a boundedness hypothesis. The
coherent and flat conclusions thus use different justified bridges.

### 4. Frobenius covers, inverse constructions and purity

The presentation C_n=P/(f_i^q) is a base change of the relative Frobenius
of polynomial space. Frobenius of R need not be flat: tensoring the
presentation is right exact, and its image ideal is generated by f_i^q.
The relative polynomial Frobenius fixes the right R-factor and has the
q^d standard monomial basis, so a_n is finite faithfully flat.

For the r-fold fibre product, the diagonal ideal has s+d(r-1)
generators with qth power zero, yielding the stated nilpotence bound.
The transition T_n -> T_{n+1} is not claimed to make a cartesian square;
instead the chapter checks the map of descent diagrams. This is the
necessary condition for descending the transition isomorphism.

For an arbitrary test with I^m=0, Z=T_n x_{X_n} T is a finite faithfully
flat cover. Its closed copy of U has ideal generated by I and d
differences whose qth powers vanish. A monomial surviving all those
relations has degree at most m-1+d(q-1), which proves the stated bound
m+d(q-1). The same construction on the double cover verifies descent
compatibility. This proves recovery of the original crystal rather than
merely finding a noncanonical isomorphic value.

The pure case uses the module meaning of purity, not scheme-theoretic
universal injectivity. The ideal of X x_{X_n} X is D^[q], and the
inclusions D^{d(q-1)+1} subset D^[q] subset D^q give cofinality on pairs;
the same reasoning on 2d differences handles triples. Composition of
pure ring maps remains pure. The exact pure module-descent theorem in
Stacks then supplies arbitrary modules and all transitions. The
constructed stratification agrees with crystal restriction by the
same power formula.

### 5. Field hypothesis and Tonini--Zhang semantics

I read the attached Tonini--Zhang source directly: Axiom A is equality
of the category of vector bundles with the category of finitely
presented quasi-coherent sheaves on the relevant fibred category.
Theorem 6.8(3) requires an fpqc cover U over k^perf such that every
nonempty closed subset contains an adically separated point. For an
affine finite-type k-scheme V, take U=V x_k k^perf. This is an fpqc
cover and is finite type over the field k^perf, hence Noetherian.
Every local ring of U is Noetherian local and is separated for its
maximal-ideal topology by Krull intersection. Thus the hypothesis
holds, regardless of reducedness or separability over k. In
characteristic zero k^perf is k. For a scheme only locally of finite
type the argument is applied on affine opens, so no global
quasicompactness assertion is needed.

Proposition 6.12 identifies the finite-diagonal convention with the
stratifying-site convention. A coherent module on these finite-type
schemes is finitely presented, and its pullback to any extendable test
remains finitely presented. This is exactly the coefficient class
needed for Axiom A. Theorem 6.8(4) concerns finitely presented crystal
values; the chapter supplies that condition via coherent comparison.
The proposition's actual proof also establishes all test-value local
freeness from the flat comparison and coherent full faithfulness, so it
does not accidentally assume those values are already vector bundles.

### 6. Universal homeomorphisms and the cusp

For reduced A and finite universal-homeomorphic A->B, the kernel is
zero. The Stacks power criterion is applicable because the rings are
in characteristic p. A common exponent on finitely many algebra
generators gives B^{p^N} subset A. The map B tensor_{k,F^N} k -> A,
b tensor c -> b^{p^N}c, satisfies the two stated factorizations. Pullback
by its twists, after shifting the divided system N steps, gives an
inverse with all transitions; the calculation is valid for modules of
arbitrary rank.

In the finite faithfully flat homeomorphism lemma, V x_W V and the
covers D' of finite W-diagonal neighborhoods are Noetherian nilpotent
neighborhoods of the corresponding V-diagonals. On the double cover,
the equality epsilon_12 epsilon_24 = epsilon_13 epsilon_34 is exactly
the module-descent compatibility. It follows from the ordinary triple
cocycle, pulled back to the fourfold neighborhood. Identity, cocycle
and morphisms can all be tested after faithful flat base change.

For the published cusp input I directly checked BZN Proposition 2.11,
Theorem 3.11, Theorem 4.3, Remark 4.5 and the pro-category convention.
Smoothness makes Y very good; the cuspidal-quotient proposition propagates
very goodness to the morphism and X. Their theorem treats ordinary
stratifications and arbitrary quasi-coherent coefficients. Remark 4.5
identifies the left-module functor with ordinary f^*. Thus the
commutative-square proof uses the correct functor. The separate
finite-flat-homeomorphism lemma remains a valid rendered paper item
although this proof uses the broader published cusp result.

For A=k[t^2,t^3], the monic v-presentation establishes its equation;
the even and odd exponent supports prove injectivity. Its normalization
is finite with generators 1,t and is an isomorphism away from the
origin, with unchanged residue field at the origin. The universal
homeomorphism claim follows. For nonpurity, t^3 is nonzero modulo
(t^2), but its Frobenius image lies in (t^{2p}) because t^p belongs to
A for every p>=2. This is the required noninjective module base change.

### 7. Counterexample checks

The sequence b_n has exactly the exponent recurrence needed to
make the testwise section stable as n increases. The test nilpotence
kills the difference between successive choices and between lifts.
This gives a natural family on every test, rather than a one-level
descent obstruction. The detecting test has a monic polynomial of
degree 2p, so z^p is an independent basis position; tensoring with an
arbitrary L preserves that direct-sum description. Thus b_1 nonzero
proves the morphism is nonzero, even for nonflat L.

For the square-zero extension, every section value lies in the image
of the square-zero ideal, so 1+sigma and 1-sigma are inverse automorphisms
on every test. Its evaluation is the identity. The pole module is
not finitely generated, since multiplication by polynomials cannot
create arbitrarily large pole orders from finitely many elements.
For the Noetherian-base example, the target value is p copies of that
module as an R-module; it cannot be finite over A. It is not flat
because t is a nonzerodivisor of A and kills the indicated nonzero
coefficient. The p=2 expansion and involution are consistent.

## Coverage of all original formal items

| Paper label | Chapter rendering |
|---|---|
| def:ordinary-crystals-stratifications | definition-diagonal-neighbourhoods; definition-stratification; definition-infinitesimal-crystal; remark-restriction |
| thm:coherent | theorem-coherent-comparison |
| thm:flat | theorem-flat-comparison |
| thm:counterexample | example-nonnoetherian-nonfaithfulness, supported by lemma-invisible-section |
| thm:frobenius | theorem-frobenius-divided |
| cor:noetherian-counterexample | example-noetherian-nonfaithfulness |
| cor:cusps | proposition-cuspidal-comparison |
| lem:cech | lemma-completed-cech |
| prop:faithfulness | proposition-coherent-target-faithfulness |
| cor:field | proposition-comparison-over-field |
| cor:node | example-relative-node |
| lem:homeomorphism | lemma-frobenius-divided-homeomorphism |
| lem:flat-homeomorphism | lemma-stratifications-flat-homeomorphism |

The changes of theorem/corollary labels to example/proposition units do
not lose any asserted coefficient or geometric scope.

## Source and verification limits of this event

The earlier core-source audit supplies exact source receipts for the
completion, flatness, Hom and derived-category facts. During this
reading I additionally reread the needed Tonini--Zhang and BZN passages,
the Stacks universal-homeomorphism power criterion, the pure module
descent theorem, the fpqc descent statement, relative Frobenius
finiteness, principal parts, the polynomial regularity proposition,
and the local-complete-intersection Cohen--Macaulay statement. No
source-scope mismatch was found. The root and other worker's separate
receipts remain responsible for the scan-page locators for Grothendieck
and Mesablishvili and for external PDF pagination; I did not inspect
those PDF images in this event. Computational re-executions and visual
PDF QA are also separate events.

Subject to correcting the single exponent typo and checking any later
changes against this snapshot, the full mathematical chapter passes
this adversarial expert reading.

## Checked follow-up revision

After root's corrections I compared the entire diff with the reviewed
snapshot. The resulting chapter SHA256 is
7ababaa7b4a330db2300d75c69d467e98af6503fb37b14e4c2993af9825b17f4.
The qth-power formula is now `\widetilde{a}^{q}`. The constant torsion
example is made concrete with X=S=Spec(Z), N=Z/pZ. The formally smooth
remark now states local membership in the stratifying site rather than
literal equality of sites. The node basis is rewritten in prose, and
O_inf is explicitly defined. I checked all five diff hunks: they preserve
or clarify the mathematics, and the one required formula correction is
resolved. The field paragraph already had the correct reference to
finite presentation of test values in the reviewed snapshot. This
follow-up version therefore passes the expert reading without an
outstanding mathematical correction.


## Final source-reuse revision checked (2026-11-27)

I read the complete actual diff from the fully reviewed chapter snapshot to
the final source with SHA256
`4d4c8599091f87d658e4a3d7c39d82a936ed37e6de5735bd6a4f60828f1325c0`.
In addition to the previously acknowledged notation and exposition edits,
this replaces the former nilpotent-connectivity lemma and its repeated
proof by `remark-nilpotent-connectivity`, citing Stacks Tags 0H82(1) and
061Z. I read both entire cited source units and checked the exact
specializations; the source audit and its two local proof corrections
are in `reviews/nilpotent_connectivity_source_review.md`.

The replacement is mathematically correct for arbitrary complexes and
arbitrary nilpotent ideals, with no cohomological lower bound or ideal
finite-generation requirement. The H^0 identity follows from the unique
total-degree-zero term of the stated first-quadrant spectral sequence.
Both internal label references were changed to the replacement remark.
This is a source-reuse correction and does not weaken any of the thirteen
paper assertions or any arbitrary-test/coefficient scope previously
reviewed. It also resolves the requirement to cite an existing Stacks
argument instead of presenting it as a new bridging proof.

One purely editorial leftover was sent to root: the sentence immediately
after the first new Remark reference still says “the same lemma”. It
should say “the same remark” or refer to its spectral sequence. This
word does not change the meaning or proof. This final-diff check is
targeted, not a new independent reconstruction and not a formal proof
certificate. No further mathematical correction was found.
