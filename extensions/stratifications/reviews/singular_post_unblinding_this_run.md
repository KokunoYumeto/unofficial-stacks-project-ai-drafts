# Singular units: post-unblinding check and source receipt

Document date: 2026-11-28 Europe/Berlin. Receipt written after 2026-11-27T23:47:07Z UTC. Worker: `/root/independent_singular`, GPT-6 Astra Pro; reasoning-effort setting was not exposed to this worker. This is a same-model independent reconstruction followed by a targeted, unblinded proof and literature check. It is **not** a distinct-model check.

## Independent work and order of access

The first reconstruction used `work/packets/STATEMENTS_ONLY.tex`, without reading the original chapter proofs, earlier reviews, or another worker's proof. Its frozen record is `reviews/independent_cusps_counterexamples_this_run.md`, receipt 2026-11-27T23:26:50Z, SHA256 `623b5de6cf97b7e861c7c00b4691b3c9e1202c727baa8b03e370a2d37a35c44d`.

The separate statement-only reconstruction of `theorem-smooth-lifted-frobenius` was frozen as `reviews/independent_lifted_frobenius_this_run.md`, receipt 2026-11-27T23:41:47Z, SHA256 `794ba812072c727a0400a518e6d4fdcce0b8a4899700f51f993d31bd52b7c241`. Its proof was written before reading the relevant Berthelot source or `reviews/frobenius_revision.tex`. The worker already knew the general source lead and historical context, but was not supplied that proof.

Neither frozen record has been rewritten after unblinding. Their explicit dependencies remain visible. In particular, the first record uses the separately assigned ordinary-crystal/Frobenius-divided comparison and the standard smooth comparison; it does not mislabel a reproof of those dependencies as part of that independent event.

After the first freeze I read the affected original chapter material in `input/previous/STACKS_EXT_01_final/chapter/stratifications.tex`, SHA256 `ffdad28c859394e2dd9bddac535869978adb3e6d7700f9f0cdf86925fc2ba06a`, including the field comparison, both universal-homeomorphism lemmas, the complete cuspidal proposition/proof, the invisible-section lemma/proof, both main counterexamples, and the characteristic-two witness and scope discussion. I also read `input/FORMAT.md` and `input/INDEX_FORMAT.md`.

## Point-by-point mathematical comparison

### Universal-homeomorphism invariance for divided systems

The original proof is correct for arbitrary quasi-coherent coefficients. Surjectivity on spectra and reducedness give the injection `A -> B`. The cited Stacks power result, followed by finitely many algebra generators, gives a single exponent on each affine chart. In characteristic `p`, sums, products, and coefficients preserve the resulting containment `B^(p^N) subset A`. The relative-twist formula `b tensor c -> b^(p^N)c` is compatible with the tensor relation and gives both stated Frobenius factorizations.

The inverse sends a divided system `N` to `Q(N)_r = g_r^*N_(r+N)`. Frobenius naturality supplies its transition maps. Iterating the given division isomorphisms identifies both composites with the original systems, on morphisms as well as objects. No flatness or coefficient finiteness enters this construction. On a nonquasi-compact scheme, this is a local equivalence of categories of systems, and the inverse equivalences glue by full faithfulness. A globally uniform exponent is not assumed.

The independent reconstruction obtained the same inverse. Esnault and Srinivas, Proposition 3.3(ii), is an earlier published coherent-coefficient version. Langer and Zhang, Lemma 2.3, is a later preprint with broader geometric hypotheses and finite-rank coefficients. The revision records both comparisons without conflating these two directions of generality.

### Finite faithfully flat universal-homeomorphism invariance for stratifications

The original descent proof is correct. The kernel-pair diagonal is a nilpotent closed immersion because the morphism is a universal homeomorphism and the schemes under consideration are Noetherian. Restricting the ordinary stratification supplies the fpqc descent datum on the underlying module. For a finite diagonal neighbourhood downstairs, its pullback to `V x V` is again supported on the diagonal and is therefore contained in a sufficiently large finite diagonal neighbourhood upstairs.

The needed compatibility on the double cover is genuinely a four-point calculation. The identity

`epsilon_12 epsilon_24 = epsilon_14 = epsilon_13 epsilon_34`

is precisely the compatibility with the two kernel-pair descent data; it follows from the stratification cocycle on a sufficiently large neighbourhood of the small diagonal. Descent therefore produces the comparison downstairs. Identity, compatibility of levels, triple cocycle, and morphisms are all checked after faithfully flat pullback. This does not require coefficient flatness or finite presentation. The independent proof included this four-point compatibility explicitly.

### Cuspidal comparison and nonpurity

The original Ben-Zvi--Nevins route is sound after the source conventions are stated precisely. Smooth `Y` is regular and reduced; the universal homeomorphism identifies its topological space with the irreducible space of `X`, so `Y` is integral. Finiteness over `X` makes it a variety. The Frobenius-divided invariance and the separately proved ordinary crystal comparison give the crystal equivalence. Ben-Zvi--Nevins give the ordinary stratification equivalence; their Remark 4.5 identifies the left-module functor with ordinary pullback. The smooth comparison and the commuting restriction square then prove the assertion on `X`.

The independent proof found an alternative characteristic-`p` route. A reverse Frobenius map `g:X -> Y_e` is finite: on affine charts `B^(p^e) subset A subset B`, and the finite-type algebra `B` over a perfect field is finite over the Noetherian ring `B^(p^e)`. The intermediate module `A` is consequently finite over that ring. The map is a universal homeomorphism. At corresponding local rings, its target is regular, its source is Cohen--Macaulay, their dimensions agree, and the fibre has dimension zero. Miracle flatness makes `g` finite faithfully flat. The finite-flat stratification lemma and the divided-system lemma then supply both vertical equivalences in the comparison square. The suggested revision includes this as optional; it does not suggest that the original published-result proof is defective.

For the cusp `k[u^2,u^3]`, the normalization `k[u]` is finite with generators `1,u`, has one geometric point in each fibre, and induces no residue-field extension. The hypersurface presentation gives Cohen--Macaulayness. The class of `u^3` is nonzero modulo `(u^2)`, while

`(u^3)^p = (u^2)^p u^p`

and `u^p` belongs to the cusp ring for every prime `p >= 2`. Tensoring Frobenius with the quotient by `(u^2)` therefore kills a nonzero class. This proves nonpurity for every prime, including `p=2`; it is not only a computational observation in several characteristics.

### Invisible sections on every nilpotent test

Both the independent and original proofs define the value on an arbitrary test `U subset T`, not only on one Frobenius thickening. For `b_0=0` and `t^(p^n)b_(n+1)=b_n`, choose a local lift `z` of `x|U` and an exponent with `I^(p^n)=0`. The section is

`z^(p^n) tensor b_n`.

Changing the lift changes `z` by an element killed by its `p^n`-th power. The equation on `U` gives `(z^p-tz)^(p^n)=0`, and the recurrence on `b_n` shows independence of the chosen exponent. These two facts give gluing, compatibility with every map of nilpotent tests, and vanishing on `X` by using `n=0`. They work equally on the small and big classical infinitesimal sites. On `B=R[z]/(z^p-tz)^2`, one can take `n=1` for every prime; the value `z^p tensor b_1` is nonzero in the monic basis of degree below `2p`.

For `C=F_p[t]`, `L=C[t^-1]/C`, and `b_n=[t^-(1+p+...+p^(n-1))]`, all the recurrence equations hold. The first example uses `R=C direct-sum L` with square-zero ideal `L`: every section has square zero, so `1+s` is an automorphism with inverse `1-s`. The structure crystal has rank one on every test. The second example stays over `C` and uses the constant-base crystal with value `O_T tensor_C L`; the same sections form a nonzero crystal map invisible on `X`. This target is neither coherent nor flat. The algebra of `X` is free of rank `p` over the base in both cases, and all fibres are hypersurface complete intersections.

No gap was found in the original all-tests construction. Tonini--Zhang Example 6.16 is an earlier nonfaithfulness example, but its geometric morphism is not locally of finite presentation. It must be credited as a predecessor without identifying it with the present finite-free examples.

## Lifted Frobenius: check after the second freeze

I read the whole new theorem and proof in `reviews/frobenius_revision.tex`, then the supplied Berthelot source and the published 2012 PDF. The exact published passages read were §1.1, pp. 443--444; §1.5, pp. 446--447; §1.10 and Remarks 1.11, p. 451; Theorem 2.1 and Remark 2.2, pp. 453--454; and Corollary 2.3 and Theorem 2.4, pp. 454--455. Example 1.9 on p. 450 was also read. The direct ordinary-stratification alternative is Remarks **1.11(ii)**, not 1.9(ii).

The stated hypotheses match exactly: arbitrary base scheme, nilpotent quasi-coherent ideal containing `p`, a base Frobenius lift, a smooth scheme, and a lifting of relative Frobenius. There is no Noetherian hypothesis, no flatness hypothesis on the base Frobenius lift, and no finiteness or flatness requirement on the modules. Theorem 2.4 preserves the underlying degree-zero module. Its equivalence restricts to quasi-coherent objects because the descent construction in Remark 2.2 is along finite locally free morphisms. Section 1.5 uses ordinary diagonal neighbourhoods for `D^(infinity)`, and distinguishes them from the finite-level PD envelopes.

The final step from ordinary stratifications to crystals on all classical nilpotent tests is the separate smooth formal-lifting argument in the chapter. This is a direct consequence of the published theorem and that smooth comparison, not a new mixed-characteristic theorem. My independently frozen diagonal/kernel-pair proof corroborates it. No remaining defect was identified in the other worker's proof.

## Prior review receipts

The following prior reports were read after the independent reconstruction was frozen. They are received and compared as prior work, not counted as new independent proofs or copied as additional sources.

| Prior report under `input/previous/STACKS_EXT_01_final/reviews/` | SHA256 | Relevant comparison |
|---|---|---|
| `independent_counterexamples.md` | `03275471319e66d4313700b5a171f3634cd2b1a220e5b1a8034c21a2eb95a697` | Earlier all-tests reconstruction and a detecting thickening with exponent `p`; the present `f^2` thickening is sufficient. |
| `targeted_counterexamples_node_cusp.md` | `66456fa17ca80983ea84c2cf6eccc1b964d576a194bbfffc96cb955528b74b7d` | Confirms the smaller detecting thickening, characteristic-two case, relative-node calculation, and cusp ideal witness. |
| `targeted_frobenius_cusps.md` | `978c6de750ba9118bbbfbf0ba138b7273dada06eaa5b44a948527e3b63669f23` | Earlier kernel-pair descent, non-Cartesian transition issue, four-point descent identity, reverse-Frobenius cusp route, and precise coefficient conventions. |
| `final_revision_review.md` | `96fcbb7b55800d29079c38c05dc0618c4e89b1656d637bdf5a4ee28348970f06` | Prior final status, limits of finite certificates, and same-model versus distinct-model distinction. |

The relevant portions of the supplied crystal/descent dossier were also consulted after unblinding, particularly its historical qualified-comparison and coefficient/completion discussion. It is contextual material, not substituted for the primary proofs. A whole-document read of every long dossier is not claimed.

## Primary sources, source bytes, and revisions

`reviews/singular_literature.tsv` has the requested exact eleven-column schema and 24 rows. It records only precise passages actually read, with hypotheses, conclusions, relation, and proposed treatment. `reviews/singular_source_receipt.json` fixes 13 primary PDF/TeX source files by SHA256 and records the exact printed/PDF pages. All downloaded copies, rendered pages, and text extracts remain outside the final output. In particular, the Esnault--Srinivas journal PDF has SHA256 `0bbb7c29f2217f35726b491dfd241250f57346e9370167d15df6e78a69cd3a26`; its Proposition 3.3(ii) is on printed p. 261, PDF p. 8.

The suggested revisions and bibliography are in `reviews/singular_revision.tex` and `reviews/singular_bibliography.bib`. They credit Berthelot--Ogus Note 2.17 before the later Tonini--Zhang theorem and supply the elementary extension from rational closed points to an arbitrary field. They distinguish Ben-Zvi--Nevins' ordinary pro-object convention from their separate `!`-crystal result. They give the prior coherent universal-homeomorphism result and prior nonfaithfulness example their correct scope. Langer--Zhang (2025), Yang's exact supplied version, and Jeffries et al. (2026) are identified as preprints. The derived results are contextual and are not used as ordinary-crystal comparison proofs.

The Jeffries et al. source has a numbered paragraph 2.7, not a titled 'Convention 2.7'; both snippet and table now use 'Paragraph 2.7'. Its bounded derived notation requires finitely generated cohomology. For its Theorems 6.3, 7.1, and 7.2, relevant statements and comparison discussion were read; a complete certification of those long proofs is not claimed.

Result-based searches also found the Bhatt infinitesimal-crystal note cited in Langer--Zhang's introduction, and the older Saavedra Rivano reference there. Their relevant primary text was not obtained/read in this worker's pass. No theorem or priority claim is assigned to either unread lead.

## Stacks source check and inherited erratum

I read the actual Stacks statements and proofs used for the power containment (tag 0CNF), nilpotence in the Noetherian setting (tag 00IM), and miracle flatness (tag 00R4). The adjacent algebra result at 00R5 was also inspected. These checks support the optional alternative cusp proof; the existing chapter can retain its already checked published-result proof.

The nearby Stacks source typo at tag 0EUI, where a displayed homomorphism contains `lambda^2` instead of `lambda^3`, was noticed and compared with the inherited `STACKS_ERRATA.tsv`. It is already recorded there. The inherited file has SHA256 `2d2d9b1b9b11f7b73c5b5100a1aac83c467e0a154f4a35e3c6f03ae9c75e698d`. This is a recheck of an existing erratum, not a new duplicate report, and the defective auxiliary formula is not used in the cusp proof.

## Exact computational corroboration and its limits

The independently written program `programs/singular_certificates_this_run.py` produced `certificates/singular_certificates_this_run.json` with result `PASS`. It uses exact sparse polynomial arithmetic over `F_p[t,z]` and represents the negative-pole module exactly, rather than truncating powers of `t` in a way that would destroy the example. It checks primes `2,3,5,7,11,13,17,19`, 32 second-order level equalities, 160 lift changes, 160 restriction compatibilities, eight cusp ideal witnesses, monic bases, and the square-zero inverse identity. The thickening exponents checked are `2,...,6`.

These are finite corroborations and executable examples. They do not prove the universal quantifiers over every prime or every nilpotent test; those are proved in the mathematical reconstruction. No optional broad computation is needed to complete the proof check.

## Outcome and remaining scope

The assigned singular proofs and both main counterexamples passed the independent reconstruction and subsequent targeted comparison. The new smooth lifted-Frobenius proof passed the separate statement-only reconstruction and post-unblinding source check. No master chapter file was edited by this worker. The suggested source-credit and scope clarifications are ready for integration. Certification of the separately assigned core derived comparison and the full general nonsmooth Frobenius theorem remains with their assigned workers and coordinator; this report does not silently expand its verification scope to those proofs.
