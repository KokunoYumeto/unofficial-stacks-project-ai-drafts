# Scoped corpus and primary-source provenance audit

Date: 28 November 2026 (UTC). Auditor: `/root/independent_singular`, GPT-6 Astra Pro; effort setting not exposed. This is a source-corpus and provenance audit, not a new independent reconstruction of all source theorems and not a distinct-model review. It accompanies `LITERATURE.tsv`, `reviews/outside_results.json`, `reviews/literature_merge_audit.json`, and the source-reader receipts. Actual source reading is credited to the worker who did it; a downloaded file or a bibliographical title is never counted as a theorem check.

## What the attached corpus establishes

The attached `input/library/CATALOGUE.tsv` has 23 data rows, including separate French and English SGA1 source entries. Its descriptions are discovery guidance. The final audit maps exact inspected passages from 22 of those catalogue entries; the remaining entry, Bhatt's 2017 perfectoid lectures, was directly read for its proposed relevance and excluded from the claimed ordinary/PD coefficient comparison for the reason below. Counting the two SGA1 editions as one work gives 22 catalogue work identities, 21 with mapped passages and one with an explicit exclusion. This does not mean that any of those works was read cover to cover.

The attached `input/library/FURTHER_READING.tsv` has 92 entries. It is a discovery list, not a receipt that 92 primary sources were obtained or read. The present deliverable makes no such claim. The exact source results actually used are the 170 atomic statements in `reviews/outside_results.json`, connected to chapter units by 182 genuine literature relations. One additional map row covers the phantom section without a mathematical claim. All 46 chapter units have explicit coverage, and all 98 outside citation occurrences in the final chapter have a source-key and inspected-locator match. These numbers describe the scoped comparison task, not exhaustive coverage of every publication on crystals, descent, or differential operators.

## Catalogue entries: exact received and mapped passages

Printed pagination is used unless a manuscript version is explicitly indicated. The detailed source paths, exact versions, all atomic result labels, comparisons, and reader notes remain in the final literature table and inventory; the following is a compact coverage census.

| Catalogue work | Exact inspected and mapped passages | Scope retained in the chapter |
|---|---|---|
| Gieseker 1975 | Definitions 0.3 and 1.1, pp. 2–3; Theorem 1.3 (Katz), pp. 4–5 | Smooth varieties over an algebraically closed field; finite-rank stratified/Frobenius-divided formulation. |
| dos Santos 2007 | Definition 4, Lemma 6, Theorem 8, author-manuscript pp. 5–8 | Source fixes an algebraically closed field, not merely the perfect-field scope suggested by the catalogue. |
| Berthelot 2010 | §§1.1 and 1.5, manuscript pp. 3 and 5–7; Theorem 2.4, p. 13 | Supplied arXiv v1 conventions. The published 2012 text was additionally checked: §§1.1/1.5, pp. 443–447; Remark 1.11(ii), p. 451; Remark 2.2 and Theorem 2.4, pp. 453–455. |
| Katz 1970 | Formula (5.0.4), p. 190; Theorem 5.1, pp. 190–191 | Cartier descent for a single connection with zero p-curvature, distinguished from infinite division. |
| Seshadri 1959 | Theorems 1 and 2, exposé pp. 6-08–6-10 and 6-14–6-16 | Cartier operation and its precise finite-level application. |
| Katz–Oda 1968 | Setup p. 199; Theorem 1, p. 204 | Smooth Gauss–Manin connection; not a general singular ordinary-crystal equivalence. |
| Ogus 1975 | Theorem 4.6, p. 313; Corollary 4.7, p. 314; Theorem 4.9, Corollary 4.11, Remark 4.12, pp. 315–316; site paragraph before 4.6, p. 313 | Cohomological comparisons with the source's embedding and compatibility qualifications; the site-definition typo is separately recorded. Result 4.9 is a theorem, not a corollary. |
| Grothendieck 1966 | Theorems 1 and 1′, pp. 95–96 | Characteristic-zero de Rham comparison in its stated cohomological setting. |
| Illusie 1976 | §§1.0–2.3, pp. 53–55 | PD definitions and envelopes, crystalline setup, finiteness/base change and proper smooth lifting comparison; these are separate source atoms. |
| Berthelot 1974 | II §1.3: Propositions 1.3.3(i), 1.3.7(i), Definition 1.3.6, pp. 96–99; II 4.1.1–4.1.3, pp. 134–136; IV Theorem 1.6.5, p. 247 | Ordinary, PD, hyper-PD, and differential-smoothness hypotheses kept distinct. Relevant scanned pages were visually inspected. |
| Berthelot–Ogus 1978 | Definition 2.10, Proposition 2.11, Theorem 2.15, pp. 2.11–2.20; Proposition 2.16 and Note 2.17, pp. 2.21–2.22; Theorem 6.6 and Corollary 6.8, pp. 6.7–6.10 | Classical smooth comparisons, general-field local freeness, and the precisely scoped PD/connection comparison. |
| Berthelot 1996 | §2.1.2, p. 211; Definition 2.3.1 and Proposition 2.3.2, pp. 221–223 | Finite-level operator and PD conventions; not an unrestricted ordinary stratification equivalence. |
| Esnault–Shiho 2018 | Published §1: equation (1.13), p. 2117; equations (1.17)–(1.22), pp. 2119–2120; equations (1.24)–(1.28), pp. 2121–2122; surrounding convention p. 2118 | Published finite-presentation, lifting, ordinary/PD and isocrystal conventions. Earlier supplied wording and numbering are not silently substituted. |
| Bhatt, Completions 2012 | Lemma 3.11, Corollary 3.12, Lemma 3.14, Proposition 3.15, pp. 6–7; Theorem 4.10, pp. 8/11; Corollary 4.19, p. 11; Remark 4.24, Corollary 4.27, Remark 4.28, p. 12; Corollary 4.30, Remark 4.31, Lemma 4.32, p. 13 | Derived/completed statements retain their hypotheses. The two finite-module completion sources are contextual alternatives where the chapter's written proof uses Stacks. |
| Bhatt, p-adic derived de Rham 2012 | Example 3.21, p. 11; Proposition 3.25, p. 12; Theorem 3.27, p. 13 with proof p. 19 | Derived PD/de Rham scope and its restrictions; no ordinary coefficient equivalence inferred. |
| Bhatt–de Jong 2011 | Lemma 2.8 and Remark 2.9, p. 4; Theorem 3.2, p. 7; Notation 3.5 and Theorem 3.6, p. 8; Remark 3.9, p. 9 | The correct formal and topologically quasi-nilpotent framework is retained. The unrestricted literal algebraic formulation in Remark 3.9 is separately refuted, not used as a proof input. |
| Bhatt 2017 lectures | §6.1, printed pp. 40–43 (PDF 41–44), directly read; no outside-result atom | Excluded from the proposed ordinary-versus-PD coefficient comparison. See the precise explanation below. |
| Narváez Macarro 2009 | Theorem 2.14, p. 3008; Corollary 2.16 and proof, p. 3009 | Differential smoothness and the relevant operator construction; the graded-index typo is a separate erratum atom. |
| Fiorot 2011 | arXiv: 0710.0448v1, Theorem 2.10, pp. 5–6; Theorem 5.6, pp. 12–14; Theorem 6.2, p. 15 | Smooth separated finite-type schemes over C with pro-coefficients/differential complexes; no nonsmooth theorem is credited. |
| Vistoli 2005 | arXiv:math/0412512v4, Theorems 4.21 and 4.23, manuscript pp. 84–86 | Descent in the source's stated categories and topology. Manuscript page numbers are not presented as book page numbers. |
| SGA1, supplied French edition | ExposéVIII, Theorem 1.1 and Corollaries 1.2–1.3, original p. 196 | Faithfully flat descent; retained as the same source work as the English edition. |
| EGA, supplied French LaTeX edition | IV 16.1.2, pp. 5–6; IV 16.3.1–16.3.4, pp. 14–15; IV 16.8.4, p. 41; IV 16.10.1–16.10.2, pp. 51–52; IV 17.1.1/17.1.6, pp. 56–59 | Diagonals, principal parts, operators, differential smoothness, and formal smoothness at their exact definitions/hypotheses. Original page markers were read; no archival-scan inspection is claimed. |
| SGA1, supplied English edition | ExposéVIII, Theorem 1.1 and Corollaries 1.2–1.3, original p. 196 | Edition alignment and the same descent results; not counted as a second mathematical theorem. |

## Corrections to the catalogue and earlier dossier pointers

**Bhatt 2017.** The supplied perfectoid lectures, §6.1, printed pp. 40–43, construct and review the cotangent complex; Theorem 6.1.3 treats infinitesimal invariance of formally étale flat algebras, Proposition 6.1.4 treats relatively perfect maps, and the following discussion treats complete liftings and Witt vectors. This is relevant background for deformation/lifting questions. It is not a theorem identifying arbitrary ordinary crystals with PD crystals or their coefficient categories. Root read the passage and this auditor reread those four printed pages directly. The proposed ordinary/PD citation is therefore excluded, with the actual subject and exclusion recorded rather than inferred from the title.

**Fiorot.** The source's geometry is smooth, separated, finite type over C. Its enlargement concerns pro-coefficients and differential complexes. The catalogue phrase suggesting a theorem beyond smooth geometry does not describe the inspected statements. The final table preserves the source's pro-category, geometric hypotheses, and version-specific pagination.

**Esnault–Shiho.** The earlier supplied manuscript calls the crystalline site a subcategory in the relevant ordinary/PD discussion; the published 2018 version, p. 2118, already replaces this with a natural functor. The final chapter follows the published version. Its exact equations, coefficient restrictions, and Frobenius/lifting hypotheses were read in the journal PDF. This is a corrected source-version difference, not a new erratum against the published paper. The earlier dossier's grouped equation pointers do not substitute for the final per-equation source atoms.

**Other scope corrections.** The dos Santos source fixes an algebraically closed ground field. Ogus 4.9 is Theorem 4.9 and its author records an unchecked compatibility; the chapter uses it as cohomological context. The newly received Saavedra book supplies earlier arbitrary-field coherent local-freeness credit than the later Berthelot–Ogus account. These corrections concern exact source scope and attribution, not the validity of the chapter's independently checked main comparison results.

## The two dossier entrypoints

`DOSSIER_CRISTAUX_DESCENTES_dossier.md` has 802 lines. This audit read its entrypoint and reading rules (lines 1–90), and the relevant cote 6–7 discussion (the portions beginning with ordinary infinitesimal construction and principal parts/stratification, including lines 122–147 and 173–192). Those passages are discovery/context evidence: they point to the historical coherent-comparison question, prior research ledger states, ordinary/PD distinctions, Frobenius, cohomological comparisons, and pro-formalization. Their source references were followed to the actual primary passages recorded in the literature map. The complete 802-line dossier is not claimed to have been revalidated in this task, and earlier proof/check labels are not counted as fresh proof checks.

`DOSSIER_DE_RHAM_dossier.md` is only 17 lines. It identifies itself as a working checkpoint, reports prior transcribed-page and certificate work, and explicitly says literature reconciliation and consolidation remain in progress. The companion part files and detailed source evidence it references are not present in this attached entrypoint. Accordingly, this small checkpoint cannot establish that its hundreds of claimed earlier items or any unspecified literature comparison have been independently checked in the present run. It was read completely and used only for that limited provenance purpose.

The precise input hashes and line/row counts are recorded in `reviews/corpus_scope_receipt.json`. No original manuscript ink was re-examined under this corpus audit; the archival note is treated as the supplied transcription, with that limitation already recorded.

## Additional primary sources actually reached

The discovery process did reach primary passages outside the 23 catalogue entries. These include Hartshorne 1975, IV setup p. 88 and Theorem 1.1 p. 89; Shiho 2000, Definitions 3.2.12–3.2.13 and Proposition 3.2.14, pp. 578–580; and Haohao Liu's 2 December 2025 preprint, Lemmas 12.1–12.2 and Corollary 12.3, pp. 52–54, and Theorem 14.1, pp. 58–59. Hartshorne and Liu occur in FURTHER_READING. Jiang's exact-version source is also on that discovery list and was supplied among the principal research sources; its Theorem 6.3 and AppendixB statements were directly audited by the core worker. These are examples of reached, read sources, not evidence that the full discovery list was surveyed.

Other read primary sources include the 1968 Grothendieck chapter; Mesablishvili's pure descent theorem; Ben-Zvi–Nevins on cusps and D-modules; Tonini–Zhang on fibred categories, F-divided invariance, and earlier failures; Esnault–Srinivas 2016, Definition 3.1 and Propositions 3.3(ii)/3.4, pp. 261–262; and the exact supplied Yang and Jeffries et al. preprints. Their statements and coefficient/geometric scope are individually mapped. The published Berthelot 2012 version was obtained in addition to the supplied 2010 source to avoid guessing journal locators. Langer–Zhang remains explicitly a 2025 preprint, not a published theorem source.

### Final primary-source leads: actual resolution

The final check of Langer–Zhang's references identified two material leads. The actual Saavedra Rivano 1972 LNM 265 book was found at a Columbia URL distinct from the short BSMF 1972 article. VI§1.2.1, p. 314, states finite local freeness of coherent stratified modules for schemes locally of finite type over an arbitrary field. The preceding definitions/assumptions on pp. 312–313 and the attribution in the bibliography p. 408 were read; the relevant pages were visually checked. This receives one new atomic result, with a proof-input relation for the field proposition and contextual credit in the section and introduction. It is credited for local freeness, not for the chapter's full singular ordinary-crystal comparison. VI§1.2.2 was read for context but no modern Tannakian conclusion under different conventions was imported.

The separate Bhatt note, *Notes on infinitesimal crystals in characteristic p*, was not obtained after exact-title and author searches with both engines and an author-page access attempt. Langer–Zhang's bibliography gives no URL/date. That unsuccessful retrieval is recorded; no page numbers or direct checks of the inaccessible note are invented. However, its h-descent theorem and proof are reproduced with Bhatt's permission as Langer–Zhang Theorem 2.2, pp. 6–7. Root, core, and this auditor read the full reproduced proof and pp. 5–6 setup. The result concerns finite locally free absolute Frobenius-divided bundles on locally Noetherian F_p-schemes and h-coverings. The chapter's arbitrary-QC relative-Frobenius invariance lemma has a different full scope, so the relation is contextual, without a proof-dependence edge. The deep HLP23 and BS17 inputs are identified as imported inputs, not claimed as independently reproved here.

These outcomes supersede the discovery-only status of the two leads in the earlier singular receipt. They leave no chapter assertion dependent on an unread Bhatt note or on an unreceived Saavedra book. They also do not justify a claim of first-ever priority across all literature.

## Source-byte completeness and reproducibility

The final SOURCE_MANIFEST contains 23 byte entries: 17 distinct independently fetched primary PDF objects and 6 selected supplied-source byte receipts. There are 18 physical PDF reading-copy paths under `work/fetched`, because the Berthelot 2012 PDF was downloaded independently by two workers and the bytes match. The final audit checks every manifest SHA-256 and byte size against the actual file, and every fetched-PDF hash against the manifest. All match. The late Saavedra book is the 23rd manifest entry; before its addition the previous 22 entries all matched, and it was the only newly unmatched download. There was no other fetched-source omission.

A byte manifest is not a reading ledger. Many attached primary texts are used through their supplied paths and the exact source-reader receipts; those attached files are not all duplicated as manifest entries. Conversely, a manifest entry alone does not certify a theorem proof check. The final literature rows distinguish statement reading, surrounding-convention reading, proof reading, independent reconstruction, and contextual citation.

The audit can be repeated from the workspace with:

```text
python STACKS_EXT_01_LIBRARY_final/programs/audit_corpus_scope.py
```

Its exact output is retained at `program_outputs/corpus_scope_stdout.txt`; the full receipt is `reviews/corpus_scope_receipt.json`. Source PDFs, extracted source text, and rendered source pages remain outside the returned deliverable. The report, locators, hashes, and exact comparison records provide the auditable evidence without redistributing the source works.

Final byte-audit receipt time: 2026-11-28T00:21:17.043578+00:00. Source-manifest SHA-256: `1124e27cbf1b97d469eee44a701cb9ba927fdb236a752114734d783d150ece12`.
