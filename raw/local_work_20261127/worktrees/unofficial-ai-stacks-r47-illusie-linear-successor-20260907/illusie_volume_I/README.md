# Illusie Volume I: Stacks-style integration

Independently written statements and proofs from Luc Illusie,
*Complexe cotangent et deformations I*, Lecture Notes in Mathematics 239,
integrated into this maintained, unofficial Stacks-derived repository.
This is written mathematics, not proof-assistant formalization or an official
Stacks Project contribution.

The intended scope is all substantive mathematics of Volume I. The historical
local map covers printed pp.1-16, I.1.1-I.1.4: 197 source anchors, 30 decisions,
and 48 French/English witness files. The cumulative source-order ledger has
since continued through Corollary I.3.2.1.10, printed p.67. Inventory coverage
is not mathematical completion. The normal/degenerate comparison diagram on p.11 is
resolved by the normalized quotient/Moore-projection lemma recorded as
`I-1.3-006`; Proposition 2.1.2.1 is now supplied by the bounded homotopy-sheaf
fragment; the Whitehead theorem and its local finite-type reduction are now
supplied by the bounded free-abelian fragment; and the simplicial-topos and
finite-internal-Hom base-change results are supplied by the bounded
simplicial-topos fragment; the general homotopy-category localization is
supplied by the bounded homotopy-localization fragment; and the adjacent
mapping-cylinder factorization is supplied by its own bounded fragment. The
left-fractions fragment supplies the simplicial gluing lemma and proves that
stalkwise equivalences of simplicial sheaves admit a left calculus of
fractions when the topos has enough points. The local-lifting and
local-fibration fragments then supply Illusie's finite strict-anodyne
calculus, local Kan fibrations and their stability, and the sheaf-level
Kan replacement by `Ex^infinity`. Later
Volume I material remains to be processed.

## Mathematics

[`relative-homotopy.tex`](relative-homotopy.tex) develops relative simplicial
homotopies and strongly cartesian base change, signed multicomplex totals,
explicit shuffle and Alexander--Whitney maps with natural homotopies, and
iterated Dold--Kan normalization. The two unnormalized composites are homotopic
to identity, not generally equal to identity. The homotopies have recursive
finite simplex-operator formulas and an acyclic-model proof.

[`localization.tex`](localization.tex) proves general categorical localization
and the essentially constant pro-object derived-functor construction without
triangulated assumptions. It also proves localized Dold--Kan with the fixed
nonpositive degree bound, including both calculi of fractions on the bounded
homotopy category. Neither result assumes enough injectives or projectives.

[`homotopy-sheaves.tex`](homotopy-sheaves.tex) defines homotopy sheaves of a
pointed simplicial sheaf and proves that they commute with filtered colimits,
inverse images of topoi, and hence passage to a point. The proof records the
finite-limit/colimit and filtered-colimit operations in the standard
`Ex^infinity` construction; it does not add the unrelated geometric-realization
review from I.2.1.1.

[`whitehead-free-abelian.tex`](whitehead-free-abelian.tex) defines
$n$-equivalences and proves that the levelwise free abelian object preserves
them in degrees at least two when the topos has enough points or the original
map is additive. Its proof includes the pointwise relative-Hurewicz argument,
local filtered colimits, finite-type approximation with the two explicit
extension operations, and the varying-ring free-module colimit formula.

[`simplicial-topos.tex`](simplicial-topos.tex) proves that simplicial sheaves
form a topos, gives their internal-Hom degree formula, extends a geometric
morphism degreewise, and proves that inverse image commutes with internal Hom
when the first argument is locally a constant finite simplicial set.

[`homotopy-localization.tex`](homotopy-localization.tex) proves that for any
category with finite coproducts, its simplicial homotopy category is the
localization of its simplicial-object category at homotopy equivalences, and
that any larger localization can consequently be performed in two stages.

[`mapping-cylinder.tex`](mapping-cylinder.tex) proves that every map of
simplicial objects of a topos factors as a monomorphism followed by a homotopy
equivalence, using the ordinary mapping-cylinder pushout.

[`left-fractions.tex`](left-fractions.tex) proves the gluing and pushout-product
properties of monomorphic weak equivalences of simplicial sets and uses points,
mapping cylinders, and a composite-homotopy pushout to verify the two left Ore
axioms for simplicial sheaves.

[`local-lifting.tex`](local-lifting.tex) records Illusie's finite weak-saturation
convention, proves the strict-anodyne pushout-product result for finite targets,
defines local lifting for simplicial objects of a topos, and proves that local
lifting against a family of monomorphisms is unchanged by finite weak
saturation.

[`local-fibrations.tex`](local-fibrations.tex) defines local Kan fibrations,
proves their stability under the operations in I.2.3.8 and their detection at
enough points, and constructs the monomorphic local fibrant replacement
`X -> Ex^infinity(X)` with unchanged homotopy sheaves.

[`simplicial-group-fibrations.tex`](simplicial-group-fibrations.tex) proves
the relative Moore criterion for local Kan fibrations of simplicial group
objects, characterizes fibrant quasi-isomorphisms by a degreewise epimorphism
with homotopically trivial kernel, and proves pullback stability for group
objects and, at enough points, for arbitrary simplicial sheaves.

[`internal-hom-fibrations.tex`](internal-hom-fibrations.tex) proves that the
relative internal-Hom map induced by a finite simplicial-set inclusion and a
local Kan fibration is again a local Kan fibration, together with the two
mapping-object and restriction-map specializations.

[`mapping-path-factorization.tex`](mapping-path-factorization.tex) gives the
dual mapping-path factorization of every map between locally Kan simplicial
sheaves as a homotopy equivalence followed by a local Kan fibration.

[`right-fractions-kan.tex`](right-fractions-kan.tex) proves a right calculus
of fractions for quasi-isomorphisms among locally Kan simplicial sheaves and
identifies its localization with the full simplicial derived category.

[`relative-variants.tex`](relative-variants.tex) develops the corresponding
homotopy localization, left and right fraction calculi, finite relative
mapping objects, mapping-cylinder and mapping-path factorizations, functorial
fibrant replacement, and derived-category equivalence over a fixed simplicial
base.

[`simplicial-rings-modules.tex`](simplicial-rings-modules.tex) defines rings,
modules, and algebras in the simplicial-sheaf topos and proves the internal
tensor--hom formula, its degreewise description, the free-module mapping-object
adjunctions, and the inherited algebra structures used from I.3 onward.

[`simplicial-module-homotopy.tex`](simplicial-module-homotopy.tex) constructs
the fibred and cofibred category of modules and algebras over a variable
simplicial ring, identifies module homotopy classes with components of the
global simplicial mapping group, and proves the module, algebra, and relative
algebra homotopy categories are the corresponding localizations.

[`simplicial-shuffle-algebra.tex`](simplicial-shuffle-algebra.tex) constructs
the strictly commutative shuffle differential graded algebra of a simplicial
commutative ring, its canonical divided powers, the induced homology algebra,
the associated differential graded module, and the normal subalgebra and
submodule.

[`simplicial-module-hom-complex.tex`](simplicial-module-hom-complex.tex)
constructs the evaluation comparison from the associated complex of the
simplicial internal module Hom to the truncated chain Hom complex, proves it
is a natural chain homotopy equivalence, and records the corresponding global
mapping-complex comparison.

[`simplicial-module-mapping-cylinder.tex`](simplicial-module-mapping-cylinder.tex)
constructs the A-linear mapping cylinder and factors every simplicial
A-module map as a monomorphism followed by an A-linear homotopy equivalence.

[`simplicial-module-fibrations.tex`](simplicial-module-fibrations.tex)
characterizes fibrations of simplicial modules by positive-degree Moore
epimorphisms and by their constant cokernel, and gives the corresponding
mapping-path factorization for modules, algebras, and fibrant algebras over a
fixed base.

[`simplicial-module-fractions.tex`](simplicial-module-fractions.tex) proves
additive pushout and pullback stability for the relevant quasi-isomorphisms and
deduces the bilateral module fraction calculus, the algebra right fraction
calculus, and the fibrant relative-algebra localization equivalence without an
enough-points hypothesis.

[`simplicial-module-suspension.tex`](simplicial-module-suspension.tex)
constructs the reduced interval and circle modules, the cone, suspension,
path, and loop functors, their exact sequences and adjunctions, and the
comparison diagrams proving the suspension unit and connected loop counit are
quasi-isomorphisms.

All twenty-three fragments are composed into [`simplicial.tex`](../simplicial.tex).
[`map.json`](map.json) distinguishes exact existing coverage, new proofs, and
unresolved comparisons. No permanent Stacks tags are assigned to new labels.

## Corrections and evidence

[`corrections-20260908.md`](corrections-20260908.md) documents corrections to
earlier versions of this integration and an omitted source-inventory span.
Historical receipts remain unchanged; successful compilation did not establish
those earlier mathematical claims.

The printed p.5 postcomposition carrier `hg` is corrected to `hf` in the
maintained corrected-French and English LaTeX. The diplomatic transcription and
primary PDF remain unchanged. [`erratum-p005.json`](erratum-p005.json) records
the exact locus, proof, and before/after witness identities.

Primary authority: DOI `10.1007/BFb0059052`, 14,349,904 bytes, SHA-256
`1855B49FE461B13B1CBAEE1341C8FC3E3E0CDDC034C54ABEC1165AF061B90A56`.
Printed page N corresponds to physical PDF page N+18 in this authority.
The maintained edition has its own
[GitHub lineage](https://github.com/KokunoYumeto/illusie-cotangent-complex-editions).
The existing `illusie_r1` and `illusie_r2` additions concern Volume II and do
not count toward Volume I completion.

## Validation and continuation

The source verifier checks identities, complete anchor inventory, exact tag
labels, and composition isolation. It reports pending mathematical decisions
separately. The regression tests check composition isolation and the free-model
shuffle/AW identities and homotopies through degree four; the written proofs,
not finite tests, establish the general assertions.

The targeted chapter build uses a single machine-wide TeX mutex and fixed-point
passes. This sparse build has 67 unchanged external AUX references outside the
addition, and is not a full-book build. New strict diagnostics must be zero.
The current build and visual-inspection receipt records its precise scope.

Next: continue at I.3.2, beginning on printed p.63.
GitHub preserves coherent increments; the established Zenodo lineage receives
substantial cumulative milestones. Public access is preserved throughout.
