# The AI-integrated Stacks project: AI-written additions and corrections for the Stacks Project

**Read it on the web: https://kokunoyumeto.github.io/unofficial-stacks-project-ai-drafts/** (the whole edition, one page per section; every statement by its Stacks tag
or its tag AS; every AI-written part marked, with a drop-down that says who wrote it and every check recorded for it, and a count on each page of the statements that are the Stacks project's text, those with an AI correction or expansion, and the AI additions; a page [What is new](https://kokunoyumeto.github.io/unofficial-stacks-project-ai-drafts/en/new/) that lists every AI-written part chapter by chapter; the additions chapters after the Stacks chapters they stand beside; search)

An edition of the [Stacks Project](https://stacks.math.columbia.edu/), the open-source textbook and reference work on
algebraic stacks and the algebraic geometry needed to define them, with AI-written drafts added to it: statements and
proofs taken from classical French-school sources (Serre's FAC and GAGA, Grothendieck's FGA, EGA and Tôhoku paper,
Verdier's thesis on derived categories, Illusie's *Complexe cotangent et déformations*), about 2,300 proposed
corrections to the Stacks text, and comparisons of each source with Stacks. It is a fork of the official
[Stacks Project repository](https://github.com/stacks/stacks-project), pinned at upstream commit
[`a04446e`](https://github.com/stacks/stacks-project/tree/a04446e57ec1fbc252a871afcec7752fb2807b14).

**English only, and not the Stacks project.** The Stacks project itself, unchanged, with AI translations into French,
Chinese, Japanese and Korean, is in the [Stacks project reader](https://kokunoyumeto.github.io/stacks-reader/en/), a separate site. That reader shows
this edition's corrections and additions only in its own section, Suggestions (AI), in English.

[Read the draft PDFs](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/releases/latest) ·
[Browse the source](chapters.tex) ·
[Possible fixes](PROPOSED_CORRECTIONS.md) ·
[Possible new additions](POSSIBLE_ADDITIONS.md) ·
[Our results in Stacks format](extensions/) ·
[Compare with Stacks](CHANGES_FROM_UPSTREAM.md) ·
[Detailed status](STATUS.md) ·
[Development program](ROADMAP.md) ·
[Sources and history](PROVENANCE.md) ·
[Validation](VALIDATION.md)

The texts these additions come from (EGA, SGA, FGA, FAC, GAGA), the references and the courses are on [Mathematics, free to read](https://kokunoyumeto.github.io/).

## How it was made

The Stacks text is the work of the Stacks project authors. Everything added beyond the pinned upstream source is
written by AI, by OpenAI Codex models. The corrections were found by GPT-5.6 Sol (Ultra) while translating the Stacks
Project into Chinese, Japanese, Korean and French, and integrated and built on by GPT-6 Astra (Ultra). The additions
were written mostly by GPT-6 Astra (Ultra); some were written by GPT-5.6 Sol (Ultra) and checked by Astra. Editable LaTeX editions
of the French-school sources make it possible to compare those works with Stacks, find material that may still be
useful and write it up as statements and proofs in Stacks-style LaTeX. Results that Stacks already covers are mapped
rather than rewritten. "Draft formalization" here means mathematical statements and written proofs in LaTeX, not
proof-assistant-checked mathematics.

## Status

These are drafts. They have been checked by AI review and automated validation, not by Stacks maintainers or other
human experts, and errors may remain; the Stacks Project and its maintainers have not reviewed, approved or endorsed
this work. Until a qualified reader has checked an addition and is prepared to understand and maintain it, it stays a
draft outside the human-maintained Stacks Project. FAC, GAGA and FGA are integrated; EGA is integrated in part (the
reviewed comparison reaches EGA I §7.4.7); one proposition of Verdier and the opening of Illusie I are integrated; the
Tôhoku paper has a comparison dossier and draft proofs but is not integrated as a whole. The drafts are kept so that Stacks contributors and other mathematicians can inspect,
correct, reuse or mine them.

## Our own results, in the Stacks format (since 27 November 2026)

Beyond the classical sources, the edition now takes in mathematics of our own: results proved and checked in AI
research runs, many of them answering questions from Grothendieck's unpublished notes. They were spread over run
folders and papers, where they help no one; they are written up as [extension chapters](extensions/) beside the
Stacks chapters they extend, so that they can be found, traced to what they rest on and used like the rest of the
Stacks project, for free. The first is [Stratifications and Infinitesimal Crystals](extensions/stratifications/),
beside Crystalline Cohomology. Errors in the Stacks text found on the way are proposed in
[Possible fixes](PROPOSED_CORRECTIONS.md#found-while-writing-extension-chapters-27-november-2026).

## The integration of our algebraic geometry (5-7 December 2026)

One pass took every result of our algebraic-geometry work into the format of the Stacks project: each result decided, restated in the Stacks project's terms, proved, and credited to the literature first, with errors corrected on the way. Since 7 December 2026 the additions chapters ([extensions/ADDITIONS.md](extensions/ADDITIONS.md)) and most of the edition's own additions in the Stacks chapters are its text, and the website shows them ([extensions/INTEGRATION.md](extensions/INTEGRATION.md)). Counts at the final (7 December 2026): all 18,063 decisions of the inventory made and all 641 source chapters complete (13,975 results kept, 1,743 merged into the same result elsewhere, 133 dropped as not results, 2,080 outside the subject, 1,340 kept as background); of the kept results, 1,045 are credited to a published work that states them, 366 refine one, and 12,564 were not found stated in the literature searched (recorded as ours); 1,155 gaps in the earlier proofs closed and 135 open, each open one with a dated current check; each of the 85 chapters of the outline has its exposition; the run's checker reports no error. Its rows and records: [`integration/algebraic-geometry/`](integration/algebraic-geometry/README.md).

## Tags of the additions (since 1 December 2026)

The additions of this edition have permanent tags of their own, such as Tag AS 0001: 15,743 of them, in [tags/AS](tags/AS),
each with its place on this edition's [website](https://kokunoyumeto.github.io/unofficial-stacks-project-ai-drafts/); those given by 5 December 2026 also have an address in the
[reader of the Stacks project](https://kokunoyumeto.github.io/stacks-reader/) under Suggestions (AI) ([Tag AS 0001](https://kokunoyumeto.github.io/stacks-reader/en/suggestions/as/0001/)).
They are not tags of the Stacks project. Every result of the additions chapters ([extensions/ADDITIONS.md](extensions/ADDITIONS.md))
has one; the integrations of 5 and 7 December 2026 kept every tag already given, with its result, and gave the new results and
sections theirs ([extensions/INTEGRATION.md](extensions/INTEGRATION.md)); a tag whose section is gone is set apart in
[tags/AS-removed](tags/AS-removed) and never reused.
The codes `0HB4` to `0HLR`, which this edition had given after the Stacks project's last tag, are withdrawn as names, because
the Stacks project will give them to labels of its own; [tags/README.md](tags/README.md) says what takes their place.

## What is actually in the draft?

The examples below name classical results and explain what was added here.
They are not claims that the underlying mathematics is new. **Integrated**
means the statement and proof are present in this branch’s readable LaTeX,
not merely mentioned in a tracking file.

### FAC: new explicit statements, proofs, and source corrections — integrated

The full article has been compared with Stacks. Results already covered were
mapped rather than rewritten; selected missing formulations and proofs were
added. Notable examples include:

- **Graded local duality** — Chapter III §4, no. 72, Theorem 1: an explicit
  graded-module formulation relating Koszul–Čech cohomology to graded Ext,
  including the exceptional kernel–cokernel sequence and its degree range.
  [Statement and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/more-algebra.tex#L7692).
- **Cohomology of projective complete intersections** — Chapter III §5,
  no. 78, Proposition 5: calculations for all twists, intermediate-cohomology
  vanishing, and top-cohomology duality. The draft separates the
  zero-dimensional exception to the source’s section-isomorphism claim and
  supplies the appropriate exact sequence.
  [Statement, correction, and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/coherent.tex#L4774).
- **Degree of the Hilbert polynomial equals dimension of support** —
  Chapter III §6, no. 81, Proposition 6: a consolidated statement and proof
  over an arbitrary field, assembled from existing Stacks ingredients.
  [Statement and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/varieties.tex#L7018).

[Full FAC comparison and integration record](fac/STATUS.md).

### GAGA: the projective algebraic–analytic comparison — integrated chapter

The new [GAGA chapter](gaga.tex) develops Serre’s three central theorems from
§3, no. 12:

- **Cohomology comparison:** algebraic and analytic coherent-sheaf cohomology
  agree on complex projective varieties.
  [Theorem 1](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1051) · [proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1236).
- **Full faithfulness:** analytic homomorphisms between analytified coherent
  sheaves come uniquely from algebraic homomorphisms.
  [Theorem 2](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1071) · [proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1309).
- **Algebraization:** every coherent analytic sheaf on a complex projective
  variety comes from an algebraic coherent sheaf. The argument develops
  analytic twisting and global generation before algebraizing a finite
  presentation.
  [Theorem 3](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1087) · [global-generation argument](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1444).

Applications include [Chow’s theorem](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1660) and
[algebraicity of holomorphic maps](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/gaga.tex#L1748).
This does **not** reconstruct every analytic foundation: Oka–Cartan coherence,
Weierstrass theory, Dolbeault computations, and related external inputs are
identified explicitly. [Scope and source comparison](gaga_r3/STATUS.md).

### FGA: Quot schemes, algebraization, and categorical foundations — integrated

- **Projective Quot schemes** — Exposé 221, Theorem 3.2 and Proposition 3.8:
  a Grassmannian construction proves that the fixed-Hilbert-polynomial Quot
  space is a projective scheme, with a very ample determinant bundle. This
  strengthens the inherited proper-algebraic-space conclusion in this setting.
  [Theorem and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/moduli.tex#L1573).
- **Algebraizing formal families and lifting smooth varieties** — Exposé
  182, Theorem 4 and Corollaries 3–4: algebraization with projective special
  fibre and vanishing second structure-sheaf cohomology, followed by a
  deformation-theoretic lifting criterion and the smooth-curve case.
  [Algebraization](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/coherent.tex#L9031) ·
  [lifting criterion](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/defos.tex#L2536) ·
  [curves](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/defos.tex#L2603).
- **Recovering categories and groupoids from their nerves** — Exposé 212,
  Proposition 4.1 and Corollary 4.2: full faithfulness of the nerve, the Segal
  characterization of its image, and the equivalence “groupoid iff nerve is
  Kan,” including an internal finite-limit version.
  [Nerve and Segal theorem](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/simplicial.tex#L953) ·
  [groupoid/Kan theorem](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/simplicial.tex#L5796).

[Full FGA comparison and notation-normalization record](fga/README.md).

### EGA: selected scheme-theoretic additions — partial, ongoing

EGA is **not fully integrated**. This tree's reviewed comparison reaches
EGA I §7.4.7, including rational-function sheaves, torsion-free modules,
generic embeddings, and support criteria. We are now comparing coverage
across EGA before choosing further additions. The separate
[§8.1 comparison](ega/coverage/ega-i-8-1.md) identifies three results already
supplied by Stacks and two candidate combined statements; it does not claim
five new theorems or complete coverage of EGA.
The [§§8.2–8.3 comparison](ega/coverage/ega-i-8-2-3.md) explains how embedded
local rings recover an integral separated scheme, including the affine
overlap/gluing argument left to the reader in EGA. Eight numbered objects have
complete derivations from existing Stacks results; two further comparisons
record necessary empty-set conventions.
The [§9 comparison](ega/coverage/ega-i-9.md) now records 42 correspondences
for quasi-coherent sheaves, extension, and scheme-theoretic images, with two
explicit wording qualifications. It reuses existing Stacks results instead
of presenting 44 comparison objects as 44 new theorems.
The [EGA III §5 comparison](ega/coverage/ega-iii-5.md) finds Grothendieck
existence, formal-morphism algebraization, and ample-line-bundle algebraization
already in Stacks: 23 supported mathematical units, with an explicit
counterexample explaining the separatedness qualification in one further
passage. The [III §§6.2 and 6.10 comparison](ega/coverage/ega-iii-6-2-10.md)
explains finite-free cohomology representatives and arbitrary base change,
including the finite-projective degree bound for a single flat coherent sheaf.
It supports seven mathematical units and retains five precise questions about
unbounded constructions; neither comparison is a claim of complete EGA III.
The [III §§7.7–7.9 comparison](ega/coverage/ega-iii-7-7-9.md) explains 30
supported items on exactness and base change, coherent representing modules,
and Euler characteristics and Hilbert polynomials. It includes the
infinitesimal length criterion and the weaker separable-global-sections
hypothesis for degree-zero cohomological flatness. A subsequent
[global-hypertor comparison](ega/coverage/ega-iii-7-7-12-hypertor.md) identifies
the historical nonflat coefficient functor and its exchange map; it explains
why ordinary geometric pullback is a different operation and supplies a
counterexample to that replacement. The selected tally is now 30 supported,
one qualified and one awaiting root-source integration. A new
[Picard cotangent and jumping-family proof draft](ega/coverage/ega-iii-7-8-10-picard.md)
identifies the representing module for all coefficients and constructs a
smooth projective family whose $h^1(\mathcal O)$ jumps from 1 to 2 in
characteristic two. The example is an explicit candidate addition, not yet
a theorem in the cumulative LaTeX chapters. The earlier coverage matches
are correspondences with existing Stacks mathematics, not new theorems.
A [supplement on III.7.7.9](ega/coverage/ega-iii-7-7-9-representability.md)
explains base change of the representing modules and removes the global
two-term presentation hypothesis using Stacks' Ext-functor construction.
It also gives an existing Stacks counterexample to the unrestricted global
reading of the relative-ampleness remark, while retaining its valid local form.
The [IV §18.12 comparison](ega/coverage/ega-iv-18-12.md) records 16 supported
items on finiteness, Zariski's Main Theorem, normalization and ampleness. It
separates a historical conjecture and an unchecked proof-route claim from
actual missing-theorem candidates, and explains the local shrinking and
full-section-ring hypotheses needed in the less immediate arguments.
The earlier §6.6.4 contribution
completes the base-change proof for quasi-compact morphisms at Stacks tag
01K5. Sections 6.6.5–6.6.8 connect the generic-point criterion for dominance,
permanence of locally finite-type morphisms, locally Noetherian fibre products,
and geometric-point tests to existing Stacks results, with their precise
hypotheses retained. These comparisons add no duplicate root theorem.
Sections 7.1.1–7.1.3 explain rational maps, rational sections, and the ring
of rational functions using the existing Stacks definitions. The comparison
also corrects an overstatement in EGA's printed restriction argument:
representatives agree on a dense open witness, not necessarily on their
entire overlap. The original remains available for comparison; the draft
gives the corrected argument and an explicit counterexample to the stronger
claim. See the [rational-map comparison](ega/README.md#rational-maps-and-functions).
Sections 7.1.4–7.1.9.1 identify rational maps with germs at generic points,
express rational functions as a finite product of generic local rings, and
deduce Artinianness for Noetherian schemes. For an affine scheme with finitely
many components, they identify rational functions with localization away from
the minimal primes—not automatically the total quotient ring. The
[written comparison](ega/i719.md) gives the derivations, their precise
hypotheses, and counterexamples; these results reuse existing Stacks content.
Sections 7.1.10–7.1.14 explain when a rational map is determined by its
generic local scheme, distinguish finite-type uniqueness from
finite-presentation existence, and show why localization at a point preserves
the rational-map set under the stated hypotheses. The [comparison](ega/i714.md)
keeps the base-scheme structure and possible nilpotents explicit.
The concluding corollaries 7.1.15–7.1.16 identify rational maps from an integral
scheme with points valued in its function field. The [comparison](ega/i716.md)
retains the chosen residue-field embedding and its compatibility with the base.
It also explains why EGA's historical “geometric point” here is not the modern
algebraically-closed-field convention. Existing Stacks results apply under weaker
hypotheses; no duplicate theorem or formal-proof claim is introduced.
Sections 7.2.1–7.2.4 explain the largest domain on which a rational map
can be represented. The [comparison](ega/i724.md) distinguishes ordinary
maps from maps over a fixed base: their largest domains can differ, even
for affine charts of a scheme with two origins. It gives the complete
dense-agreement and gluing arguments, and explains why a separated base
restores compatibility. This is a careful comparison of existing results,
not an assertion that the source's unqualified wording is always equivalent.
Sections 7.2.5–7.2.7 show that a rational section remains a section on its
base-preserving domain, identify regular functions on a dense open with
rational functions defined there, and characterize extension of a section
by whether its reduced closure maps isomorphically to the base. The
[complete comparison](ega/i727.md) proves both directions of that criterion
without adding a retrocompactness assumption, and gives examples showing why
ordinary extensions need not be extensions as sections. These are explicit
derivations from existing Stacks results, not new root theorems.
Sections 7.2.8–7.2.9 establish when a rational map extends near a point:
the induced rational map on the local scheme must extend as a morphism
over the same base. The [complete comparison](ega/i729.md) proves the
component and density lemma, the local spreading step, and the final gluing
argument. An explicit nonfinite-normalization example shows why an ordinary
local morphism is not enough. These are derivations from existing Stacks
results, with the source's hypotheses and stronger available results kept distinct.
Sections 7.3.1–7.3.4 construct the sheaf of rational functions from regular
functions on dense open sets, prove its compatibility with restriction, and
describe it using the local rings at generic points. The
[complete comparison](ega/i734.md) supplies the gluing and localization
arguments needed for quasi-coherence and the decomposition into component
function fields for reduced schemes with finitely many components. It also
explains a genuine distinction:
on a nonreduced scheme, EGA's dense-open rational functions need not be the
meromorphic functions formed by inverting nonzerodivisors. An explicit example
shows how a nonzero nilpotent can disappear in the former but not the latter.
These are written derivations from existing Stacks results, not new official
theorems or machine-checked proofs.
The later [§7.3.5–7.3.7 comparison](ega/i737.md) treats modules over the
rational-function sheaf. The [§7.3.8 comparison](ega/i738.md) uses EGA II's
published replacement of the original pullback assertion. Finally, the
[§7.4 comparison](ega/i74.md) supplies the torsion and support arguments,
repairs an overbroad tensor assertion under explicit quasi-coherence
hypotheses, and adopts the already-published EGA III erratum for the
proper-support claim. These source corrections, existing Stacks results,
and independently written draft proofs are kept distinct.
See the [validation and publication states](STATUS.md).
Other concrete additions already in the draft include:

- **The Jacobson-radical neighbourhood lemma** — EGA I, Proposition 1.1.15:
  an open subset of an affine spectrum containing the closed set of an ideal
  in the Jacobson radical is the whole spectrum.
  [Named lemma and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/algebra.tex#L3628).
- **A spectrum-embedding criterion** — EGA I, Corollary 1.2.4:
  a unit-times-image condition on a ring map makes its spectrum map a
  homeomorphism onto its image.
  [Statement and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/algebra.tex#L3172).
- **Four equivalent quasi-coherence criteria** — EGA I, Theorem 1.4.1:
  a consolidated theorem for quasi-compact opens of affine schemes, relating
  extension from an ambient module and localization of global sections.
  [Statement and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/properties.tex#L2483).

[Detailed coverage and remaining work](ega/README.md).

### Verdier: an obstruction to functorial cones — one proposition integrated

**Astérisque 239, Chapter II, Proposition 1.2.13:** a functorial choice of
distinguished cone triangles, together with countable products or coproducts,
forces every morphism to decompose as a split projection followed by a split
inclusion. The draft adds the functoriality argument and connects it to
existing Stacks results on splitting idempotents and decomposability.
[Statement and proof](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/6c5f549dcdec6051dfeaf0e5300faf3b80576830/derived.tex#L825).
This is one bounded contribution, not an integration of the whole thesis.

### Illusie I: chain comparison and localization — partial integration

The [Simplicial Methods source](simplicial.tex) contains independently written
drafts from the opening of *Complexe cotangent et déformations I*:

- **Eilenberg–Zilber comparison:** Alexander–Whitney and shuffle maps compare
  diagonal and total complexes, with the signs, grading and two natural chain
  homotopies written out. The corrected draft removes our earlier false claim
  of a strict inverse on unnormalized chains.
  [Formulas and proof](illusie_volume_I/relative-homotopy.tex).
- **Localization and derived functors:** the §I.1.4 draft develops the
  essentially constant pro-object construction and explains how Dold–Kan
  passes to the derived category with a fixed nonpositive degree bound.
  [Statements and proofs](illusie_volume_I/localization.tex).

This is not the whole volume. The comparison inventory reaches printed pages
1–16; the normal/degenerate comparison on page 11 remains explicitly pending.
The [correction and build-history note](validation/illusie-build-history-correction-2026-09-13.md)
distinguishes the repaired source from older PDFs; [current validation and
publication status](STATUS.md) is recorded separately.

### Tôhoku: substantial comparison and draft-proof work — not fully integrated

The preserved research dossier records work on difficult parts of
Grothendieck’s paper, including **right satellites under injective-effacement
hypotheses** (Theorem 2.2.2), **Leray spectral sequences with families of
supports** (Theorem 3.7.3), and **equivariant Čech comparison and Ext spectral
sequences** (Theorems 5.5.6 and 5.6.3).

However, several proofs referenced by that historical dossier are absent from
this branch’s current LaTeX. The composite-functor spectral sequence here also
still has stronger hypotheses than the dossier’s proposed version.
**The entire paper must not be counted as integrated.** Results already in
official Stacks—such as enough injectives in a Grothendieck category—are
existing coverage, not AI contributions.
[Preserved dossier](tohoku_r71/STATUS.md) ·
[Concrete integration gap](ROADMAP.md#tohoku-source-integration-gap).

### Corrections to the inherited Stacks text — integrated with comparisons

The draft also corrects mathematical typing, indices, references, and prose.
Examples include:

- **Groupoid modules and abelian varieties:** restoring the order of the two
  inverse-composition identities, and treating multiplication by zero
  separately in the proof of the étaleness criterion.
  [Inverse identities](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1568) ·
  [Zero-multiplication case](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1564).
- **Derived categories of algebraic spaces:** correcting the left-exactness
  statement used in Mayer–Vietoris, the fibre product on which a restriction
  is taken, and the source or target of several derived functors.
  [Mayer–Vietoris](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1551) ·
  [Restriction](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1562) ·
  [Functor domains](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1554).
- **Naive cotangent-complex functoriality:** correcting which cotangent
  complex is pulled back and which is the target of the comparison map.
  [Original and replacement](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1214).
- **Localization at an object of a site:** using the sheaf category of the
  slice site in place of an unrelated quotient topos in the proof.
  [Original and replacement](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1287).
- **Functoriality of derived internal Hom:** restoring a missing arrow in a
  distinguished triangle and correcting the direction of a comparison map.
  [Triangle](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1297) ·
  [comparison map](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1312).
- **Commutative-algebra proofs:** repairing mismatched ring indices,
  localization subscripts, and the use of all minimal primes in a
  reduced-ring injection. These are local corrections, not replacement
  proofs of the entire chapter.
  [Chapter-by-chapter comparisons](ai-integrated/changes/index.html).

Not every edit is a mathematical error correction: some improve prose or
normalize equivalent notation. For example, the two summation conventions
in [MC-STK-ERR-1345](CHANGES_FROM_UPSTREAM.md#mc-stk-err-1345) mean the same
thing. [The classification clarification](ai-integrated/registry/admission-receipts/r38-clarification-0001.json)
records that distinction explicitly.

[Browse every recorded correction](CHANGES_FROM_UPSTREAM.md). This comparison
places the pinned original beside the replacement and links the source,
rationale, and review evidence. The [offline HTML browser](ai-integrated/changes/index.html)
adds search and chapter filters. The original
[official Stacks snapshot](https://github.com/stacks/stacks-project/tree/a04446e57ec1fbc252a871afcec7752fb2807b14)
remains directly accessible.

## Proposed corrections and possible additions

- **[Corrections-only downloads from the integrated batches](upstream-corrections/README.md):**
  one combined patch or separate chapter patches, with exact changes and review
  evidence. These do not import our theorem additions or repository history.
  The 2,305 historical correction IDs are accounted for; 2,301 effective textual
  units are exported. Two superseded corrections, one fork tag allocation and
  one explicitly labelled editorial proof completion are excluded. No clone of this fork is needed.
- **[Possible fixes to existing Stacks text](PROPOSED_CORRECTIONS.md):**
  original location, smallest replacement, and a short reason. The readable
  selection also has [standalone patches](possible-fixes/README.md), checked
  against the pinned official source; none requires adopting our additions.
- **[Possible new additions](POSSIBLE_ADDITIONS.md):** source work, named
  theorem or construction, proof location, and actual integration status.
  These may be inspected independently, or ignored entirely when reviewing fixes.

The [proposed-corrections log](PROPOSED_CORRECTIONS.md) gives the original
passage, the smallest proposed replacement, and a short argument that a reader
can check. It distinguishes mathematical errors from typos, pending proposals
from changes already in this draft, and duplicate or withdrawn suggestions.
These are **AI-reviewed proposals, not expert-approved or officially adopted
Stacks errata**. The readable log is being expanded; its stated coverage is
not a claim to cover every finding from the translations or historical work.
The [complete recorded comparison](CHANGES_FROM_UPSTREAM.md) remains available
alongside it. Neither list treats an added theorem as an upstream correction.

The original 13-item readable selection is not the total correction collection.
All thirteen are now integrated in this draft: two limit-preservation fixes
in R50 and the remaining eleven in R51. They are also in the larger export;
do not apply the same fix twice. Upstream adoption is not claimed.
Both sets target the pinned official revision. The official master ref was
[checked on 30 September 2026](validation/upstream-ref-check-2026-09-30.json)
and still matched that revision; later upstream compatibility requires a new check.

The source and fixes-only downloads include R49: five de Rham corrections
(seven edits), including balanced parentheses in the Hodge-filtration cup-product
diagram and four small prose repairs. The latest full-reader release predates
these edits; this is a source-and-patch update.
R50 adds two corrections in **Limits of Algebraic Spaces**: using the fibre
point fixed in the proof, and citing finite limits rather than only finite
products for a fibre-product comparison. The [33 chapter patch sets](upstream-corrections/README.md)
include both, with no added theorems. The bounded chapter proof and complete
editable source are linked in [its candidate record](ai-integrated/candidates/commons/stacks/errata/r50/README.md).

R51 adds **29 corrections** in Sets, Schemes, Homology and Algebra. These include
the reversed maps and compositions in the Ext resolution-independence proof,
the differential index in a chain map, both split-sequence endpoint modules,
the ordinal bound on a prescribed family of coverings, and the denominator
defining the coordinate ring of GL(2). Smaller sheaf-domain, diagram and English
repairs are individually explained in [the correction review](ai-integrated/candidates/commons/stacks/errata/r51/REVIEW.md).
[Chapter proofs and complete editable sources](ai-integrated/candidates/commons/stacks/errata/r51/README.md)
accompany the batch; the fixes-only downloads contain no theorem additions.
This remains a source-and-patch update.

R52 adds **83 proposed changes in Categories**: 51 copyedits, 11 clarifications
and 21 source corrections, not 83 new mathematical errors. Examples include the
endpoint in the definition of an initial functor, the cone-component indices in
the finite-limit proof, a common-refinement index for pro-objects, the coherence
maps for a 2-fibre product, and an inverse missing from a comparison of fibred
categories. [Exact changes and reasons](ai-integrated/candidates/commons/stacks/errata/r52/REVIEW.md)
and [proofs with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r52/README.md)
are available. The intake record also preserves rejected suggestions and
duplicates. These changes are included in the Categories patch and combined
fixes-only download; no theorem additions are required.

R53 adds **54 proposed changes in Topology and Introduction**: 44 copyedits,
five clarifications, four notation clarifications and one source correction.
They explicitly restrict the map in the connected-image proof, restore a
missing inclusion in a dimension chain, and clarify the scope of set operations.
[Exact changes and reasons](ai-integrated/candidates/commons/stacks/errata/r53/REVIEW.md)
and [reviewed chapter PDFs with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r53/README.md)
are available. The combined fixes-only download now covers 34 chapters.
The older complete-reader PDFs are unchanged by this source-and-patch update.

R54 adds **12 proposed Sheaves on Spaces changes**: eleven copyedits and
one clarification. The fibre-product argument now identifies the invertible
projection and constructs the required factorization using its inverse.
The wording repairs include missing naming prepositions and a stale claim
that a definition was left to the reader. [Each change and its reason](ai-integrated/candidates/commons/stacks/errata/r54/REVIEW.md)
and [chapter PDFs with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r54/README.md)
are available. The Sheaves patch and combined fixes-only download include
all sixteen edits and retain the earlier corrections.

R55 adds **29 proposed Sites and Sheaves changes**: 22 copyedits, five
source corrections and two clarifications. The corrections restore the
cohomology-set terminology, a sheafification sign, a presheaf target,
a transition-map index and the covering-sieve references used in two proofs.
The clarifications specify composition grouping and an element-to-stalk
assignment. [Exact changes and reasons](ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md)
and [chapter PDFs with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r55/README.md)
are available. The Sites patch and combined fixes-only download contain
all 35 edits and retain the 107 earlier Sites corrections.

R56 adds **76 proposed Stacks corrections and clarifications**: 34 copyedits,
35 source corrections and seven clarifications. The substack criterion now
requires the necessary isomorphism in the correct fibre. The localization
criterion now detects cartesian arrows after an allowed refinement, with
a complete proof and counterexample to the previous converse. The edits
also restore missing comparison maps, composition factors and base labels.
[Exact changes and complete mathematical evidence](ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md)
and [chapter PDFs, direct LaTeX and reproducible sources](ai-integrated/candidates/commons/stacks/errata/r56/README.md)
accompany all 86 edits. They are included in the Stacks chapter patch and
combined corrections-only download.

R57 adds **47 proposed Fields corrections and clarifications**: 21 copyedits,
21 source corrections and five clarifications, across 56 exact edits.
They repair field and quotient domains, polynomial arguments, characteristic-zero
cases and a dropped Kummer sign. A complete proof of the normal algebraic
decomposition replaces an omitted argument; the transcendence-basis extension
property already proved in the source is now stated explicitly.
[Exact changes and reasons](ai-integrated/candidates/commons/stacks/errata/r57/REVIEW.md)
and [chapter PDFs, direct LaTeX and reproducible sources](ai-integrated/candidates/commons/stacks/errata/r57/README.md)
are available. The accompanying proof check also derives linear disjointness
without normality, preservation of both degrees and the canonical topological
Galois-group comparison; these consequences carry no novelty claim.
All eight earlier Fields fixes remain in the chapter and combined patches.

R58 adds **689 bounded Algebra edits in 559 review groups**, plus one local
rendering dependency. The 560 units preserve the source exposition and link
to a separate companion containing 173 contextual treatments and 73 complete
proof notes. Conceptual errata, supplementary proofs and stronger consequences
are identified as editorial material. The fixes-only patches exclude companion
notices and supplementary arguments.
[Read the 484-page corrected chapter and 667-page companion, with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r58/README.md).
Both PDFs reproduce byte for byte in fresh builds, and all page layouts and
mapped correction regions were inspected. This chapter publication does not
replace the older whole-project PDF release.

R59 adds **five source corrections in thirteen edits** across Examples, More
on Algebra and Brauer Groups. These repair a series coefficient factor, a
Fitting-ideal index, conormal tensor subscripts, a zero-algebra exception and
the propagation of opposite-ring conventions. The complete arguments and
stronger Schur and bicommutant consequences remain editorial material.
[Read the three corrected chapters and thirteen-page proof supplement, with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r59/README.md).
All thirteen edits are included in the chapter and combined fixes-only patches.
The separately received open Brauer problem remains unresolved.

R60 records **35 units and 43 edits** in Homology and three dependent chapters.
The review reconciles all 136 received Homology reports, with earlier fixes,
copyedits, source corrections and seven unintegrated optional proposals kept
separate. Corrections include boundary signs and projections, spectral-sequence
page bounds, the Weil grading shift and a totalization primitive. Eleven
stronger editorial consequences retain their complete proofs and propagation
records. The longer Kunneth proof completion is explicitly labelled editorial.
[Read the four corrected chapters and 55-page proof supplement, with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r60/README.md).
The fixes-only download includes the other 34 units and 42 edits; it excludes
that editorial completion. The [reviewed publication history](validation/r60-reviewed-publication-history.json)
retains each R60 transition without incorporating the newer Illusie drafts
awaiting their separate review. This remains a source-and-patch update.

R61 records **64 units and 89 edits** in Derived Categories and five dependent
chapters. It reconciles all 176 received Derived reports and six separate
receiving reports. The corrections retain exact functor and triangle maps,
cohomological indices, boundedness hypotheses and the complete comparison
arguments. The separate editorial ledger contains 33 proved underclaims and a
refinement of UNDER-007, with their propagation and complete proofs.
[Read all six corrected chapters and the 159-page proof supplement, with complete editable sources](ai-integrated/candidates/commons/stacks/errata/r61/README.md).
All 89 edits enter the fixes-only patches; the earlier 0839 parenthesis correction
is preserved inside its explicitly recorded 2533 successor. The
[reviewed history](validation/r61-reviewed-publication-history.json) preserves
separate candidate, admission and composition transitions. Incoming Illusie
work remains queued for its own review.

R52/R53/R54/R55/R56/R57/R58/R59/R60/R61 review, correction preparation, builds and visual checks, and current
correction-export tooling and packaging were produced by OpenAI Codex —
GPT-6 Astra, Ultra effort. This attribution concerns the export work, not a new
mathematical or human review of every historical correction; historical evidence
retains its original provenance.

[Two Pursuing Stacks modules](pursuing-stacks/README.md) are separately
readable: categories of elements and a conditional localization criterion;
then the sieve-cutoff contraction, sufficient asphericity criterion, and
abstract homotopy intervals. They contain fifteen statements with proofs
across two six-page readers, each with complete direct LaTeX and a reproducible
source ZIP. This is not a
claim that the whole historical work, or even the received 68-page draft, has
been integrated; it is not yet part of the older cumulative PDFs.

## Reading Stacks in other languages

Separately maintained AI-produced translations offer another route into the
Stacks Project for readers across research communities:

- [Chinese](https://github.com/KokunoYumeto/stacks-zh-hans-cn) · [translation-choice log](https://github.com/KokunoYumeto/stacks-zh-hans-cn/blob/9b1fec35dbf684e7c388eafb31c70a82986d23f2/review/translation-choices/README.md).
- [Japanese](https://github.com/KokunoYumeto/stacks-ja-jp) · [translation-choice log](https://github.com/KokunoYumeto/stacks-ja-jp/blob/72d82226a88909698e7902614e9c2d1f428c9714/review/translation-choices/README.md).
- [Korean](https://github.com/KokunoYumeto/stacks-ko-kr) · [translation-choice log](https://github.com/KokunoYumeto/stacks-ko-kr/blob/d0d0958de85104bb97c08895c4bd78ee14bbee04/review/translation-choices/README.md).

These translations have not received comprehensive expert human review.
Corrections to terminology, meaning, and exposition from knowledgeable readers
are warmly welcome. The linked logs distinguish consulted evidence from
provisional choices and historical records; their present scope is selected
Chapter 11 choices, not every choice throughout Stacks.

These are separate translation editions, not translated versions of every
addition in this AI-draft repository. Translation choices, proposed corrections
to the English source, and new mathematical exposition have separate records.

## Build and check

Start with a theorem above, inspect its proof and dependencies, then compare it with the historical source and the
upstream Stacks text. [Build and validation instructions](VALIDATION.md) and the
[exact current build evidence](validation/README.md) describe the checks; the EGA checkpoints have their own records
([EGA I §6.6.4](validation/ega-i-6.6.4-source-checkpoint-2026-08-31.json),
[§6.6.6–6.6.8](validation/ega-i-6.6.6-6.6.8-integration-validation-2026-09-07.json)).

The inherited build entry point remains:

~~~sh
make pdfs
~~~

The repository integrity check is:

~~~sh
python tools/validate_unified_repository.py --pre-publication
~~~

## Sources and credits

- The [Stacks Project](https://stacks.math.columbia.edu/) by the Stacks project authors (see [CONTRIBUTORS](CONTRIBUTORS)),
  pinned at upstream commit `a04446e57ec1fbc252a871afcec7752fb2807b14`
  ([official snapshot](https://github.com/stacks/stacks-project/tree/a04446e57ec1fbc252a871afcec7752fb2807b14)).
- The editable LaTeX editions of the French-school sources used for the additions:
  - Jean-Pierre Serre, FAC, *Faisceaux algébriques cohérents* (1955): French diplomatic TeX and French/English source
    layers.
  - Alexander Grothendieck, Tôhoku, *Sur quelques points d'algèbre homologique* (1957): LaTeX source package.
  - Jean-Pierre Serre, GAGA, *Géométrie algébrique et géométrie analytique* (1956): French diplomatic TeX.
  - Alexander Grothendieck, FGA, *Fondements de la géométrie algébrique*: [French LaTeX source and provenance package](https://github.com/KokunoYumeto/fga-fr/blob/main/releases/2026-08-30-r1/fga-fr-canon-errata-0001-0017-source-provenance.zip).
  - Alexander Grothendieck and Jean Dieudonné, EGA, *Éléments de géométrie algébrique*: [French LaTeX tree](https://github.com/KokunoYumeto/ega-fr/tree/main/source) and [English edition](https://github.com/KokunoYumeto/ega-en/tree/main/tex).
  - Jean-Louis Verdier, *Des catégories dérivées des catégories abéliennes* (Astérisque 239): editable source package.
  - Luc Illusie, *Complexe cotangent et déformations I*.

  These are independently made transcriptions or editions, not author-produced LaTeX; the integration records
  identify the exact source versions used.

## Rights

The pinned Stacks source and this modified source are distributed under the GNU Free Documentation License 1.2; see
[COPYING](COPYING). Registry metadata and schemas have the separate, narrow rights statement in
[ai-integrated/RIGHTS.md](ai-integrated/RIGHTS.md). The source editions keep their own terms, and linking them implies
no common licensing or endorsement by their original authors.
