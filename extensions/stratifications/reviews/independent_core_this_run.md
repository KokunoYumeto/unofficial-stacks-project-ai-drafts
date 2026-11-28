# Independent core reconstruction: pre-unblinding record

## Receipt and scope

Date of receipt and reconstruction: **2026-11-27**, recorded before consulting the project chapter, the original project paper, intake or earlier reviews. Worker identity: a separate GPT-6 Astra Pro worker of the same model family as the coordinating worker; this is worker independence, not cross-model independence. The exposed interface did not report a numerical reasoning-effort setting. At 23:28:25 UTC the reconstruction below was already formed; this file is the immutable-in-substance record of that independent phase. Subsequent comparisons are to be appended, not silently substituted for this phase.

Sources actually consulted before writing this record:

1. `work/packets/STATEMENTS_ONLY.tex`, in full. This supplied the definitions and target statements, with no project proofs.
2. Andy Jiang, *The Derived Ring of Differential Operators*, arXiv:2303.16083v1 (2023), `input/sources/jiang_2303.16083/report.tex`: introduction and conventions; Theorem labelled `bigtheorem2` and its proof; Section 6 (`cryssec`), including Proposition `closedstackequi`, Theorem `stackequi`, their proofs and the following remark; Appendix `cryss` on finite-type big and small sites, in full. The public PDF at <https://arxiv.org/pdf/2303.16083> was opened to establish the version and printed pagination; no project-authored proof was consulted.
3. The Stacks Project, `input/stacks/algebra.tex`: the end of `lemma-completion-tensor`, `lemma-completion-flat`, `lemma-completion-faithfully-flat`; `input/stacks/more-algebra.tex`: the section `section-derived-completion-noetherian` through `lemma-derived-completion-tensor-finite`. A search also returned and an overly broad source read exposed the formal-gluing discussion around `theorem-formal-glueing`; it was not used in the proof. `input/stacks/tags/tags` was searched solely to recover stable tags.
4. Bhargav Bhatt, *Completions and derived de Rham cohomology*, arXiv:1207.6193v1, public PDF at <https://arxiv.org/pdf/1207.6193>: the tool-exposed first two printed pages (abstract, introduction and conventions only).
5. Bhargav Bhatt, *p-adic derived de Rham cohomology*, arXiv:1204.6560v1, public PDF at <https://arxiv.org/pdf/1204.6560>: the tool-exposed first two printed pages (abstract and introduction only).

Web search results were used to locate these primary sources. No secondary search-result claim is a proof input. Directory filenames were inventoried to locate primary sources. No file under `input/previous/` or any original project proof, review, intake or another worker's work was read before this record.

## 1. Local conventions and the precise derived input

Use cohomological indexing: a connective object means an object of `D^{≤0}`. Let `R` be Noetherian and `A` a flat finitely presented `R`-algebra. All tensor powers of `A` over `R` are therefore ordinary rings and agree with the corresponding derived tensor powers. Put

\[
A_q=A^{\otimes_R(q+1)},\qquad K_q=\ker(A_q\longrightarrow A).
\]

The derived input needed, and the only genuinely substantial imported equivalence in this reconstruction, is

\[
\operatorname{Crys}^{\mathrm{der}}_{\mathrm{ft}}(A/R)
\simeq
\lim_{[q]}D(A_q)^{\wedge}_{K_q},
\tag{1}
\]

with transition functors **derived pullback followed by derived completion**, and compatibility with evaluation in degree zero. Here crystals are derived quasi-coherent Cartesian sections on classical finite-type infinitesimal tests. Jiang proves the corresponding supported-diagonal presentation and comparison with the classical finite-type de Rham prestack, using fully derived conventions. Passing between supported and complete modules uses the torsion/completion equivalence. Jiang's result is not, merely by its wording, an equivalence between ordinary crystals and ordinary stratifications. It also does not directly include arbitrary non-Noetherian tests. Both passages must be proved separately below.

The affine map `Spec(A)→Spec(R)` meets Jiang's separated, finite-type, finite Tor-amplitude assumptions. A global nonseparated map can be handled by affine charts once the ordinary constructions are shown compatible with restriction. The exact evaluation compatibility and the torsion/completion transition functors are identified here as the remaining source-check obligation for (1), not as a new theorem proved in this record.

## 2. Independent proof of the completed graph Čech lemma

Let `B` be a Noetherian `R`-algebra, `I⊂B` nilpotent, `C=B/I`, and `a:A→C`. Define `D^q`, `J_q`, `P^q` as in the packet. Include `P^{-1}=B`.

### Flatness and reduction

`D^q` is a finitely presented algebra over `B`, hence Noetherian. It is flat over `B`, because `A` is flat over `R`. The completion map `D^q→P^q` is flat by Noetherian completion. Thus every `P^q` is `B`-flat. Since `IB⊂J_q` and `ID^q` is a finitely generated ideal, exactness of completion on finite `D^q`-modules gives

\[
P^q/IP^q\cong
\widehat{C\otimes_R A^{\otimes_R(q+1)}}_{\bar J_q},
\]

where `\bar J_q` is the kernel of multiplication through `a` to `C`.

### Contraction after reduction

In the reduced augmented cosimplicial algebra there is an extra codegeneracy: evaluate the first `A` factor through `a:A→C`. This sends the graph ideal in degree `q` into the graph ideal in degree `q−1`, so it extends to completions. Its usual identities with the cofaces hold before completion and therefore hold after completion. On the augmented alternating complex this is a contracting homotopy. Tensoring with an arbitrary `C`-module preserves the contraction. Consequently the asserted complex is split exact whenever its coefficient module is killed by `I`.

### Arbitrary coefficients

For an arbitrary `B`-module `N`, filter `N` by the finite chain `N⊃IN⊃⋯⊃I^eN=0`. Each graded piece is a `C`-module. Flatness of every `P^q` makes the associated sequences of augmented complexes termwise exact. Finite induction, using the contraction on the graded pieces, proves exactness of the complex for `N`. No finite generation, separatedness or completeness of `N` is needed. This proves the whole packet lemma, not only the first equalizer assertion.

Moreover `B→P^0` is faithfully flat. It is flat as above, and the surjection `P^0→C` shows that its spectrum covers `Spec(B)`, since `I` is nilpotent.

## 3. Nilpotent reflection without a boundedness assumption

Let `B→C=B/I`, `I^e=0`, and let `L∈D(B)` be completely unbounded.

If `C⊗_B^L L∈D^{≤0}(C)`, then `L∈D^{≤0}(B)`. Indeed, each `Q_r=I^r/I^{r+1}` is a `C`-module, and

\[
Q_r\otimes_B^{\mathbf L}L
\simeq Q_r\otimes_C^{\mathbf L}(C\otimes_B^{\mathbf L}L)
\in D^{\leq0}.
\]

Derived tensor products of a discrete module with a connective complex are connective. Tensor the finitely many exact triangles coming from `0→I^{r+1}→I^r→Q_r→0` with `L`. Induction from `I^e=0` yields the claim for `B⊗_B^L L=L`. No extremal nonzero cohomology group is selected, and no unbounded spectral-sequence convergence is assumed.

If `C⊗_B^L L` is a flat `C`-module in degree zero, then `L` is a flat `B`-module in degree zero. For **every** discrete `B`-module `N`, the finite filtration by `I^rN` has `C`-module quotients. Tensoring each quotient with `L` gives a discrete module because `C⊗_B^L L` is flat. Finite induction gives `N⊗_B^L L∈D^{[0,0]}`. Set `N=B` to see that `L` itself is discrete; varying `N` then proves flatness.

These statements require only nilpotence of `I`, not Noetherianness or finite generation of `I`.

## 4. Lifting an ordinary stratification

Let `M` be either a finite `A`-module or an arbitrary flat `A`-module. For each vertex `i` of `[q]`, set

\[
L_{q,i}=\mathbf L\Lambda_{K_q}(A_q\otimes_{A,i}^{\mathbf L}M).
\]

Because `A_q` is flat over every vertex copy of `A`, the object inside completion is the ordinary module `A_q⊗_{A,i}M`.

* If `M` is finite, this module is finite over the Noetherian ring `A_q`; derived completion is its ordinary completion in degree zero, and equals `\widehat A_q⊗_{A,i}M`.
* If `M` is flat, this module is flat over `A_q`. The formula for derived completion over a Noetherian ring is `Rlim_n(-⊗^L A_q/K_q^n)`. Here all higher Tor groups vanish, and the resulting tower of ordinary quotients has surjective transition maps. Its derived limit is its ordinary limit in degree zero. No claim that completion commutes with an infinite direct sum or arbitrary tensor product is used.

At every finite order the original stratification identifies the corresponding ordinary pullbacks. Taking limits gives isomorphisms `L_{q,i}≅L_{q,j}`. The unit and cocycle identities survive the limit. All relevant objects are discrete in the ambient derived module category, whose mapping spaces between discrete modules are discrete; hence the ordinary identities give all higher coherence data without an additional choice. Completed pullback respects these constructions by its composition law, so they define an object on the right side of (1), and the construction preserves morphisms.

In the finite case it would be wrong to identify every finite quotient derived pullback with its ordinary pullback. Those derived pullbacks may have higher Tor. The argument uses concentration **after completion**, and recovers the finite-order ordinary stratification by applying `H^0` to derived reduction. In the flat case the individual finite-order pullbacks are already discrete.

This proves the lifting lemma assuming the standard formal-diagonal model (1).

## 5. Ordinary coherent crystals: faithfulness and full faithfulness

On a Noetherian small test `Spec(A)↪Spec(B)`, coherent evaluation implies `E_B` is finite: choose lifts of finitely many generators of `E_B/IE_B=M`; the cokernel equals its product by `I`, and nilpotence kills it. The same observation works on a big Noetherian test after replacing `M` by `C⊗_A M`.

For a crystal and the graph thickenings `D^q/J_q^n`, the crystal isomorphisms identify

\[
(D^q/J_q^n)\otimes_B E_B
\simeq (D^q/J_q^n)\otimes_{A,i}E_A.
\]

For coherent evaluation, both sides come from finite modules, so passage to the limit identifies `P^q⊗_B E_B` with `P^q⊗_{A,i}E_A`. This identification is compatible with all cofaces; the compatibility is precisely the restricted ordinary stratification.

### Coherent-target faithfulness, with arbitrary source

If a crystal morphism `u:E→F` has `u_A=0` and `F_A` is finite, then for each `e∈E_B`, its image `u_B(e)` maps to zero on every graph thickening. Since the target is finite, the limit of these images is the image in `P^0⊗_B F_B`; hence that image is zero. Faithful flatness of `B→P^0` implies `u_B(e)=0`. No completion or finite generation of the source is used.

### Fullness for coherent evaluation

Given a map `M→M'` respecting stratifications, the displayed completed identifications yield a map between the two augmented completed Čech diagrams in nonnegative degrees. The cocycle condition gives compatibility with the first two cofaces. The equalizer result of Section 2 therefore supplies a unique `B`-linear map `E_B→F_B`. Under a morphism of tests, both candidate pullbacks become the same map after graph completion; the faithfully flat graph completion of the target test identifies them. Thus these maps are Cartesian and glue. Uniqueness follows from coherent-target faithfulness. This proves full faithfulness on Noetherian small tests and, after Section 7, on all tests.

## 6. Essential surjectivity and flat comparison

Start from a finite stratified `M`. Section 4 and (1) give a derived crystal `L`. On a small test `B→A`, its derived reduction is `M[0]`, so Section 3 makes `L_B` connective even if it is unbounded below. Therefore

\[
E_B=H^0(L_B)
\]

is an ordinary crystal: `H^0(B'⊗_B^L L_B)=B'⊗_B H^0(L_B)` for connective `L_B`. Its evaluation and finite-order stratification are the given ones. Nilpotent Nakayama gives finite values on Noetherian tests. Section 5 supplies the ordinary full faithfulness. Thus the coherent comparison follows, provided the derived input and its evaluation compatibility are checked.

For arbitrary flat stratified `M`, use the same construction. On a small test the derived reduction is flat and discrete. The stronger part of Section 3 makes `L_B` itself flat and discrete, without any finite-generation hypothesis. Conversely, an ordinary flat-valued crystal is already a derived crystal: every derived pullback agrees with the ordinary pullback. The equivalence (1), together with Section 4, therefore gives full faithfulness and essential surjectivity for flat-valued ordinary crystals. Section 7 extends them to arbitrary tests.

For finite locally free coefficients, the reconstructed values are flat and finitely presented, hence finite locally free. This proves the restriction claimed in the flat theorem.

## 7. Enlarging from finitely presented small tests to arbitrary tests

This step is elementary and separate from Jiang's finite-type site. Work affinely, with a fixed finite presentation `A=R[x_1,…,x_d]/K`. A general test is an `R`-algebra `B`, a nilpotent ideal `I`, and `a:A→B/I`. Choose lifts of the images of `x_i` to `B`. If `I^e=0`, the induced map `R[x]→B` kills `K^e`; hence the test maps to the small finitely presented test

\[
\operatorname{Spec}(A)\hookrightarrow\operatorname{Spec}(R[x]/K^e).
\]

Any two such receiving tests admit a common refinement by taking a sufficiently thick nilpotent neighborhood of the diagonal copy of `Spec(A)` in their product. Parallel receiving morphisms equalized by the given test admit an equalizing refinement by quotienting by their differences; with arbitrary base `R`, choose finitely many differences corresponding to generators so that the quotient remains finitely presented. These constructions leave the diagonal quotient `A` intact. Their indexing categories are nonempty and cofiltered after the direction is fixed.

Pullback from a receiving small finitely presented test thus defines the extension, independent of choices and functorial; the Cartesian condition is built into the definition. Zariski localization and refinement give descent on nonaffine tests and on affine charts of nonseparated `X`. This yields big/small equivalence and determination by small finitely presented tests with no coefficient finiteness assumption.

Over Noetherian `R`, the ambient ring in the receiving test is Noetherian. A crystal finite there has finitely presented value there, and every arbitrary-test value is its ordinary base change. Thus all arbitrary-test values have finite presentation. Flatness is also preserved by these base changes.

**Proof obligation still requiring careful presentation:** the common-refinement/equalizer argument must explicitly fix the directions of the comma category, retain the original nilpotence exponents on both receiving tests, and localize to a common affine open. The constructions above supply the ingredients, but a terse assertion of “cofinality” without those constructions would be insufficient.

## Independent-phase verdict

No counterexample to either target theorem emerged. There is a coherent proof strategy for their full stated generality, including arbitrary coefficients in the flat theorem and arbitrary classical tests in both. The completed Čech and unbounded nilpotent-reflection steps are proved above without a literature black box. The derived lifting argument is proved from standard Noetherian completion and flatness facts. The substantive imported input is Jiang's derived finite-type comparison, plus the torsion/completion identification; its exact formulation, evaluation compatibility and source pagination still need checking. This record does **not** claim a completely source-verified proof before that check. Bhatt's derived de Rham comparisons have not been used to justify a characteristic-free ordinary-crystal statement.


---

# Post-unblinding verification and final core verdict

Recorded **2026-11-27, 23:36 UTC**, after the preceding independent record was saved and announced to the coordinating worker. SHA-256 of the pre-unblinding file, before this append: `5073e1b96909f9c28595b46258cc228f7dc62e2536a70ce8cb2279b785f2e33d`.

## Sources subsequently read

The core portions of `input/previous/STACKS_EXT_01_final/chapter/stratifications.tex` were read in full, from test enlargement through the flat comparison, together with `input/ours/intake/INTAKE_STACKS_EXT_01_20261127.md`, the corresponding original-paper arguments in `input/ours/paper/main.tex`, `input/FORMAT.md`, `input/INDEX_FORMAT.md`, and the Stacks formatting rules. The earlier review conclusions were not treated as proof evidence. The introduction and field-corollary discussion exposed by the adjacent source ranges were also seen; the Tonini–Zhang source audit itself was not assigned to this worker.

The additional primary-source reads are itemized in `core_literature.tsv` and `core_stacks_reads.tsv`. In particular, the torsion/completion proposition, its finite Čech proof mechanism, completion-base-change equivalence, the formal-spectrum result, and the unbounded differential-graded inverse-system comparison were read. Bhatt's two attached source files were read at the exact units recorded in the literature table, with printed pagination checked against their version-1 PDFs.

## Comparison with the existing proofs

1. **Completed graph Čech lemma:** the existing proof and the independently reconstructed proof use the same valid mechanism. Each completed term is flat over `B`; completion commutes with reduction modulo the finitely generated ideal `ID^q`; the graph section after reduction contracts the augmented complex; the nilpotent filtration treats every coefficient module. The original proof correctly avoids interchanging arbitrary tensor products and inverse limits. No correction to the statement or proof is required.
2. **Coherent-target faithfulness:** the existing proof uses local Krull intersection and a faithfully flat local map. The independent proof uses faithful flatness of graph completion. Both are valid with arbitrary source, because only the target must be finite. The nilpotent Nakayama invocation has no circular finite-generation premise: the appropriate version in Stacks Tag 00DV explicitly does not require that premise.
3. **Coherent full faithfulness:** the original use of flat Hom base change is valid for its finitely presented source. The independently reconstructed equalizer-on-values proof is an alternative. The Hom proof has the advantage of reducing the descent of a morphism directly to the completed Čech lemma with coefficient `Hom_B(E_B,F_B)`. Functoriality is detected by faithfully flat graph completion for the source test.
4. **Derived lifting:** both the finite and arbitrary-flat arguments are valid. In the finite case the key statement is discreteness after completion, not flatness of finite principal parts. In the flat case the finite-level modules and their derived transition pullbacks are discrete. The explicit derived-limit calculation added to `core_revision.tex` records why arbitrary rank causes no failure.
5. **Unbounded nilpotent connectivity and flatness:** the original references have the needed conclusions. The independent finite-filtration argument proves them without boundedness assumptions. The intake already notes slips in the printed proof of Tag 0H82; those slips do not refute its statement or the chapter's nilpotent specialization. The flat Tor-amplitude argument in Tag 068V is likewise valid for an arbitrary unbounded input complex.
6. **Arbitrary tests:** the original proof's phrase about increasing orders of polynomial thickenings compresses a correct argument. The revision makes the comparison fully explicit using the product of the actual receiving test rings, then quotienting by a power of the diagonal ideal. This preserves their existing orders. Equalizers are finitely presented because the target algebra has finitely many generators. This is a clarification and strengthening of the presentation, not a theorem refutation.
7. **Global gluing:** affine-local constructions on nonseparated schemes glue by full faithfulness. A big test is first restricted over affine opens of `X` and `S`, then its ambient scheme is covered by affines. Nilpotent closed immersions have the same underlying topological space, so these restrictions are legitimate. No separatedness of `X/S` is silently introduced by invoking Jiang only on affine charts.

## Resolution of the independent phase's remaining source obligations

**Supported versus complete pullback.** If `f:(B,I)→(B',J)` sends `I` into `J`, the cone of `RΓ_I(L)→L` has a finite Čech filtration whose pieces invert nonempty products of generators of `I`. After derived pullback each corresponding image in `J` is invertible. Derived `J`-completion kills all such pieces. Thus

\[
\mathbf L\Lambda_J(B'\otimes_B^{\mathbf L}R\Gamma_I L)
\simeq\mathbf L\Lambda_J(B'\otimes_B^{\mathbf L}L).
\]

The cone of `L→LΛ_I L` has a similar finite filtration by complexes on which one of those products acts invertibly. This verifies composition of completed pullbacks. The finite filtration includes the one-generator localization terms: this is the corrected indexing in the already identified Stacks Tag 0A6W proof slip. There is no unresolved transition-functor gap.

**The formal category and evaluation.** Jiang's Theorem 2.1 and Remark 2.4 supply the enhanced intrinsic stratifying category. Proposition 6.2 identifies finite closed neighbourhoods with derived completion, as also established by Stacks Tags 0H0L and the cited differential-graded inverse-system proposition. Theorem 6.3 constructs the comparison on a test by descent from its reduction; applied to the identity test, this recovers the vertex value. The same construction restricts to the given formal diagonal data. Hence the degree-zero evaluation and ordinary reduction used in both target proofs are compatible with the imported equivalence. The finite-type big/small identification is Appendix B, Theorem B.5. Arbitrary classical tests remain an additional ordinary step, as stated in the chapter.

**No hidden unboundedness restriction in formal completion.** The proof of Stacks `sdga-proposition-derived-complete` was read through its final conservativity argument using Koszul complexes. Its statement concerns the full derived category. Consequently the use for arbitrary flat modules and the later potentially unbounded derived test values does not rely on a bounded version silently upgraded to an unbounded one.

## Exact literature boundary

Jiang's result is derived, on classical finite-type tests, with a separated finite-type finite Tor-amplitude morphism over a classical Noetherian base. The local flat finite-presentation setup meets these assumptions. Ordinary coherent or arbitrary-flat coefficient categories are obtained by the explicit arguments above. The theorem is not being quoted as already stating those ordinary comparisons.

Bhatt's *Completions and derived de Rham cohomology* supplies characteristic-free finite-module completion lemmas, and separately characteristic-zero cohomological comparisons. Corollary 4.30 and Remark 4.31, printed p. 13, address the completed intrinsic diagonal for flat maps of Noetherian Q-schemes, including singular maps. They concern structure-sheaf cohomology, not an equivalence of ordinary coefficient categories. Lemma 4.32 has termwise completeness and flatness hypotheses and is merely a related dévissage argument, not a substitute for the graph Čech lemma with arbitrary coefficients.

Bhatt's *p-adic derived de Rham cohomology* compares derived de Rham with **divided-power** crystalline cohomology. Theorem 3.27, printed p. 13 (proof p. 19), assumes an lci map between flat Z/p^n-algebras. Its Example 3.21 on p. 11 illustrates negative derived de Rham cohomology; it is not a direct statement about the derived test values used here. These sources do not justify replacing ordinary infinitesimal thickenings by PD thickenings or extending a characteristic-zero de Rham identification to arbitrary characteristic.

## Final verdict and integration files

Both `theorem-coherent-comparison` and `theorem-flat-comparison` withstand this independent reconstruction and the subsequent whole-proof comparison in their full stated scope. No narrowing of hypotheses or conclusions is proposed. The proof depends on the explicitly cited derived comparison; its own deep prerequisites have not been independently reproved here, and this audit is not a claim to have verified the entire derived-D-module literature.

`core_revision.tex` supplies original replacement text for test enlargement, the derived-input remark, and the lifting lemma, plus original literature remarks and exact theorem-credit snippets. `core_bibliography.bib` supplies the two additional version-specific entries. The literature table contains 22 source rows; no row claims direct reading of Quillen's or Carlsson's original works. `core_stacks_reads.tsv` is a receipt of the algebra sources actually consulted. No source extracts, source PDFs or copied source proofs were added to the final deliverable tree. This worker performed proof checks and source comparisons, not a formal proof-assistant certification or a different-model review.


---

# Post-comparison read of the six prior core reviews

Recorded **2026-11-27 23:41:51 UTC**. These files were read only after the current
independent reconstruction, original-proof comparison, and proposed revisions
had been completed. They are historical evidence, not additional independent
checks in this run. Exact hashes and scope are in
`prior_core_review_read_receipt.json`.

The six complete files read were `independent_comparison.md`,
`targeted_comparison.md`, `core_secondary_read.md`,
`test_enlargement_edge_cases.md`,
`nilpotent_connectivity_source_review.md`, and `final_revision_review.md`,
all under `input/previous/STACKS_EXT_01_final/reviews/`.

Their relevant findings are consistent with the current core revisions:

- The former independent reconstruction uses a longer smooth-embedding
  enhancement and Tor-detection route for coherent full faithfulness. The
  chapter's direct completed Hom-equalizer route, checked here independently,
  remains sufficient; that alternative reconstruction is not a new premise.
- The prior test-enlargement audit makes the direction of equalizers explicit:
  the equalizing test maps to the source of a parallel pair. Our replacement
  uses that direction and the product of actual receiving test rings, retaining
  their previously fixed orders. The earlier polynomial-order argument is
  valid after raising orders, as its detailed edge-case report explains.
- The secondary read explicitly excluded the supported/complete derived
  transition comparison. The current source verification supplies that check;
  the earlier report is not misrepresented as having checked it.
- The initial targeted review suggested a half-infinite application of Tag
  0H75. The later source review correctly identifies Tag 0H82(1) as the exact
  stated upper-bound result, notes the nilpotence-exponent and finite-endpoint
  proof slips, and gives repairs. The current chapter's explanatory remark and
  the independently supplied finite-filtration proof retain full unbounded
  scope. No theorem correction follows from those printed proof slips.
- The prior field-section editorial issue is to obtain finite presentation of
  all test values from coherent comparison (or nilpotent Nakayama followed by
  enlargement), not from enlargement alone. This is relevant to final global
  attribution, although the field-source audit belongs to the other worker.
- The old final revision review records historical identities and check counts.
  Those identities and counts do not certify the new revision. The current
  build, source-read, and event receipts must be used for this run.

No issue in these six prior reviews requires narrowing either core theorem or
withdrawing any proposed core revision. This historical reading adds no new
independent-reproof event.
