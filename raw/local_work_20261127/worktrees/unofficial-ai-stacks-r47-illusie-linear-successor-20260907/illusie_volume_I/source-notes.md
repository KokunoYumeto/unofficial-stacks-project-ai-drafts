# Source notes for I.1.1

## I.1.1.6, printed p.5: postcomposition carrier

The primary authority has an `f`-homotopy between arrows over
`f:S -> T` and a postcomposing arrow over `h:T -> T'`, then calls the composite
an `hg`-homotopy. The earlier `g` has domain `S'` and codomain `S`, so `hg`
is not the base map of this composite. Functoriality gives `hf:S -> T'`.

This reading was checked directly on physical PDF p.23, against the authority
SHA-256 recorded in `README.md`. The corrected French and English witnesses
also retain `hg`; they do not provide independent support for that carrier.
The draft uses `hf` and explains the composition in its proof. No source
witness was changed at that historical checkpoint and no external
source-correction report was submitted. On 2026-09-08, the maintained
corrected-French and English LaTeX were corrected to `hf`; the diplomatic
witness remains unchanged. See `erratum-p005.json` for exact old/new hashes.

## I.1.1.6: a common pullback object

The two arrows being compared have the same base map `f`. Their lifted
homotopy is therefore written into one chosen object `f^*Y`. Using two
unidentified choices as the two codomains would not define a homotopy between
parallel arrows. Different choices are related by their unique compatible
isomorphism, and this comparison is included in the proof.

## I.1.1.6: strong cartesianness and coherence

Naturality of the lifted homotopy compares arrows over the structure maps of
the simplicial base, not only arrows in one fibre. The draft explicitly uses
strongly cartesian morphisms in the terminology of Stacks Tag 02XK.
Base change is a pseudofunctor with canonical comparison isomorphisms; strict
equality of successive pullbacks is not assumed.

## I.1.2 source and coverage notes

The primary scan at printed pp.6-8 was checked against the diplomatic,
corrected-French and English witnesses. The source uses commuting differentials
in an $n$-complex, the prefix-sign total differential, and finite-degree sums
for the multisimplicial chain construction. The signed total definition in the
new dossier therefore qualifies existence of the required coproducts; it does
not silently assume infinite coproducts in an arbitrary additive category.

The maintained repository's Tags 012Y, 012Z, 08BI, 0194, 0195, 018Z, 019H,
019I, 08QC and 08QD were checked. Tag 08QC gives a derived-category
Eilenberg-Zilber comparison under cosimplicial-resolution hypotheses, not the
chain-level shuffle and Alexander--Whitney maps, their natural homotopy, or
the strict trisimplicial coherence asserted by Illusie. Those items are the
new local theorem and definition in `relative-homotopy.tex`. The revised proof
specifies ordinal maps explicitly to avoid indexing ambiguity and preserves
front/back face order. Both unnormalized composites are homotopic to identity,
not strictly equal; see `corrections-20260908.md`.

## I.1.3 source and coverage notes

The primary scan and corrected French/English witnesses for printed pp.8-11
(physical pp.26-29) were checked before integration. The normal-complex and
homotopy statements are already represented by Tags 0194, 0195, 019C, 019S,
and 01A4, while Tag 019G supplies the one-variable Dold-Kan equivalence.
The source's genuinely n-variable assertion is not supplied by those tags:
the new local theorem records iterated normalization in each simplicial
variable, canonical comparison of successive orders, and signed-total
compatibility. This is a constructive Stacks-style gap fill, not a silent
repair of the source. No transcription witness was altered.

### I.1.3.5, printed p.11: raw versus normalized Alexander--Whitney

The printed diagram says that both unnormalized Eilenberg--Zilber arrows
restrict to the Moore normal subcomplexes. The raw Alexander--Whitney arrow
does not do so in general. For the free bisimplicial abelian group
`Z[Hom([a],[0]) x Hom([b],[1])]`, the degree-one element
`[(0,0);(0,0)] - [(0,0);(0,1)]` is killed by the positive diagonal face, but
the positive horizontal face of the `(1,0)` Alexander--Whitney component is
`[(0);(0)] - [(0);(1)]`, which is nonzero.

The correct normalized assertion is obtained on the quotient by degenerate
subcomplexes. Under the Moore splitting, shuffle restricts without change,
whereas Alexander--Whitney is followed by the horizontal and vertical Moore
projections. The resulting maps are natural chain-homotopy inverses. This is
proved in `lemma-illusie-I-normalized-eilenberg-zilber`; the diplomatic source
continues to preserve the printed claim.

## I.2.1.1--I.2.1.2, printed pp.20--24

I.2.1.1 is explicitly a review of standard simplicial-set homotopy theory.
The frozen target already contains simplicial homotopies, Kan fibrations, the
Kan property for simplicial groups, and normalized complexes, but not a
standalone theory of general homotopy groups, geometric realization,
barycentric subdivision, or `Ex^infinity`. Reproducing that whole review was
therefore recorded as non-worthwhile background rather than a new
Illusie-specific chapter.

The exact sheaf-level consequence in Proposition 2.1.2.1 is worthwhile and is
proved in `homotopy-sheaves.tex`. The proof uses only the standard operational
description: each degree of `Ex` is a finite limit because the subdivided
simplex is finite; `Ex^infinity` adds a filtered colimit; and the Kan
cycle/homotopy quotient adds finite limits and a coequalizer. Filtered colimits
of sets commute with finite limits, while an inverse-image functor of topoi
preserves all colimits and finite limits.

The diplomatic p.21 carrier has `0 <= i <= n` in the witness condition for
the relation defining homotopy classes; the corrected French and English use
the mathematically required `0 <= i < n`. The p.23 and p.24 corrections are
typographical only (`distingué de Ker` and removal of an extra parenthesis).
The coverage ledger binds all three lane identities and records these source
truth distinctions.

## I.2.2.1--I.2.2.10, printed pp.25--38

The target had the normalized-complex/Dold--Kan and free-abelian-sheaf
ingredients, but no theorem asserting that the free abelian object preserves
an $n$-equivalence. The new `whitehead-free-abelian.tex` supplies the missing
statement in both cases used by Illusie: detection at enough points and a
local finite-type reduction for a morphism of simplicial abelian sheaves.

The point case is the relative Hurewicz theorem applied to the mapping-cylinder
pair. In the additive case, normalization turns the assertion into a bounded
cohomological approximation problem. The proof records both finite-free
extension operations from 2.2.7 and 2.2.8 explicitly: one kills the kernel in
the next cohomological degree without changing its image, and the other makes
the current cohomology map surjective while preserving injectivity in the next
degree. Alternating them proves the cofinal $n$-quasi-isomorphic subsystem of
2.2.9. The varying-ring finite-support argument of 2.2.10 is retained as its
own lemma rather than weakened to the constant-$\mathbf{Z}$ case needed by the
main theorem.

The unmatched-parenthesis repairs on printed p.25, `ci-dessous` to
`ci-dessus` on p.27, and the grammatical repairs on pp.33 and 36 do not change
the mathematical assertions. Remark 2.2.4 is explicitly a historical
conjecture that the theorem's two sufficient hypotheses are unnecessary; it
is recorded as context, not promoted to a theorem or asserted as resolved.

## I.2.3.1, printed pp.38--42

The target already contains the definition and expected degree formula for an
internal Hom of simplicial objects (Tag 017G), the construction of Hom from a
finite simplicial set (Tag 017L), and cartesian closedness for sheaves on a
site (Tag 0BWQ). It did not identify simplicial sheaves with sheaves on a
product site, so those ingredients did not by themselves prove that arbitrary
internal Homs of simplicial sheaves exist. Nor did it record the geometric
morphism induced degreewise or the finite-presentation criterion for inverse
image to preserve internal Hom.

The new `simplicial-topos.tex` fills exactly those residuals. It presents
`Simp(Sh(C))` as sheaves on `C x Delta` for the degreewise topology and uses
Tag 017F for the evaluation formula. The base-change proof constructs the
canonical comparison from evaluation, reduces a constant finite first
argument to the finite-limit construction of Tag 017L, and descends the result
from slice topoi when the first argument is only locally constant. The arrow
category and relative/slice Hom formulas (2.3.1.9--2.3.1.13) remain routine
fiber-product and exponential-law consequences of cartesian closedness; the
right-adjoint limit and algebraic-structure observation is already the general
adjoint fact of Tag 0038. They are classified in the source ledger rather than
repeated as new stand-alone Stacks lemmas.

The p.39 `Quant` carrier is corrected to `Quand`. The diplomatic p.41 witness
has three further printed defects corrected in the maintained French and
English lanes: `Par exemples`, a morphism written `T' -> T'` rather than
`T' -> T`, and a duplicated equation number `(2.3.1.13)` repaired to
`(2.3.1.14)`. These repairs affect grammar, well-typedness, and numbering but
not the intended theorem. The p.42 `d_1 s_1` defect belongs to the following
subsection I.2.3.2 and is not part of this batch.

## I.2.3.2, printed pp.42--43

The endpoint contractions of `Delta[1]`, the cylinder definition of
simplicial homotopy, the finite-chain definition of the generated homotopy
relation, and the cylinder/path adjunction are already present in Tags `08Q3`,
`019O`, `019K`, `017I`, and `017L`.  Taking connected components of the
mapping simplicial set is exactly the quotient by that generated relation.
Applying the same constructions in the slice over a simplicial base gives the
relative formulas.  This section therefore has no nonduplicate residual to
implement.

The diplomatic p.42 formula reads `d_0s_0=d_1s_1=Id`, although only the
single constant-path map `s_0` has been defined.  Both simplicial identities
must use it.  The corrected French and English witnesses accordingly read
`d_0s_0=d_1s_0=Id`; the coverage ledger records that source-truth repair.

## I.2.3.3, printed pp.43--44

The target defined the simplicial homotopy category and homotopy equivalences,
and its later localized Dold--Kan proof included the analogous additive
argument.  It did not state the general theorem that the homotopy category of
simplicial objects in any category with finite coproducts is the localization
at homotopy equivalences.  The new `homotopy-localization.tex` supplies that
generality.

The proof uses only the standard cylinder.  A functor inverting homotopy
equivalences inverts the projection `U x Delta[1] -> U`; because both endpoint
inclusions split that projection, their images are its same inverse.  The
functor therefore identifies the endpoints of every elementary homotopy and
factors uniquely through the homotopy quotient.  Conversely, the quotient
inverts every homotopy equivalence.  Surjectivity of the quotient on morphism
sets gives the corresponding uniqueness for natural transformations and hence
the full localization universal property.

## I.2.3.4, printed p.44

The frozen target has the two endpoint contractions of the simplicial
cylinder (Tag `019O`) but no mapping-cylinder factorization theorem.  The new
`mapping-cylinder.tex` forms
`M(f)=(X x Delta[1]) amalgam_X Y`, attached along one endpoint.  In each
degree this replaces the attached endpoint summand of the cylinder by `Y_n`;
the opposite endpoint remains a coproduct summand and therefore gives a
monomorphism `X -> M(f)`.

The cylinder contraction fixing the attached endpoint pushes out to a
homotopy from the identity of `M(f)` to the composite of the canonical
retraction `M(f) -> Y` with its section `Y -> M(f)`.  Thus the retraction is a
homotopy equivalence and the original map factors as the claimed
monomorphism followed by that equivalence.  This is a genuine missing theorem,
not a new model-category structure or a claim about weak equivalences.

## I.2.3.5, printed p.44

The simplicial derived category is, by definition, the localization of
simplicial sheaves at maps inducing isomorphisms on all homotopy sheaves.  The
general localization construction is already present, so repeating this name
as a new definition in the target would add no mathematics.

The accompanying remark does have a useful formal content: because homotopy
equivalences are quasi-isomorphisms, one may first localize at homotopy
equivalences and then localize the resulting homotopy category at the images
of quasi-isomorphisms.  The new
`corollary-illusie-I-localization-in-stages` records the general statement for
any class `W` containing the homotopy equivalences.  Its proof compares the
two functor-category universal properties, including natural transformations.

## I.2.3.6, printed pp.45--46

The six source witnesses are hash-bound as follows: diplomatic French p.45
`63746897EDB3CF145B7FA5CEE2BBB5E382019B338723A3734554BE1B0E76D830`,
corrected French p.45
`B4A741A2A87B97E09A49675C72677F44D023829AA68DA5E9EE8CDA08EDD4F213`,
English p.45
`2B8AE33A2E7C61C6B48EBDB13A442B4797CB98D4B92009B4C0273038910E7034`,
diplomatic French p.46
`EF400F5B88D134663E29B43A5A27D026BC58B93431E005EE0905B87DB4B5509F`,
corrected French p.46
`FB0EDD73DCBD1BCDB68C499D781AA9D432593F15D5F2A4AC37FDEBBC3C86160B`,
and English p.46
`40A60280FA9CBA13FF8A149895D66EE58C0313E79FAFC8995047A6D6D5376E2D`.

The frozen target defines left multiplicative systems (Tag `04VC`),
simplicial homotopy (Tag `019N`), points (Tag `00YK`), simplicial pushouts
(Tag `016W`), and Kan/trivial Kan fibrations (Tags `08NU` and `08NL`). It
does not contain the weak-equivalence gluing theorem or the left-fraction
theorem for simplicial sheaves. Its bilateral calculus for quasi-isomorphisms
of bounded complexes is an abelian Dold--Kan result and does not cover this
nonadditive assertion. Theorem I.2.3.6 is therefore a genuine gap.

The new `left-fractions.tex` first proves the two simplicial-set facts used by
Illusie: a pushout of a monomorphic weak equivalence is a weak equivalence,
and its pushout product with any monomorphism is again a monomorphic weak
equivalence. The proof identifies such maps with the saturated class generated
by horns, using the small-object factorization, relative homotopy lifting, the
skeletal filtration, and the prism filtration.

For the first Ore square, a mapping cylinder replaces the denominator by a
monomorphism and a pushout gives the new denominator. For cancellation, a
finite chain of homotopies is represented on a finite simplicial interval;
the endpoint pushout product gives the new denominator. In both cases the
claim is checked at the conservative family of points. The source footnote
suggests that enough points may be unnecessary, but supplies no proof. The
formalization therefore preserves the hypothesis and makes no theorem from
that conjectural comment.

## I.2.3.7, printed pp.46--48

The nine source witnesses are hash-bound as follows: diplomatic French pp.46,
47, and 48 have SHA-256
`EF400F5B88D134663E29B43A5A27D026BC58B93431E005EE0905B87DB4B5509F`,
`E3B25C3A0BB2E83B53FC0D62E835370E54DC396BE42B95D402A180AD41BBD31E`,
and `8A71905F64BEEEF164A5832915AF7DF4833BD2A3AF689550EC6BCC483A1966BD`;
corrected French pp.46, 47, and 48 have SHA-256
`FB0EDD73DCBD1BCDB68C499D781AA9D432593F15D5F2A4AC37FDEBBC3C86160B`,
`71EDB2F4207BBDC9FF5756E2685149F60915A6F2106B000EFB617296A45C0FBA`,
and `7D6745B32B53F58A7F37A5157DE2FF42EBC27B9B55A968DB338EE8A2E6DB3218`;
English pp.46, 47, and 48 have SHA-256
`40A60280FA9CBA13FF8A149895D66EE58C0313E79FAFC8995047A6D6D5376E2D`,
`7790E37A51DEBA95D900CBB92D93B0B188D3B797A6A10733CE474002CA6B9924`,
and `68441A1485A6F375397BB45D45179D39312771AA58BD874EC13FF99C6FD1B82F`.
The I.2.3.7 boundary ends at anchor
`illusie:I:ch1:s2:3:7:3:p171`; I.2.3.8 begins immediately afterward on
printed p.48.

The frozen target defines simplicial horns and Kan fibrations (Tag `08NU`),
simplicial pushouts (Tag `016W`), finite simplicial-set constructions (Tag
`017L`), sites (Tag `00VH`), and topoi (Tag `00XA`). It does not define the
finite Gabriel--Zisman weak saturation used here, strict anodyne extensions,
local lifting for simplicial sheaves, or the saturation lemma for that local
lifting property. Those are nonduplicate gaps. The recalled point-topos
equivalence is background for the general comparison developed in the
following subsections; it is recorded in the coverage ledger but not duplicated
as a stand-alone theorem at this point.

Illusie's adjective `weakly saturated` is intentionally finite in this
paragraph: isomorphisms, pushouts, retracts, finite coproducts, and finite
composition. It must not be silently replaced by the modern arbitrary
transfinite convention. The new `local-lifting.tex` preserves that distinction.
For a finite target, a monomorphism has a finite relative skeletal filtration;
the shuffle filtration proves that the pushout product of a horn with each
boundary attachment is a finite composite of horn pushouts. This yields the
strict-anodyne pushout-product assertion.

For a map of simplicial objects of a topos, the class of monomorphisms against
which it lifts locally contains isomorphisms and is closed under pushouts and
retracts. Finite coproducts are handled by a common finite refinement of the
covering families, and finite compositions by two successive local lifts.
Hence this class is finitely weakly saturated, proving that it suffices to test
any chosen generating family.

## I.2.3.8, printed p.48

The three p.48 witnesses are hash-bound as follows: diplomatic French is
`8A71905F64BEEEF164A5832915AF7DF4833BD2A3AF689550EC6BCC483A1966BD`,
corrected French is
`7D6745B32B53F58A7F37A5157DE2FF42EBC27B9B55A968DB338EE8A2E6DB3218`,
and English is
`68441A1485A6F375397BB45D45179D39312771AA58BD874EC13FF99C6FD1B82F`.
The exact range begins at `illusie:I:ch1:s2:3:8` and ends at
`illusie:I:ch1:s2:3:8:p175`; I.2.3.9 begins later on the same printed page.

The target's ordinary simplicial-set Kan definition and stability results
(Tags `08NU`, `08NV`, `08NW`, and `08NY`) do not supply the local lifting
condition for simplicial objects of a topos. The new
`local-fibrations.tex` uses the degree-zero internal lifting object to turn a
local horn-lifting problem into an epimorphism in the topos. This proves base
change, retract, finite-composition and finite-product stability. The finite
internal-Hom comparison from I.2.3.1 proves stability under inverse image of
topoi, while a conservative family of points detects the lifting-object
epimorphisms.

The same fragment supplies the missing `Ex^infinity` construction rather
than merely citing it. Subdivision is finite in every fixed degree, so each
finite `Ex` iterate is a finite-limit construction and therefore preserves
the sheaf condition. Kan's explicit two-step subdivision argument fills every
horn after passage to a later iterate. Relative simplicial approximation
shows that the last-vertex unit is a weak equivalence, and its degreewise
surjectivity makes the adjoint unit monic. Filtered exactness and
sheafification then give a locally Kan simplicial sheaf together with a
monomorphic map from the original object inducing isomorphisms on every
homotopy sheaf.

The three source-bound units are therefore classified as follows: the local
Kan definition is a genuine gap; the local stability, inverse-image, and
enough-points package is a partial residual over the ordinary Kan results;
and the finite-iterate/sheaf-level `Ex^infinity` replacement is a genuine
gap. The standard simplicial-set `Ex^infinity` background previously recorded
at I.2.1.1 is implemented here because it is an essential dependency of the
new sheaf-level theorem rather than a stand-alone repetition.

## I.2.3.9, printed pp.48--49

The six source witnesses are hash-bound as follows: diplomatic French pp.48
and 49 have SHA-256
`8A71905F64BEEEF164A5832915AF7DF4833BD2A3AF689550EC6BCC483A1966BD`
and
`520E6495392FEF53FC40B24F0C8CA3AFB57875B037952426ADD97B5DDA0D96D8`;
corrected French pp.48 and 49 have SHA-256
`7D6745B32B53F58A7F37A5157DE2FF42EBC27B9B55A968DB338EE8A2E6DB3218`
and
`1C43DA895C0840ECAD26FD8A737DC175022F6C2AEF1ABA0DD6F2711E2CEAD03B`;
English pp.48 and 49 have SHA-256
`68441A1485A6F375397BB45D45179D39312771AA58BD874EC13FF99C6FD1B82F`
and
`B33B3EFA25A1150B40EAB413C1CFD9F0D03BE78D828DC8EA2F5BF49C5138AE53`.
The exact range begins at `illusie:I:ch1:s2:3:9` and ends at
`illusie:I:ch1:s2:3:9:p178`; Proposition I.2.3.10 begins immediately
afterward on printed p.49.

The frozen target proves that every ordinary simplicial group is Kan (Tag
`08NZ`), that a termwise-surjective map of simplicial abelian groups is a Kan
fibration, and that trivial Kan fibrations are stable under base change (Tag
`08NN`). It does not contain the relative nonabelian Moore criterion, its
internal-topos form, or the acyclic-kernel criterion for fibrant
quasi-isomorphisms. The first unit is therefore a partial residual over the
ordinary Kan and abelian special cases; the acyclic-kernel criterion is a
genuine gap; and the pullback theorem is a partial residual over ordinary
trivial-Kan base change.

The proof follows the algebraic content of Quillen, *Homotopical Algebra*,
II, Section 3, Propositions 1--2, as cited by Illusie, but is written
internally for group objects in a topos. Finite Moore decomposition detects
degreewise epimorphisms. A zeroth-horn lift detects epimorphisms on positive
Moore objects, and the component exact sequence handles degree zero. A
degreewise epimorphism is locally Kan because the discrepancy of a locally
lifted simplex is a horn in the simplicial kernel, which the Moore formula
fills.

For a degreewise epimorphism, the short exact sequence of Moore group objects
gives the usual long exact homotopy sequence. This identifies fibrant
quasi-isomorphisms with degreewise epimorphisms having homotopically trivial
kernel. Pullback preserves both the epimorphism and the kernel, proving the
group-object result over an arbitrary topos. For arbitrary simplicial
sheaves, the formalization proves only Illusie's stated enough-points case:
at each point a weak-equivalence Kan fibration is a trivial Kan fibration,
whose pullback is again trivial. Illusie's explicitly unresolved general
case is recorded but is not promoted to a theorem.

## I.2.3.10, printed p.49

The three p.49 witnesses are hash-bound as follows: diplomatic French is
4,100 bytes / SHA-256
`520E6495392FEF53FC40B24F0C8CA3AFB57875B037952426ADD97B5DDA0D96D8`;
corrected French is 4,101 bytes / SHA-256
`1C43DA895C0840ECAD26FD8A737DC175022F6C2AEF1ABA0DD6F2711E2CEAD03B`;
English is 4,008 bytes / SHA-256
`B33B3EFA25A1150B40EAB413C1CFD9F0D03BE78D828DC8EA2F5BF49C5138AE53`.
The exact range begins at `illusie:I:ch1:s2:3:10:prop` and ends at
`illusie:I:ch1:s2:3:10:2:d238`; Proposition I.2.3.11 begins on printed
p.50.

The source contributes three theorem units: Proposition I.2.3.10 and
Corollaries I.2.3.10.1--2. The frozen target has finite simplicial mapping
objects (Tag `017L`) and ordinary Kan fibrations (Tag `08NU`), but no local
mapping-object fibration theorem for simplicial objects of a topos. All three
units are therefore genuine gaps. One general relative internal-Hom
proposition closes the mathematical gap; the two explicit corollaries record
the source's useful specializations rather than requiring readers to
reconstruct them.

The proof transposes a horn-lifting square for
`Hom(X,E) -> Hom(Y,E) x_{Hom(Y,F)} Hom(X,F)` across the internal-Hom
adjunction. The resulting left map is the pushout product of the horn with
`Y -> X`. Because `X` is finite, the strict-anodyne pushout-product lemma
from I.2.3.7 makes this map strict anodyne. A local Kan fibration lifts
locally against it by finite weak saturation. Taking `Y` empty gives the
mapping-object preservation result; taking `F` terminal gives the restriction
map for a locally Kan object.

## I.2.3.11, printed pp.50--51

The six page witnesses are hash-bound as follows. On printed p.50 the
diplomatic French is 4,003 bytes / SHA-256
`694A9B65EDF860EDFA6B2A896A3B4BF3BCBDDC45CABF2A0A5D4648ABC3E2F3FB`,
the corrected French is 3,999 bytes / SHA-256
`907D5BDC9A28AC621703EBF8A3D2002FF7F8DB6D8C62C129D21A96511E28B56C`,
and the English is 3,970 bytes / SHA-256
`6AC590F4BF41A9F07F3E59C9006FC93F1EDEFCE50ED7FFBF409B76F5D2763E02`.
On printed p.51 the diplomatic French is 4,229 bytes / SHA-256
`B7283EF36ED930F7866BE76CD90513EAE63E0B20ACF282AEACE3B53059088752`,
the corrected French is 4,222 bytes / SHA-256
`81CBF6E2BEFCDB86641827337FBD55D015D42D9A32C560872D0E3F29B0F11E66`,
and the English is 4,144 bytes / SHA-256
`4DA924D717460633C6AABC84289FCE86EF0600333B545DB4892E7109A1A3CABD`.
The exact range begins at `illusie:I:ch1:s2:3:11:prop` and ends at
`illusie:I:ch1:s2:3:11:d253`; Theorem I.2.3.12 then begins on printed p.51.

Proposition I.2.3.11 is one theorem unit and a genuine gap. The frozen target
has the cylinder factorization of I.2.3.4, ordinary path-object machinery,
and the I.2.3.10 endpoint-restriction fibration, but it does not state the
dual mapping-path factorization for locally Kan simplicial sheaves.

For `f:E -> F`, the formalization takes
`P_f = E x_{F,ev_0} Hom(Delta[1],F)`. Constant paths give
`i:E -> P_f`, endpoint evaluation gives `p:P_f -> F`, and `p i=f`. The
minimum map on `Delta[1] x Delta[1]` contracts a path to its initial vertex
while keeping that vertex fixed, so the projection `P_f -> E` is a homotopy
inverse to `i`. The map `(q,p):P_f -> E x F` is the base change of the
endpoint-restriction fibration `Hom(Delta[1],F) -> F x F`; composing it with
the locally Kan projection `E x F -> F` proves that `p` is a local Kan
fibration.

## I.2.3.12 and I.2.3.12.1, printed pp.51--53

The nine page witnesses are hash-bound as follows. On printed p.51 the
diplomatic French is 4,229 bytes / SHA-256
`B7283EF36ED930F7866BE76CD90513EAE63E0B20ACF282AEACE3B53059088752`,
the corrected French is 4,222 bytes / SHA-256
`81CBF6E2BEFCDB86641827337FBD55D015D42D9A32C560872D0E3F29B0F11E66`,
and the English is 4,144 bytes / SHA-256
`4DA924D717460633C6AABC84289FCE86EF0600333B545DB4892E7109A1A3CABD`.
On printed p.52 they are 6,020 bytes /
`AD71BD03772FF8BA9F9E5C859717D8F0C8D4216298DC595500E376A886506002`,
6,033 bytes /
`0CB9D228B4A416AFE0B7A89EA6C40B53469EA1E44404C8F20775C305272D6ACC`,
and 5,961 bytes /
`13765615C8BCB336983B95416F7FF927E6B6C9B93417B19AE96CFC5F70F4CCED`.
On printed p.53 they are 5,084 bytes /
`D289BE351ECEE6B261D5A6DF98B62ABA3ADD993233E5A8C0A3E75D4B9BE79E4E`,
5,102 bytes /
`3FBC8304326D334235DB45090BC9E1281EE9A577AC2EB06BC061B40966228CF7`,
and 4,969 bytes /
`1778CBEDDD2FBFD4E1E92839B6AAFE98C8FBF2944311254032EED70EB1C6CEA7`.
The exact range begins at `illusie:I:ch1:s2:3:12:thm` and ends at
`illusie:I:ch1:s2:3:12:d295`; I.2.3.13 begins later on printed p.53.

The source contributes four coverage units. The right calculus of fractions
among locally Kan objects and the equivalence of its localization with the
full simplicial derived category are genuine gaps and are implemented here.
Remark I.2.3.12.1(i) explicitly presents removal of the enough-points
hypothesis as conjectural, so no stronger theorem is asserted. Remark
I.2.3.12.1(ii) cites the later examples I.3.2.1.16 and I.3.2.1.20 for the
failure of the *unlocalized* Kan homotopy category to equal the derived
category; that negative assertion is bound here but its implementation is
deferred to those source witnesses.

For right Ore squares, the proof first replaces a quasi-isomorphism by the
I.2.3.11 mapping-path fibration and then pulls it back, using I.2.3.9 to
preserve the fibrant quasi-isomorphism. For right cancellation, a finite
chain of homotopies is encoded by a finite zigzag interval. The associated
relative mapping-object map is a local Kan fibration by I.2.3.10 and is a
quasi-isomorphism because at every point it is a trivial Kan fibration.
Pulling it back supplies the required quasi-isomorphism and lifted homotopy.
Finally `Ex^infinity`, its natural quasi-isomorphism from the identity, and
finite-product preservation give a quasi-inverse after localization.

## I.2.3.13, printed pp.53--55

The nine page witnesses are hash-bound as follows. On printed p.53 the
diplomatic French is 5,084 bytes / SHA-256
`D289BE351ECEE6B261D5A6DF98B62ABA3ADD993233E5A8C0A3E75D4B9BE79E4E`,
the corrected French is 5,102 bytes /
`3FBC8304326D334235DB45090BC9E1281EE9A577AC2EB06BC061B40966228CF7`,
and the English is 4,969 bytes /
`1778CBEDDD2FBFD4E1E92839B6AAFE98C8FBF2944311254032EED70EB1C6CEA7`.
On p.54 they are 5,265 bytes /
`FB7C1F01A40923E355EFFF1DCB6C1E8D75129A50E97DA09CC096830BF6D89C91`,
5,283 bytes /
`30724E372128D066EF7B9AE6EF11F672A867AE010863808D0774726E6448B50A`,
and 5,228 bytes /
`8405CB0E3CBD257C246AA0FDC65B86AE649E4E0C0AC7843174D24A8A4905012F`.
On p.55 they are 5,069 bytes /
`B94C9238DD8A34AD47907D101D87616FBEF149DD3B7A776A20167A157CC69EF0`,
5,087 bytes /
`3120F15DD4C1ADC590CCBE2D9E46A01ADEA378E30A0515396136E3DF25C7603D`,
and 5,027 bytes /
`CB802D9A37DE258B5E6E516EAD8D8A8B7C7E0816E5AE5263CB473E5321915888`.
The exact range begins at `illusie:I:ch1:s2:3:13:sec` and ends at
`illusie:I:ch1:s2:3:13:d345`; section I.3 begins later on p.55.

The relative definitions and diagram mapping-object formula are composites
of the existing slice, localization, internal-Hom, and fibre-product
infrastructure. The relative homotopy localization leaves a worthwhile
slice-specific residual. Propositions 2.3.13.2, 2.3.13.5, and 2.3.13.6 and
Theorems 2.3.13.3 and 2.3.13.7 are not stated in the frozen target. They are
implemented without promoting either footnote's explicitly conjectural
removal of the enough-points hypothesis.

Colimits in the slice give the relative mapping cylinder and allow the
left-fraction proof to be replayed over `B`. Relative diagram mapping objects
are explicit fibre products of the ordinary internal mapping objects; their
fibration theorem is a base change of I.2.3.10. The path factorization uses
paths in `F` whose image in `B` is constant. A functorial presheaf
small-object factorization followed by sheafification gives every object over
`B` a monomorphic quasi-isomorphism to a fibrant one. These ingredients give
right fractions among fibrant objects and identify their localization with
the full derived category relative to `B`.

## I.3.0--I.3.1.1, printed pp.55--57

The nine page witnesses are hash-bound as follows. On printed p.55 the
diplomatic French is 5,069 bytes / SHA-256
`B94C9238DD8A34AD47907D101D87616FBEF149DD3B7A776A20167A157CC69EF0`,
the corrected French is 5,087 bytes /
`3120F15DD4C1ADC590CCBE2D9E46A01ADEA378E30A0515396136E3DF25C7603D`,
and the English is 5,027 bytes /
`CB802D9A37DE258B5E6E516EAD8D8A8B7C7E0816E5AE5263CB473E5321915888`.
On p.56 they are 5,541 bytes /
`54A88C36EE75ADAEBEFF5683ECF2F03C7AC7D2774E3488D227C9B0D5F886D8FF`,
5,577 bytes /
`6DD9F01BC25AD7747970878D4679BC3E94EDAE8D6854B4B1509FBC02CDF16D79`,
and 5,522 bytes /
`FEBAA87004005FDC349CA8EE8B20D9223B039432F872349A14C27BA716FA963C`.
On p.57 they are 4,771 bytes /
`591DE7929D16220F392C3D5EA060051909AF3B23532A762637B6CABD25CDD898`,
4,740 bytes /
`0E7C568C39FEB3C1CB96598AFCEDB3CEB23042203B5D888BAA211FB90C7BB787`,
and 4,660 bytes /
`7DEED1CFD0CC00F3FE39753C3F6C1A22F6FB7597A1A487DD34DECF4875F56416`.
The exact range begins at `illusie:I:ch1:s3:sec` and ends at
`illusie:I:ch1:s3:1:1:d374`; I.3.1.2 begins later on p.57.

The ring, module, and algebra conventions in I.3.0 are exact existing
coverage. I.3.1.1 contributes five source-bound construction units. The
frozen target separately contains simplicial objects, modules on a ringed
site, internal mapping objects, the tensor--hom adjunction, and free abelian
sheaves, but does not assemble those ingredients for modules over a ring
object in the simplicial-sheaf topos. The new bounded fragment supplies that
worthwhile specialization: it defines simplicial rings and their module and
algebra categories, proves the closed tensor structure and the degree formula
for internal module Hom, proves the free-module and mapping-object
adjunctions, and records the induced absolute and relative algebra structures.

The p.57 diplomatic witness repeats a nested `resp.` phrase in the final
algebra sentence. The corrected French and English remove that dittography;
the mathematical alternatives remain exactly the two intended cases. This is
a typographical repair with no semantic strengthening.

## I.3.1.2, printed pp.57--58

The nine boundary witnesses are hash-bound as follows. On printed p.57 the
diplomatic French is 4,771 bytes / SHA-256
`591DE7929D16220F392C3D5EA060051909AF3B23532A762637B6CABD25CDD898`,
the corrected French is 4,740 bytes /
`0E7C568C39FEB3C1CB96598AFCEDB3CEB23042203B5D888BAA211FB90C7BB787`,
and the English is 4,660 bytes /
`7DEED1CFD0CC00F3FE39753C3F6C1A22F6FB7597A1A487DD34DECF4875F56416`.
On p.58 they are 4,930 bytes /
`24D2C20F09A082C46C9688E8FF3A909EC201AC8031DE86A5902DB45604411F8E`,
4,919 bytes /
`DF40403BA31D4FC1D1B90C13AB68109E0865099A04BCC3D0618B4D4B5C6583E9`,
and 4,817 bytes /
`81D45198F9C07E9E3BA64AF312898ECBC33227A437611BEA167436557FDD8420`.
The p.59 boundary witnesses are 4,044 bytes /
`466521BDF6B724C5AB62F6768BAC7854C4F4A67418F56E64E1D1A414484BD4A1`,
4,062 bytes /
`7762CD3FB9044176A72D4967D6C1F2EDEF8A33F1DE13D18F2B2BBFE155FED0D2`,
and 3,910 bytes /
`982EAA1EBEFD41B362E4B923F5B85CCD01ED580A48FF2E69E3FB7D44323D97F0`.
The exact range begins at `illusie:I:ch1:s3:1:2:para` on p.57 and ends at
`illusie:I:ch1:s3:1:2:d404` on p.58; I.3.1.3 begins at
`illusie:I:ch1:s3:1:3:para` on p.59.

Six theorem-bearing units are distinguished. The frozen target has the
general theory of fibred categories (Tag `02XM`), restriction/extension of
scalars (Tag `03CZ`), simplicial homotopy and homotopy equivalence (Tags
`019K` and `019N`), simplicial mapping objects (Tag `017G`), module
tensor--Hom (Tag `03EO`), and simplicial groups being Kan (Tag `08NZ`). It
does not assemble these ingredients for modules or algebras over a variable
simplicial ring. The variable-ring bifibration, module path/cylinder formula,
mapping-component formula, and the three localization statements are
therefore worthwhile partial residuals rather than duplicate results.

The new fragment makes the source's formula (3.1.2.1) type-explicit. The
hom-set is the component group of the **global** simplicial abelian mapping
group
`Gamma(T, SheafHom_A(E,F))`. This avoids confusing global homotopy classes
with global sections of an internal component sheaf, which need not agree in
an arbitrary topos. Because the mapping group is simplicial abelian, a single
edge relation is already an equivalence relation and its component set is an
abelian group.

For modules, the interval cylinder and its contraction prove the localization
universal property. For algebras, the constant-path map into
`SheafHom(Delta[1],Q)` is a homotopy equivalence; precomposition by the
minimum map on the square contracts it. The same contraction preserves paths
constant over `B`, so the argument proves the relative localization for
`A-Alg/B` without an additional hypothesis.

## I.3.1.3, printed p.59

The diplomatic French witness is 4,044 bytes / SHA-256
`466521BDF6B724C5AB62F6768BAC7854C4F4A67418F56E64E1D1A414484BD4A1`;
the corrected French is 4,062 bytes /
`7762CD3FB9044176A72D4967D6C1F2EDEF8A33F1DE13D18F2B2BBFE155FED0D2`;
and the English is 3,910 bytes /
`982EAA1EBEFD41B362E4B923F5B85CCD01ED580A48FF2E69E3FB7D44323D97F0`.
The exact range is `illusie:I:ch1:s3:1:3:para` through
`illusie:I:ch1:s3:1:3:d417`. The same-page boundary is
`illusie:I:ch1:s3:1:4:para`. The diplomatic singular `puissance divisées`
is corrected to the grammatical `puissances divisées`; this is a mechanical
repair with no mathematical change.

Five theorem-bearing units are distinguished: the shuffle differential
graded algebra and its strict graded commutativity; its canonical compatible
divided powers; the functorial graded algebra on homotopy groups; the shuffle
differential graded module and homology module; and closure of the Moore
normal subcomplexes under multiplication and the module action. The frozen
target contains the Eilenberg--Zilber comparison (Tags `08QC`, `08QD`),
Dold--Kan and the normal/associated quasi-isomorphism (Tags `019G`, `019C`),
the definitions of differential graded algebras and modules (Tags `061V`,
`061W`, `09JI`), and compatible divided powers (Tags `09PG`, `09PJ`). It
does not assemble these ingredients for a simplicial commutative ring, so all
five units are worthwhile partial residuals.

The new fragment defines the multishuffle by words and ordinal counting maps.
Associativity is inherited from the already proved iterated shuffle theorem.
Permuting the two letters changes a shuffle sign by the Koszul factor, and in
odd equal degrees gives a fixed-point-free sign-reversing pairing; hence the
resulting DGA is strictly graded commutative. Divided powers in positive even
degree are sums over multishuffles modulo permutation of equal blocks. The
divided-power identities follow by forgetting or refining block partitions;
the differential identity follows because mixed boundary faces cancel in
adjacent pairs. The normalized Eilenberg--Zilber restriction proves that
`N(A)` and `N(M)` are respectively a differential graded subalgebra and
submodule of the associated shuffle objects.

## I.3.1.4, printed pp.59--60

The six page witnesses are hash-bound as follows. On printed p.59 the
diplomatic French is 4,044 bytes / SHA-256
`466521BDF6B724C5AB62F6768BAC7854C4F4A67418F56E64E1D1A414484BD4A1`,
the corrected French is 4,062 bytes /
`7762CD3FB9044176A72D4967D6C1F2EDEF8A33F1DE13D18F2B2BBFE155FED0D2`,
and the English is 3,910 bytes /
`982EAA1EBEFD41B362E4B923F5B85CCD01ED580A48FF2E69E3FB7D44323D97F0`.
On printed p.60 they are 3,868 bytes /
`2E0291FCA888EA4AF6029D04603FB0D112FDB620B807121669D8416E795DD441`,
3,891 bytes /
`46428BD311400E2A57D50205B1E2BE567249B2860197B48819CD6A3EC1192459`,
and 3,853 bytes /
`08DBE8B473019B645019D67D27B9DD9976813891BC75673329006C3DBB9E1960`.
The exact range begins at `illusie:I:ch1:s3:1:4:para` on p.59 and ends at
`illusie:I:ch1:s3:1:4:d425` on p.60. Proposition I.3.1.5 begins at
`illusie:I:ch1:s3:1:5:prop` later on p.60.

Three theorem-bearing units are distinguished. First, shuffle followed by
evaluation gives the comparison from the associated complex of the
simplicial internal module Hom to the homologically indexed chain Hom
complex. Second, after good nonnegative truncation this comparison is a
chain homotopy equivalence, equivalently it induces the stated isomorphism
on morphisms from every nonnegative chain complex. Third, global sections
give the corresponding comparison for the simplicial abelian mapping group.

The frozen target separately contains Dold--Kan (Tag `019G`), the
normal/associated deformation retract (Tags `019C`, `019S`, and `019T`),
Eilenberg--Zilber (Tag `08QC`), the module tensor--Hom adjunction (Tag
`03EO`), and Hom complexes (Tags `0A8H` and `0A5X`). It does not state their
closed-monoidal compatibility for simplicial modules, so all three units are
worthwhile partial residuals.

The new fragment uses homological indexing throughout. For complexes
`K` and `L`, its degree-`n` internal Hom consists of maps
`K_q -> L_{q+n}` and its good truncation keeps positive degrees and the
degree-zero cycles. The Eilenberg--Zilber theorem applied in the abelian
category of `A`-modules makes `s(M) tensor_A s(E) -> s(M tensor_A E)` a
homotopy equivalence. Dold--Kan, the simplicial tensor--Hom adjunction, this
tensor comparison, and the complex tensor--Hom adjunction then identify maps
from every nonnegative complex into both sides. Yoneda in the chain-homotopy
category proves the comparison itself is a homotopy equivalence. Applying
global sections preserves the exhibited inverse and homotopies and requires
no exactness assumption.

## Proposition I.3.1.5, printed pp.60--61

The six page witnesses are hash-bound as follows. On printed p.60 the
diplomatic French is 3,868 bytes / SHA-256
`2E0291FCA888EA4AF6029D04603FB0D112FDB620B807121669D8416E795DD441`,
the corrected French is 3,891 bytes /
`46428BD311400E2A57D50205B1E2BE567249B2860197B48819CD6A3EC1192459`,
and the English is 3,853 bytes /
`08DBE8B473019B645019D67D27B9DD9976813891BC75673329006C3DBB9E1960`.
On printed p.61 they are 4,235 bytes /
`03F17B99D099F9FA8CB001AAE109C7E4F96F76B90972B4E7D264A369AF4CA9DF`,
4,171 bytes /
`7A7E47F4BFBC7BEE3CC0233B658511675F568C14DC6756B669CCBDA897960D88`,
and 4,116 bytes /
`0B1BD3B279154A31DCBC4C711F2AB311BE672D2B7F0BB19AD3AF284FC5FDDC81`.
The exact range begins at `illusie:I:ch1:s3:1:5:prop` on p.60 and ends at
`illusie:I:ch1:s3:1:5:d427` on p.61. Section I.3.1.6 begins at
`illusie:I:ch1:s3:1:6:para` on p.61.

The proposition is one theorem-bearing unit. Every map of simplicial
`A`-modules factors functorially as a monomorphism followed by an A-linear
homotopy equivalence. The frozen target defines simplicial homotopy and
homotopy equivalence, the free-module tensor/cotensor infrastructure, and the
contractibility of the simplicial interval, but it does not state the
A-linear mapping-cylinder factorization. The unit is therefore a worthwhile
partial residual.

The new fragment forms the pushout of `f:E -> F` along the zero endpoint
`E -> A^(Delta[1]) tensor_A E`. In degree `n`, the cylinder is the direct sum
of copies of `E_n` indexed by `Delta[1]_n`; the other endpoint is therefore a
summand inclusion after the pushout and hence a monomorphism. Contracting the
interval to the glued endpoint gives an A-linear homotopy from the identity
of the mapping cylinder to the composite of its projection and section, so
the projection is an A-linear homotopy equivalence.

## I.3.1.6--I.3.1.6.1, printed p.61

The six boundary witnesses are hash-bound as follows. On printed p.61 the
diplomatic French is 4,235 bytes / SHA-256
`03F17B99D099F9FA8CB001AAE109C7E4F96F76B90972B4E7D264A369AF4CA9DF`,
the corrected French is 4,171 bytes /
`7A7E47F4BFBC7BEE3CC0233B658511675F568C14DC6756B669CCBDA897960D88`,
and the English is 4,116 bytes /
`0B1BD3B279154A31DCBC4C711F2AB311BE672D2B7F0BB19AD3AF284FC5FDDC81`.
The p.62 boundary witnesses are 4,459 bytes /
`B3A3698EA5E077A7B38DE866AB8D24F54DE3D79D7E64D336259FA5DED06D9BFB`,
4,457 bytes /
`E5CF68F224130EC0E0DE7A05322506750EF21EE748245FFD7CA89A611CCD8C75`,
and 4,383 bytes /
`43B806EA596254BDEF518C11E55DB1DB29964B91335B0C9CC327FF173C5C356A`.
The exact range begins at `illusie:I:ch1:s3:1:6:para` and ends at
`illusie:I:ch1:s3:1:6:1:d431`; I.3.1.7 begins at
`illusie:I:ch1:s3:1:7:para` on p.62.

Two theorem-bearing units are distinguished. The first defines fibrations of
simplicial `A`-modules and `A`-algebras and identifies them with epimorphisms
on positive Moore normal objects, equivalently with the exact sequence whose
cokernel is the constant module `K(Coker(pi_0(f)), 0)`. The second factors a
map of simplicial modules or algebras functorially as a homotopy equivalence
followed by a fibration, including the category of algebras fibrant over a
fixed `A`-algebra `B`.

The frozen target already contains the relative Moore criterion for
simplicial group objects and the absolute and relative mapping-path
factorizations for simplicial sheaves. It also contains the module and algebra
structures on the requisite path objects. It does not state the constant
cokernel formulation or assemble the factorization inside the module and
algebra categories. Both units are therefore worthwhile partial residuals.

For the cokernel formulation, exactness of Dold--Kan normalization identifies
the normalized complex of the degreewise cokernel with the cokernel of the
normalized map. Surjectivity in positive degrees makes that complex
concentrated in degree zero. Boundaries in `N_0Y` lift from `N_1Y` through
`N_1X`, so its degree-zero term is canonically `Coker(pi_0(f))`; Dold--Kan
then identifies the simplicial cokernel with the stated constant module. The
mapping-path construction inherits its module or algebra structure pointwise.
The ordinary endpoint fibration proves the absolute result, while paths with
constant image in `B` and the previously proved relative factorization prove
the fibrant-over-`B` result.

## I.3.1.7--I.3.1.8.1, printed pp.62--63

The six boundary witnesses are hash-bound as follows. On printed p.62 the
diplomatic French is 4,459 bytes / SHA-256
`B3A3698EA5E077A7B38DE866AB8D24F54DE3D79D7E64D336259FA5DED06D9BFB`,
the corrected French is 4,457 bytes /
`E5CF68F224130EC0E0DE7A05322506750EF21EE748245FFD7CA89A611CCD8C75`,
and the English is 4,383 bytes /
`43B806EA596254BDEF518C11E55DB1DB29964B91335B0C9CC327FF173C5C356A`.
On printed p.63 they are 3,655 bytes /
`3041CFF7243E6CD2382CBC1D6F6DBDA4A69E69103FA3302447CAA3BC29547DD0`,
3,654 bytes /
`66EE64BDDEB0229D078AB1D631CE14683E785EBD9DCCBA3DA4601360D824E081`,
and 3,578 bytes /
`FD1887FFFDF4A088F6C36AE719FBE0F7CB280E581A8102EB295C1659DBD5ED17`.
The exact range begins at `illusie:I:ch1:s3:1:7:para` and ends at
`illusie:I:ch1:s3:1:8:1:p295`; section I.3.2 begins at
`illusie:I:ch1:s3:2:sec` later on p.63.

Eight theorem-bearing units are distinguished. I.3.1.7 contributes the
localization-through-homotopy assertion and the constant-ring Dold--Kan
identification. The latter is exact existing coverage; the former is the
module-and-algebra instance of the localization-in-stages and homotopy
localization results already implemented earlier in this assignment. The
three assertions of Theorem I.3.1.8 give bilateral fractions for modules,
right fractions for algebras, and right fractions plus the localization
equivalence for algebras fibrant over a fixed base. Its proof separately
records pushout stability for monomorphic module quasi-isomorphisms and
pullback stability for fibrant quasi-isomorphisms. Remark I.3.1.8.1 is the
constant-ring instance of the localized Dold--Kan theorem.

The fraction theorem does not use points. For left fractions, the A-linear
mapping cylinder reduces denominators to monomorphic quasi-isomorphisms.
Their cokernels are acyclic; finite relative simplicial-cell filtrations show
that the required pushout products have acyclic cokernel as well. For right
fractions, the mapping-path factorization reduces denominators to fibrant
quasi-isomorphisms. Such a map is degreewise epimorphic with acyclic kernel.
Base change preserves that kernel, while finite relative cotensors have
acyclic kernel by applying the simplicial Hom comparison over the constant
ring object `Z_T` and filtering the finite relative chain object. These two
stability statements give the Ore and cancellation diagrams in modules,
algebras, and the fibrant relative-algebra category. Absolute factorization
of each structure map to `B` supplies the localized equivalence with the
whole algebra slice.

## I.3.2.1--I.3.2.1.10, printed pp.63--67

The fifteen boundary witnesses are hash-bound as follows. On printed p.63
the diplomatic French is 3,655 bytes / SHA-256
`3041CFF7243E6CD2382CBC1D6F6DBDA4A69E69103FA3302447CAA3BC29547DD0`,
the corrected French is 3,654 bytes /
`66EE64BDDEB0229D078AB1D631CE14683E785EBD9DCCBA3DA4601360D824E081`,
and the English is 3,578 bytes /
`FD1887FFFDF4A088F6C36AE719FBE0F7CB280E581A8102EB295C1659DBD5ED17`.
On p.64 they are 4,377 bytes /
`90EC203E935A53819FCC43274AFE3A8E8E7C3B0D8B119F262F107995BE8B6D61`,
4,376 bytes /
`C6D17C19388B3D679FF8B671DA8DD9C15D1A10267B747E2252B9DA6D7DBF9232`,
and 4,352 bytes /
`05181F915FD2434E376F7A7689A338E1F04359B477CBC967CF531A0CAB744484`.
On p.65 they are 5,083 bytes /
`44DD87D5C15EF83744B3B9E8899EBB5D8C01F49156F3993FF3C2785ED7E0AE55`,
5,081 bytes /
`1E01A8A75084A84EB40B723D824D9F599BAF42467E4FCEFDDD8C344F97CED902`,
and 5,040 bytes /
`B426B1E2061D2A2BBD20858F2954532A98274E5815EAA343064D081B0AD8D1D9`.
On p.66 they are 4,278 bytes /
`559267EAC559BC5216FB74AD0B7C2145E2E7EDCDD1F229B6EA40D75DF425985E`,
4,266 bytes /
`E17849FD0F2C6413A9F7231DA8DEA7D2B4DDC604B554A201DDC439F565F86E82`,
and 4,267 bytes /
`2E445644A764B94A0E6740A2B7EE23327166771782482D522EAE4B233EBD6606`.
On p.67 they are 3,895 bytes /
`4DF293394FA95439C3D5DFF8C4DC0A6C8BB6D071BB4104C7E5306681ABF5A75B`,
3,940 bytes /
`FCEB64F57F11E444B7615E912B65718F79D20ECBC462845E173B68C3FC650573`,
and 3,821 bytes /
`7C23EF996F0EA55B0F4656F5F908571C4718294E92CEA1B332BB8A0CD1FA52DF`.
The exact range begins at `illusie:I:ch1:s3:2:sec` and ends at
`illusie:I:ch1:s3:2:1:10:p318`. Paragraph I.3.2.1.11 begins at
`illusie:I:ch1:s3:2:1:11:para` later on p.67.

Six theorem-bearing units are distinguished: the reduced interval and circle
modules with their normalized complexes; the module cone and suspension
sequence; the path and loop sequence; the two tensor--mapping-object
adjunctions; Lemma I.3.2.1.9's two comparison diagrams; and Corollary
I.3.2.1.10's unit and counit criterion. The frozen target contains Dold--Kan
(Tag `019G`), the normal-complex comparison (Tag `019C`), simplicial homotopy
and interval contraction (Tags `019K`, `019N`, and `019O`), mapping objects
from a finite simplicial set (Tag `017I`), simplicial groups being Kan (Tag
`08NZ`), and module tensor--Hom (Tag `03EO`). It does not assemble the
pointed reduced interval quotients, their exact sequences, or the
suspension--loop comparison. All six units are therefore worthwhile partial
residuals. The adjunction unit is already implicit in the earlier closed
simplicial-module implementation, while this fragment records its exact
pointed specialization and closes the remaining construction and comparison
claims.

The pointed maximum contraction of the interval fixes the base vertex. It
therefore descends to the reduced free module, contracts every cone, and by
precomposition contracts paths ending at zero. The Moore fibration criterion
then identifies the path endpoint map's constant cokernel with
`K(pi_0(F), 0)`. Currying the same contraction gives natural morphisms from
the cone sequence to the path sequence for the suspension and from the cone
sequence on loops to the path sequence. The outer maps are the
suspension--loop unit and counit. Exact normalization and the long exact
homology sequences prove the unit is always a quasi-isomorphism and the
counit is one exactly for connected modules.
