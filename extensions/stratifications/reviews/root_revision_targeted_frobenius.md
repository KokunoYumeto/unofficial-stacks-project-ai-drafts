# Targeted check of the four root comparison remarks

Worker: `/root/independent_frobenius`, GPT-6 Astra Pro; reasoning effort not exposed. Run: `STACKS_EXT_01_LIBRARY`.

This is a **targeted source and logical-scope check**, not a fresh independent reconstruction. The proposed text was read first, then the primary pages listed below were consulted. No master chapter or root revision was edited by this worker. Corrections were sent to the root worker, who applied them; the revised four units and their integrated master text were then checked again.

## Verdict

All four revised units pass this targeted check. The differential-smoothness operator comparison, the ordinary/PD distinctions, the formal-smoothness local-lift construction, and the stated cohomological/pro comparisons have the claimed scope after the recorded wording corrections.

The check concerns the statements used and their hypotheses. It is not a claim to independently reprove every theorem of every cited article or every transitive dependency.

## 1. Differential operators

Target: `remark-differential-operators`.

**Primary readings.** EGA IV (1967), Proposition 16.8.4, p. 41; Definition 16.10.1 and Proposition 16.10.2, pp. 51–52, in the supplied French LaTeX edition. Berthelot (1974), II, Propositions 4.1.1–4.1.2 and Corollary 4.1.3, pp. 134–136, read visually in the supplied primary scan. Berthelot–Ogus (1978), Proposition 2.11, pp. 2.13–2.16, its surrounding setup, and Theorem 2.15, p. 2.20. The statement pages 2.13 and 2.20 were also checked visually. Narváez Macarro (2009), Theorem 2.14, p. 3008, Corollary 2.16 and its proof, p. 3009, together with the article's algebraic setup.

**Check.** EGA's definition is exactly local projectivity of the cotangent module and the symmetric-algebra description of the associated graded diagonal algebra. Local finite type supplies finite generation of the cotangent module. Consequently it is finite locally free, as are its symmetric powers and the successive principal-parts extensions. This justifies the finite-dual argument for arbitrary coefficient modules.

Berthelot's Corollary 4.1.3 explicitly assumes a locally finite type, differentially smooth morphism and an arbitrary structure-sheaf module. It supports ordinary stratifications and the corresponding differential-operator action; it is not limited to finite-rank modules. The ring-action formulation in the revision is legitimate: an action extending the structure-sheaf action preserves differential order by iterated commutators, as also explained in Berthelot–Ogus, Remark 2.13 following the proof. The unit and cocycle of the stratification are recovered using finite duality, composition, and the nilpotence of each principal-parts augmentation ideal.

Differential smoothness is strictly weaker than formal smoothness in this generality. EGA's monomorphism observation supplies examples; an ordinary nontrivial closed immersion need not admit the nilpotent lifts required for crystals. The revision correctly does not infer an ordinary-crystal comparison from differential smoothness.

The Narváez Macarro statements concern a commutative algebra over a commutative base ring, with the relevant derivation or cotangent module projective of finite rank. In the stated scheme setting they apply **locally on affine charts**. The initial wording omitted this localization; the revised wording now includes it. The cited theorem does not establish global Hasse–Schmidt extensions of arbitrary global derivations on a nonaffine scheme.

The integrable-connection conclusion over a Q-scheme is exactly the uniqueness and existence statement in Berthelot–Ogus Theorem 2.15. No positive-characteristic extrapolation is made.

**Recorded corrections.** Define the diagonal ideal as `J=J_1`; qualify Hasse–Schmidt integrability as affine-local. Both were verified in the revised snippet and master.

**Locator refinement.** Proposition 2.11's statement is on pp. 2.13–2.14 and its sketch continues through p. 2.16. The current locator pp. 2.13–2.15 reaches the proposition and is valid, but pp. 2.13–2.16 is preferable if the citation is intended to cover its complete sketch. This is not a mathematical blocker.

## 2. Divided-power comparison

Target: `remark-divided-power-comparison`.

**Primary readings.** Berthelot (1974), II, Definition 1.3.6, pp. 98–99, and surrounding distinction between the ordinary, PD-adic, and hyper-PD groupoids; IV, setup §1.6, p. 242, and Theorem 1.6.5, p. 247, read visually. Berthelot–Ogus, Theorem 6.6 and Corollaries 6.7–6.8, pp. 6.7–6.10. Esnault–Shiho (2018), published §1, pp. 2113–2122, including the source's field, site, finite-presentation, formal-lifting, and operator conventions. Illusie, §§1.0–2.3, pp. 53–55 (the supplied scan uses the exposé page numbering). Bhatt–de Jong (2011), conventions p. 1, Theorem 3.2 p. 7, and Notation 3.5 and Theorem 3.6 p. 8.

**Check.** Berthelot's crystalline comparison uses a specified PD base, local nilpotence of p, and the stated smooth lifting/sub-PD-ideal setup. In the embedding version, the coefficient is evaluated on the PD envelope in a smooth ambient scheme. The equivalence uses integrable quasi-nilpotent connections, or hyper-PD stratifications, and the source does not replace these with arbitrary ordinary stratifications on a singular scheme.

Forgetting divided powers yields restriction of an ordinary crystal whenever the underlying immersion is an admitted ordinary nilpotent test. It is **not an equivalence in general**. The qualification “in general” is necessary: over a Q-base the unique divided powers `gamma_n(x)=x^n/n!` identify the corresponding ordinary and PD nilpotent tests in the compatible setup. The revised sentence now has the needed qualification.

Esnault–Shiho fixes an algebraically closed field of characteristic p and defines the relevant crystal categories using finite presentation. The source's chosen Witt lifting is a **p-adic smooth formal scheme**. Its finite-level ordinary comparison (1.17) is with coherent modules over the full ordinary differential-operator ring; its formal version (1.18) imposes continuity for the completed operator action. Its isocrystal comparisons (1.13) and (1.24)–(1.28) use the respective completed or dagger operator rings and inversion of p. The revision retains the coefficient restriction and now names the formal lifting. The final inversion-of-p sentence is read as concerning these isocrystal statements, not the integral finite-level ordinary comparison.

Bhatt–de Jong works over `Spec(Z_p)` (and also describes the modulo-p-power variant), with divided powers compatible with those of p. Theorem 3.2 applies to arbitrary quasi-coherent PD crystals with p locally nilpotent on the scheme. The completed-envelope calculation in Theorem 3.6 uses the smooth finitely presented ambient embedding of Notation 3.5. The revision only refers to this cohomological calculation and does not claim a broader ordinary coefficient equivalence. Illusie's summarized Witt-base cohomological treatment is cited at its actual scope.

**Recorded corrections.** Add “in general” to the forgetful-functor sentence; specify a p-adic smooth formal Witt lifting. Both are present in the revised snippet and master.

## 3. Formal smoothness and local lifts

Target: `remark-formally-smooth-comparison`.

**Primary readings.** Grothendieck (1968), §4.2, pp. 332–334, in the primary-page text; Berthelot–Ogus (1978), Proposition 2.11 and its proof, pp. 2.13–2.16; EGA IV, Definition 17.1.1 and Remarks 17.1.2, pp. 56–57, in the supplied French edition.

**Check.** Grothendieck's stratifying site is the full subsite of tests admitting local lifts into X. Its special/Cartesian modules correspond to ordinary stratifications; smoothness ensures that every test locally admits a lift. The proposed extension replaces smoothness by the precise nilpotent-lifting property, not by differential smoothness.

On an affine part of a nilpotent test, formal smoothness supplies a lift. For two lifts, the image of the diagonal ideal lies in the nilpotent test ideal, so an ordinary power of the diagonal ideal vanishes on the test; this gives the required finite-neighbourhood factorization. On triples the same argument gives the cocycle. Thus the local pullbacks glue independently of lifts and satisfy the Cartesian comparison for every test morphism. Pullback and gluing preserve quasi-coherence when it is imposed, while no finiteness of the coefficient is necessary. The argument works for arbitrary maps `U→X`, as well as open inclusions, and hence gives both versions of the site. The inverse checks use precisely the same canonical lift comparisons.

No additional Noetherian hypothesis or coefficient-flatness assumption is needed. No correction to the mathematical construction was required.

## 4. Cohomological and pro-object comparisons

Target: `remark-cohomological-and-pro-comparisons`.

**Primary readings.** Grothendieck (1966), Theorems 1 and 1', pp. 95–96. Hartshorne (1975), IV, setup p. 88 and Theorem 1.1 p. 89. Ogus (1975), relevant setup and Theorems 4.5–4.6 p. 313, Corollary 4.7 p. 314, Theorem 4.9 and Corollary 4.11 p. 315. Katz–Oda (1968), opening setup p. 199 and Theorem 1 p. 204. Fiorot's supplied author manuscript arXiv:0710.0448v1, pp. 1–2, Theorem 2.10 pp. 5–6, Theorem 5.6 and proof pp. 12–14, and Definition 6.1/Theorem 6.2 pp. 14–15. Shiho (2000), Definitions 3.2.12–3.2.13 and Proposition 3.2.14 with its proof, pp. 578–580. Liu's December 2, 2025 preprint, title page, Lemmas 12.1–12.2 pp. 52–53, and Theorem 14.1 with proof pp. 58–59.

**Check.** Hartshorne assumes a scheme of finite type over C admitting a closed immersion in a smooth C-scheme. The formal-completion complex is the relevant complex; the assertion does not identify it with the naive Kähler complex of a singular scheme. The revision now states the finite-type and embedding hypotheses explicitly.

Ogus Theorem 4.6 uses a noetherian base, a smooth ambient scheme, and a coherent crystal. The revised text retains the noetherian restriction. Corollary 4.7 assumes a proper scheme over an algebraically closed field with an embedding into a smooth Witt scheme. Theorem 4.9 assumes a smooth proper scheme over a perfect field and a smooth-Witt ambient embedding. These are **embedding hypotheses**, not assertions that the original scheme itself admits a smooth Witt lifting. The revised wording makes this distinction. Ogus explicitly calls one compatibility unchecked in the proof of Theorem 4.9; the chapter accurately says it is not using this assertion as a proof input.

Katz–Oda Theorem 1 supplies the canonical integrable connection under the quoted smoothness hypotheses. It does not itself supply infinite ordinary stratification data in positive characteristic.

Fiorot's coefficient category is a pro-category of coherent modules; tensor products are defined levelwise in that pro-category. Theorem 2.10 is an acyclicity assertion for **induced stratified pro-modules**, now stated explicitly. Theorem 5.6 compares appropriately localized bounded differential complexes and stratified pro-modules. Theorem 6.2 uses smoothness to lift tests locally. None of these statements licenses replacing pro-tensor products by tensor products of arbitrary ordinary inverse limits.

Shiho uses fine log schemes, exact nilpotent log thickenings, and the étale topology. Definition 3.2.13 requires **coherent coefficients**; the formal variant has isocoherent coefficients and formal log smoothness. The revised sentence now names the coefficient restriction. The comparison is not an arbitrary-module singular ordinary-crystal theorem.

Liu's author is **Haohao Liu**, as verified on the primary title page. Theorem 14.1 has the locally finite type hypothesis and the cohomological conclusion quoted. Lemma 12.1 identifies the full site with the intermediate extendable-test site, whereas Lemma 12.2 gives a morphism/retraction involving finite-type tests, not an equivalence of the full sheaf categories with the finite-type-test sheaf category. The revision preserves this distinction.

**Recorded corrections.** Hartshorne finite type/embedding; Ogus noetherian base; Ogus embeddings rather than smooth liftings; Fiorot induced objects; Shiho coherent/isocoherent coefficients. All were verified in the revised snippet and master.

## Source-byte receipts for the two additionally fetched Frobenius sources

The complete primary PDFs were downloaded successfully to scratch at the root worker's request. Their metadata are recorded in `work/fetched/frobenius/manifest.json`; copyrighted source PDFs and text extracts are outside the deliverable directory. The matching statements, hypotheses, and exact printed page ranges were read again from these fetched bytes.

- Berthelot (2012): `work/fetched/frobenius/Berthelot2012.pdf`; 782,695 bytes; SHA-256 `505c5cd003b68b4cf7ad21199e425f93d88cb3b4fc7898556efea223a46acd38`. Exact locators: setup §1.1 pp. 443–444; §1.5 pp. 446–447; Remark 2.2 pp. 453–454; Theorem 2.4 and proof pp. 454–455. The source is the published Bulletin de la Société Mathématique de France 140(3), 441–458, DOI `10.24033/bsmf.2632`.
- Mesablishvili (2000): `work/fetched/frobenius/Mesablishvili2000.pdf`; 102,034 bytes; SHA-256 `cff514f7533a953811732a85d9329c96c705581603871337125119be8f09765c`. Exact locator: Theorem 4, p. 41; supporting mathematical argument pp. 38–41. This is the primary TAC article, vol. 7, no. 3, pp. 38–42, whose last PDF page is journal boilerplate.

The source paths in `reviews/frobenius_literature.tsv` have been changed from scratch web extracts to these exact fetched PDFs. The earlier online primary-source reads remain valid; this later receipt adds reproducible byte identity.

## Final verification receipt

- Completed (UTC): `2026-11-27T23:47:29.680990+00:00`.
- Revised snippet SHA-256: `3e460caf50129d60a37e2a3aa2f7daba9a72447986b9d9a41b08e85a4dc43ed4`.
- Master SHA-256 at this check: `42afd98e76bace1929979acb9c9fd7e630a020f042d873ac6b2c94a2689ae74d`.
- Exact inclusion check: [{"label": "remark-differential-operators", "exact_unit_in_master": true}, {"label": "remark-divided-power-comparison", "exact_unit_in_master": true}, {"label": "remark-formally-smooth-comparison", "exact_unit_in_master": true}, {"label": "remark-cohomological-and-pro-comparisons", "exact_unit_in_master": false}]

The last exact-whole-environment check is false only because the integrated master appends the separate singular worker's Yang/Jeffries derived-comparison paragraph before the closing remark environment. A direct comparison verified that the complete reviewed cohomological/pro body is unchanged and occurs verbatim in the master. That appended paragraph is outside the scope of this targeted report.
