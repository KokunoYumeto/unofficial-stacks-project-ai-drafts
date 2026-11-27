# Targeted comparison review after the independent freeze

Run STACKS_EXT_01; worker /root/independent_comparison; model GPT-6 Astra
Pro; effort inherited and not exposed; date 2026-11-27.

The independent reconstruction in independent_comparison.md was frozen
at 19:48:53 UTC with SHA256
7806c821a46b6247775b566fbe21c99bd6c5e3593f817ddf6da04212f56a89e6.
Only after root explicitly released the embargo did I read the manuscript
main.tex lines 124--331 (with the nearby overview and field corollary).
This second report is a targeted proof check, not a second independent
re-proof.

## Verdict and differences from the independent proof

The completed-Cech lemma, coherent-target faithfulness, and both main
comparison proofs are valid as written at their mathematical scope.
The manuscript's ordinary Hom-equalizer proof is appreciably shorter
than the independently reconstructed enhancement of every coherent
crystal. It avoids the latter's graph-completion Tor argument. The
coherent essential-surjectivity argument agrees with the independent
reconstruction: work on completed finite modules, use the derived
comparison only at its Noetherian finite-type scope, prove upper
connectivity by nilpotent filtration, and take H^0.

For the chapter, replace the manuscript's new proof of nilpotent Tor
amplitude detection by the existing Stacks result 0H75. The small/big
and arbitrary-test extension deserves a separate precise lemma, especially
when it is later used over a non-Noetherian base. The source statement
from Jiang alone does not include those tests.

## 1. Completed Cech lemma (paper lem:cech)

Before comparing the printed proof I expected to reduce modulo the
nilpotent ideal, use the given map A -> C as an extra codegeneracy,
and lift exactness through the finite I-filtration. The printed proof
is exactly this argument.

D^q is a finitely presented algebra over the Noetherian ring B, hence
Noetherian. A is R-flat, so D^q is B-flat. Noetherian completion is
D^q-flat (Stacks 00MB); consequently P^q is B-flat. The ideal ID^q is
finitely generated and completion commutes with the finite quotient,
by 00MA. Therefore P^q/IP^q is the graph completion over C.

The codegeneracy h_q applies a to the first A-factor and multiplies
into C. It sends the graph ideal into the graph ideal; hence it extends
to completions. With cofaces d_i inserting 1, h_{q+1}d_0=id and
h_{q+1}d_i=d_{i-1}h_q for i>0. These identities give the usual
contracting homotopy on the augmented alternating complex. They
remain valid after tensoring with an arbitrary C-module; no flatness
of that coefficient is assumed. Because P^q is B-flat, the filtration
by I^jN is a filtration by subcomplexes with exactly the stated
associated quotients. Finite induction gives exactness in all degrees.
There is no unjustified interchange with an inverse limit of arbitrary
modules. No correction required.

## 2. Coherent-target faithfulness (paper prop:faithfulness)

The target F_T is finite by nilpotent Nakayama, even when this is not
assumed before reduction. The argument only uses its finite quotient
modulo I; the source E_T is arbitrary. For the graph ring D=A tensor_R B,
the image of D tensor_B u_T vanishes modulo J^n for every n. The target
D tensor_B F_T is finite over the Noetherian D.

At each prime q of B, the nilpotence of I provides a corresponding
prime of C, hence a prime p of D containing J and contracting to q.
The image of each element remains in every (JD_p)^n after localization;
no assertion that localization commutes with infinite intersection is
needed. Krull intersection kills it. B_q -> D_p is flat and local,
hence faithfully flat. Thus u_T localizes to zero at each q. The
argument is valid with arbitrary source coefficients.

The passage from arbitrary tests to the finite-type test P/K^N is
valid, including the big site, using coordinate lifts. Its ring is
Noetherian in this proposition because R is Noetherian. No correction
required. Stacks inputs 00IP and 00HR say precisely what is used;
00IQ is a related stronger separation formulation and need not be
cited unless the chapter uses it separately.

## 3. Hom-equalizer full faithfulness (paper thm:coherent)

The displayed formal-value identities are justified because every
module being completed is finite over the Noetherian D^q. Both
D^q tensor_B E_T and D^q tensor_A E_V satisfy this condition; flatness
of the finite neighborhood over A is never asserted or needed.

For each finite double graph neighborhood, the two A-vertex maps
agree on the reduced test U. Thus their map to X x_S X factors through
a finite neighborhood of the diagonal. The crystal comparison between
those vertices is the original ordinary stratification. A stratified
map f_V therefore gives equal pullbacks to P^1 of the transported map
over P^0.

The map

    P^q tensor_B Hom_B(E_T,F_T)
      -> Hom_{P^q}(P^q tensor_B E_T,P^q tensor_B F_T)

is an isomorphism because E_T is finitely presented and P^q is B-flat.
This may be cited if an exact Stacks source is found, or proved in the
chapter in one sentence by taking a finite presentation and preserving
its Hom-kernel with flatness. H=Hom_B(E_T,F_T) is finite since B is
Noetherian and F_T is finite; the Cech lemma actually allows arbitrary
H anyway. Its equalizer recovers a unique map E_T -> F_T.

Functoriality across maps of Noetherian tests is not merely formal:
the ring maps on graph neighborhoods extend to completions, and after
base change to the source's P^0 both candidate maps become f_V. The
map B -> P^0 is faithfully flat: it is flat and P^0 -> C is surjective,
while Spec C -> Spec B is a homeomorphism. Equality after this base
change is equality on the source test. This verifies the manuscript's
naturality sentence. Open restrictions are covered by the same
argument, and uniqueness gives gluing. No gap found.

## 4. Coherent derived enrichment and H^0

The relevant objects are Q_q tensor_A M over COMPLETED diagonal
rings Q_q. Every Q_q is A-flat, since A is R-flat and the ordinary
tensor powers are followed by Noetherian completion. The resulting
module is finite over Q_q and complete. The ordinary stratification
gives compatible isomorphisms at finite levels, hence an isomorphism
of complete modules. Tensoring along a map of formal nerve terms
means derived tensor followed by derived completion. By associativity
on the chosen vertex factor it gives Q_r tensor_A^L M; A-flatness of
Q_r and finite-module completeness identify it with Q_r tensor_A M
in degree zero. Thus no false finite-level flatness is used.

A useful source bridge that occurs earlier than crystalline.tex is
Stacks More on Algebra, Lemma
more-algebra-lemma-restriction-derived-complete-equivalence, Tag 0925,
lines 26634--26684: for a flat map A -> B with A/I=B/IB, restriction
identifies the two derived-complete categories. It applies to an
original Noetherian ring and its completion. Stacks 0922 identifies
derived completion with Rlim of derived quotients. For the supported
version of Jiang's category, use Dualizing Complexes, Proposition
0A6X, with Lemma 0A6W for the two composites. These references avoid
the later chapter stacks-sheaves (Tag 0H0L).

For clarity, the compatibility of torsion/completion with a continuous
ring map has the following short proof. The cone of RΓ_I(K) -> K is
built from localizations K[f^{-1}] for generators of I. Their completed
pullbacks are zero when the image of I lies in the completing ideal
J. Therefore completing the pullback of the torsion approximation is
the same as completing the pullback of K. The analogous statement
for replacing the source ring by its completion follows from 0925
and the universal property of the derived completion (left adjoint
to the inclusion). This is the precise bridge from Jiang's supported
pullbacks to completed derived pullbacks; it need not be assumed.

Mapping spaces between the relevant degree-zero modules are discrete,
because their negative Ext groups vanish. The pullbacks just verified
are again degree-zero modules. Thus ordinary identity and cocycle
relations supply the coherent derived object, with no missing higher
homotopy datum.

Jiang Theorem 2.1, Remark 2.4, Proposition 6.2, and Theorem 6.3 have
the exact finite-type separated finite-Tor-amplitude Noetherian scope
used by the manuscript. Flatness gives Tor-amplitude zero. Locally
X is affine, hence separated. Arbitrary tests are handled separately.

The nilpotent-filtration proof of K_T in D^{<=0} is valid without a
bounded-below assumption. Each quotient of the finite I-filtration of
B is a C-module, and tensor associativity plus right t-exactness makes
the tensor with each quotient connective. The distinguished triangles
then make K_T connective. For a connective complex, the truncation
triangle gives H^0(Lh^*K)=h^*H^0(K). Therefore H^0(K) is an ordinary
crystal. Nilpotent Nakayama makes its finite-type values finite, and
hence coherent. Zeroth cohomology of the derived restriction to a
finite diagonal neighborhood is the ordinary restriction, so the
prescribed stratification is recovered. All steps check.

## 5. Flat coefficients

Here the manuscript has a simpler approach than my independent
completed-flat-module construction. At a finite neighborhood, the
pullback of a flat A-module is flat over that neighborhood. Thus
ordinary and derived pullback agree at every finite level, and the
compatible system directly gives an object in the formal derived
limit. It is valid for arbitrary rank; no completion/tensor exchange
is required.

The assertion used to make derived test values ordinary and flat is
exactly Stacks More on Algebra, Lemma
more-algebra-lemma-check-tor-dimension-modulo-nilpotent (Tag 0H75),
lines 17307--17347, applied with amplitude [0,0]. It has no boundedness,
Noetherian, or finite-generation hypothesis. The chapter should cite
it rather than reproving it as a new result. Conversely a flat-valued
ordinary crystal is already derived Cartesian. The two constructions
are inverse by the derived comparison, and discreteness of mapping
spaces identifies the ordinary morphisms. Arbitrary tests follow by
Section 6 below.

Finite locally free values can be deduced using the coherent and flat
comparisons together: a finite locally free stratified module yields
a coherent crystal and a flat-valued crystal, identified by coherent
full faithfulness (or the constructed inverse). Its arbitrary values
are finitely presented and flat, hence finite locally free. The
manuscript's local basis-lifting proof is also correct. In that proof,
flatness makes the kernel's reduction zero, and nilpotence kills the
kernel without requiring it to have been finitely generated first.

## 6. Arbitrary-base enlargement lemma checked separately

The following statement is valid over an arbitrary base ring R:
if A is finitely presented over R, ordinary quasi-coherent crystals
on small affine tests whose ambient rings are finitely presented over
R determine and extend uniquely to all small and big classical tests.
One then glues on affine opens of X and the base.

Choose A=P/K with P a finite polynomial R-algebra and K finitely
generated. For an arbitrary affine test B' -> B with nilpotent
kernel and map A -> B, lift the generators to B'. If the kernel's
Nth power is zero, then K^N maps to zero, giving a map from the test
to (X,Spec(P/K^N)). The latter ambient algebra is finitely presented:
K^N is finitely generated.

For two receiving finitely presented small tests (X,T_1),(X,T_2),
form their affine product over Spec R and take a sufficiently high
neighborhood of its diagonal copy of X. The graph ideal is finitely
generated. One way to check this is that X and the product are
finitely presented over R, and a morphism from a finitely presented
R-scheme to an affine finite-type R-scheme is finitely presented;
in coordinates, finitely many generators of the target ring add
only finitely many relations to a finite R-presentation of A.
The given arbitrary test factors through a finite power of that
ideal, because its reduction maps to diagonal X. This supplies a
receiving test that maps to the two former ones.

For two parallel compatible maps T_1 -> T_2, their closed equalizer
is cut out by differences on a finite set of R-algebra generators of
O(T_2). Thus the equalizer's ring is a quotient of the finitely
presented O(T_1) by a finitely generated ideal and is still finitely
presented over R. It contains X and is a nilpotent thickening of X,
and the fixed arbitrary test factors through it. The direction is
crucial: the equalizer maps TO T_1, so it equalizes the parallel maps
by PRECOMPOSITION. The relevant comma category is cofiltered, not
filtered. Jiang's printed Appendix proof has a direction typo in its
list of cofiltered conditions; we do not copy that sentence.

All transition maps after pullback of a crystal are isomorphisms.
Nonemptiness, common refinement, and equalization therefore make the
pulled-back module independent of the receiving finite test, with
canonical transitive identifications. Applying the construction to
maps of arbitrary tests gives the crystal compatibility. Localization
and sheaf gluing finish. This proves the desired arbitrary-base
form and avoids any implicit Noetherian use in a later Frobenius
argument. If one writes a direct coordinate-lift/double/triple-neighborhood
proof, the parallel-equalizer paragraph is optional, but it is valid.

## 7. Field corollary observed while reading the assigned span

The supplied local-freeness proof is valid: after extension to an
algebraic closure, at a closed point the formal fiber of the diagonal
stratification identifies the completed stalk with a free module;
faithful flatness of completion descends freeness. The nonfree locus
of a finitely presented module is closed and a finite-type algebra
over a field is Jacobson, so checking closed points suffices. Field
extension descends finite local freeness. For chapter placement, the
exact result is already in Tonini--Zhang Theorem 6.8(3); it should be
cited at its source and not presented as a new result. The all-values
crystal conclusion can also follow from the coherent and flat
comparisons, so a second external claim is not indispensable.

## Check event recommendations

- lem:cech: targeted-proof-check, complete, no fault found.
- prop:faithfulness: targeted-proof-check, complete, no fault found;
  target coherence suffices, source arbitrary.
- thm:coherent: independent-re-proof (frozen first report) and
  targeted-proof-check (this report), complete, no correction.
- thm:flat: independent-re-proof (frozen first report) and
  targeted-proof-check (this report), complete; nilpotent Tor step
  identified as already in Stacks 0H75.
- new ordinary-test-enlargement lemma: targeted-proof-check, complete,
  arbitrary base and finitely presented ambient tests.
- derived completion bridge: used-and-rechecked source statements
  0A6W, 0A6X, 0922, 0925; continuous-map form justified above.

No Stacks error was found. The direction typo mentioned above is in
Jiang's Appendix B, not in the Stacks project, and should therefore
not be entered in STACKS_ERRATA.tsv.
