# Second targeted attack: test enlargement

Run STACKS_EXT_01; worker /root/independent_comparison.
Model GPT-6 Astra Pro; effort inherited/not exposed; 2026-11-27.
Check type: targeted proof check after seeing the chapter, not an
independent statement-only re-proof.

Reviewed lemma: lemma-test-enlargement and its proof, in the chapter
version SHA256
7ababaa7b4a330db2300d75c69d467e98af6503fb37b14e4c2993af9825b17f4.
This is an additional attack on the residual scope risk, following the
complete expert reading. No mathematical correction is required.

## An explicit indexing construction

Fix affine X=Spec A and S=Spec R with A=P/K, where P is a polynomial
R-algebra on finitely many generators and K is finitely generated.
For an affine big test T=Spec B, U=Spec C, let I=ker(B->C) and choose
m with I^m=0. A lift lambda:P->B of P->A->C gives a morphism of big
tests to the small test (X,Spec(P/K^e)) for any e>=m. The latter is
finitely presented over R. Every value on T is forced, by the crystal
property, to be

    B tensor_{P/K^e} E_{P/K^e}.

This tensor product requires no flatness or finite generation of E.

For two lifts lambda_1,lambda_2, let Q=P tensor_R P and let J be the
kernel of Q->A obtained by sending both factors to A. Their combined
map Q->B takes J into I, so it factors through Q/J^m. If e_1,e_2>=m,
each vertex map P->Q induces P/K^{e_i}->Q/J^m, since the image of
K^{e_i} lies in J^{e_i}, which is contained in J^m. The two crystal
isomorphisms on the small test (X,Spec(Q/J^m)) therefore give a
specified comparison between the two candidate modules on T.

An increase in m or either e is compatible with quotient maps between
the same small tests. Thus the comparison does not depend on the
chosen bound. If initially a map happens to factor through a smaller
e even though I^e is not zero, replace e by a larger bound; the
crystal map from the smaller test to the larger one canonically
identifies the resulting pullbacks. This explains precisely the
chapter's phrase about increasing orders.

For three lifts, the corresponding quotient of P tensor_R P tensor_R P
by a power of the diagonal ideal maps to all the double neighborhoods,
after a common increase of orders. The crystal composition law makes
the comparison from lift 3 to lift 1 the composite via lift 2.
For identical lifts, the map to the double neighborhood factors through
the diagonal polynomial thickening, where both vertex maps are the
same; hence the self-comparison is the identity. This gives canonical,
transitive identifications rather than unspecified isomorphisms.

For a morphism of tests T'->T, the images in B' of the chosen lifts
for B are valid lifts for T'. Compare them with the separately chosen
lifts for T' by the preceding construction. Ordinary tensor
associativity gives the pullback transition isomorphism. A triple
comparison proves compatibility with a composite of test morphisms.
This directly supplies the crystal structure; no unproved categorical
cofinality theorem is needed.

## Recovery, full faithfulness and changes of presentation

If T was itself a small test, its given crystal isomorphism along
T->Spec(P/K^e) identifies its original value with the forced value.
The same composition relation shows that the constructed transitions
are the original ones. This applies in particular when one starts
with only the finitely presented small-test category. A morphism of
crystals is forced on T by its map on E_{P/K^e}; the double-neighborhood
comparison ensures independence, so the extension is fully faithful
as well as essentially surjective.

Two finite polynomial presentations P_1->A and P_2->A are compared
using P_1 tensor_R P_2->A. Its kernel is finitely generated, because
A is finitely presented over R; equivalently use Algebra 00F4 and
00R2. The resulting finite graph neighborhoods are again allowed
small tests. Triple products handle three presentations. The
construction and its uniqueness are therefore presentation-independent.

## Edge cases attacked

1. **Non-Noetherian base.** Every required finiteness assertion is finite
   presentation, supplied by a finite polynomial presentation and the
   finitely generated ideal K^e. No Artin--Rees, completion exactness,
   Krull intersection, or Noetherian closure property occurs here.

2. **Arbitrary nilpotent ideal on the test.** I need not be finitely
   generated. The single hypothesis I^m=0 kills the image of the whole
   graph-ideal power J^m. There is no attempt to bound nilpotence from
   a finite generating set of I.

3. **Arbitrary coefficient modules.** Only pullback of actual
   isomorphisms and ordinary tensor associativity are used. Tensor need
   not preserve an injection or a kernel. There is no implicit descent
   theorem for an arbitrary nonflat ring map.

4. **Big tests whose U->X is not an immersion.** The map U->X is used
   only to obtain A->C. A morphism from the big test to the small
   canonical test is permitted to have this arbitrary U->X as its
   reduced map. The source U is never asserted to be open in X.

5. **Small tests with U a proper open of X.** Their map to the
   canonical test has the given open inclusion U->X and therefore is
   a valid small-site map. Recovery of the original value uses that
   very crystal transition.

6. **Nonaffine tests.** An affine open in T has affine closed
   reduction U. If its map to X does not land in one affine chart,
   cover U by inverse images of affine opens of X; the same underlying
   opens exist in T because the immersion is nilpotent. Then refine
   to affine opens of T. The constructed transition maps respect
   localizations. Quasi-coherence and the module sheaves glue by the
   usual Zariski gluing property.

7. **Nonseparated or nonquasicompact X.** Work on affine opens over
   affine base opens. On overlaps, compare both constructions with
   the restriction of the same small crystal. Uniqueness of the
   extension gives canonical overlap isomorphisms, and uniqueness
   gives their cocycle. No uniform presentation or nilpotence bound
   is needed across a nonquasicompact scheme.

8. **Changing the affine base chart.** Refine the inverse images of
   the base opens on T and compare presentations over the common
   smaller affine charts. The same uniqueness supplies base-chart
   compatibility. The phrase 'locally on X and S' in the statement
   is essential and correctly present.

9. **No variables or the empty scheme.** For a quotient A=R/K the
   construction reduces to P=R and still works. For A=0 all
   infinitesimal tests are empty; the formulas yield the trivial
   equivalence and introduce no exceptional nonzero module.

10. **Finite presentation of arbitrary values.** This is asserted
    only with a locally Noetherian base. Then P/K^e is Noetherian,
    so a finite value there is finitely presented. Its ordinary
    base change to B is finitely presented over B even if B is
    non-Noetherian. The chapter does not incorrectly replace
    'finitely presented' by 'coherent' on those arbitrary tests.

## Cofiltered reformulation, if desired

One may instead consider the category of receiving finitely presented
small tests with a fixed arrow from the arbitrary test. It is nonempty
by the polynomial construction. The diagonal graph neighborhood of
a product supplies a common receiving refinement. Parallel maps are
equalized by a closed equalizer: the target ambient algebra has
finitely many generators, so the equalizer ideal is finitely generated
and the quotient of the source ambient finitely presented algebra
is still finitely presented. Its reduced subscheme contains X and
its nilpotence is inherited. The equalizer maps to the SOURCE of
the parallel pair; it equalizes by precomposition. This category
is therefore cofiltered. The chapter's direct lift construction
already proves the needed conclusion and need not add this paragraph.

## Conclusion

The lemma handles both site sizes and arbitrary classical tests with
exactly the advertised lfp hypothesis and arbitrary quasi-coherent
coefficients. No hidden smoothness, flatness of X/S, Noetherianity of
S, finite generation of a test ideal, or coefficient finiteness is
needed for the equivalence. The last finite-presentation assertion
uses Noetherianity in precisely the place stated. No amendment to
the chapter's proof is required by this edge-case audit.
