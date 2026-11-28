# Literature merge and atomic-index audit

Date: 2026-11-28. Worker: `/root/independent_singular`, GPT-6 Astra Pro, effort setting not exposed. This is a targeted editorial/source-locator audit and reproducible data assembly. It is not an additional independent reproof of every source theorem.

## Inputs actually audited

I read the task prompt, `input/FORMAT.md`, `input/INDEX_FORMAT.md`, all fields of the four source tables, and the affected passages and citations of the integrated chapter. The tables contain 54 root rows, 22 core rows, 15 Frobenius rows, and 25 singular rows: 116 input rows in total. Their exact byte hashes and the chapter hash are recorded in `literature_merge_audit.json`. The last root-table regeneration corrected its unverified URLs and EGA §17 path without changing its mathematical comparisons; the merge uses that regenerated table.

The final map is `LITERATURE.tsv`. Its machine-readable companion is `reviews/outside_results.json`. Every genuine map row has a stable relation ID and one or more atomic external-result IDs. The direction of every comparison is **outside result relative to chapter unit**. The vocabulary is the five types specified in the prompt. The exact original relationship descriptions remain in `relation_detail`; the hypothesis comparison, conclusion comparison, treatment, and source-reader notes are retained.

## Atomic statements and locators

Grouped citations were split into distinct source statements in the inventory. Examples include the separate EGA definitions and propositions, the three SGA descent statements, Berthelot's two propositions and corollary on operators, each named Esnault–Shiho equivalence/functor, Vistoli's two theorems, Fiorot's three theorems, Shiho's definitions and proposition, the two Tonini–Zhang theorem clauses, and the distinct Ben-Zvi–Nevins results. A source statement reused in several chapter units keeps one ID for that source version.

The final narrow locator check read the original-page markers in the attached EGA LaTeX; Berthelot's scanned printed pp. 96–99 and 134–137; the supplied Berthelot–Ogus text for pp. 2.11–2.16 and 6.7–6.10; the published Esnault–Shiho numbered equations; the relevant Vistoli, Fiorot, Shiho, and Liu page headings/statements; the Gieseker definitions on printed pp. 2–3; Katz's formula (5.0.4) on p. 190; Berthelot's 1996 Definition 2.3.1 and Proposition 2.3.2 on pp. 221–223; the Grothendieck de Rham theorems on pp. 95–96; and the Ben-Zvi–Nevins Proposition 2.11 passage. Illusie's printed p. 55 was rendered and visually checked to locate the proper-smooth comparison in §2.3. These checks fix atomic addresses; they do not replace the original readers' separately documented proof checks.

The inventory distinguishes a statement's printed page from the extent of its proof and from a setup passage. It does not replace manuscript pagination by guessed journal pagination. In particular, the Tonini–Zhang, Ben-Zvi–Nevins, dos Santos, Fiorot, Vistoli, Jiang, and Berthelot 2010 locators retain the actually inspected versions. Langer–Zhang, Liu, Yang, and Jeffries et al. retain their explicit preprint/version qualifications. Source copies and text extracts remain outside the returned folder.

## Corrections and comparison decisions

- The singular table's `BerthelotOgus` alias is normalized to the master bibliography key `BerthelotOgus1978`.
- The EGA formal-smoothness results use `ega4-17-fr.tex`, not the §16 file. The exact §16 results retain their §16 path.
- Unverified archival, publisher, and bibliographical URLs are omitted for attached-source-only evidence. A bibliography URL is not treated as a retrieval receipt.
- The repeated BO Proposition 2.11 row for the lifted theorem now describes the **classical smooth proof input**. It no longer copies a comparison about new singular core theorems.
- Both main ordinary comparison theorems have their own explicit Jiang Theorem 6.3 proof-step row, including the affine-local verification of its hypotheses and the additional ordinary passage.
- The full Esnault–Srinivas Proposition 3.3(ii) does not assume reducedness. Its full geometric scope and the chapter's arbitrary-coefficient reduced scope are not nested. The table records the shared reduced finite-type coherent specialization and classifies the full comparison as contextual.
- Grouped source rows with different mathematical roles are split. Definitions or setup passages do not acquire the theorem's specialization relation. In the lifted theorem, Berthelot's Theorem 2.4 has the relation **a generalization of the unit**: the chapter restricts the all-module result to quasi-coherent modules and uses the known smooth crystal/stratification identification. Its setup is contextual; the ordinary comparison and descent remarks are proof inputs. No unqualified `same` relation is assigned to the literal all-module source theorem and the restricted chapter statement.
- Bhatt Lemma 3.11 and Corollary 3.12, for the coherent lifting lemma, are contextual alternative sources: the written proof imports the Stacks completion results. The map does not manufacture a literal dependency on Bhatt from ancestry or an alternative argument.
- The explicit Ben-Zvi–Nevins §3.3 definition of `!`-crystals has its own atom, separate from Proposition 3.14. This was the one omitted source locator found by the final chapter-citation token audit.

The three literature errata have separate source atoms. Ogus's site-definition paragraph is separate from his valid Theorem 4.6. The graded-index display in the proof of Narváez Macarro's Corollary 2.16 is separate from the valid corollary. Bhatt–de Jong's literal Remark 3.9 is identified as the refuted unrestricted algebraic reformulation, with Lemma 2.8, Remark 2.9, and Notation 3.5 as the correctly scoped formal framework. No proof-dependence link is asserted to a false source formulation.

## Coverage and index interpretation

All 46 chapter labels are covered. The phantom section has one `unit-coverage-only` row with empty relation and empty relation ID; it does not manufacture an outside result or mathematical link. Every other unit has genuine source relations. Previously uncovered algebraic units receive their actual, already-read Stacks proof steps, and the invisible-section lemma and characteristic-two witness receive an explicitly contextual comparison with the earlier Tonini–Zhang nonfaithfulness example. The chapter's explicit formulas are not attributed to that predecessor.

The final inventory contains 170 atomic source entries and 182 genuine relations, plus the phantom bookkeeping row, for 183 map rows. The 170 entries include the seven Stacks atoms referenced by this scoped map; the separate index assembly retains the full Stacks dependency inventory. All 98 outside citation occurrences in the integrated chapter pass the source-key and statement-locator coverage audit. Integer-only named theorems and range interiors were also checked in the explicit source specifications, rather than inferred from page numbers.

The index worker was instructed to preserve existing Stacks IDs, use the actual per-unit relation records for credits, and avoid turning the fifth relation type into a proof dependency or a logical reduction. Its shared-question links for contextual results must state that convention explicitly. A historical question is not itself described as a result settling that question.

## Reproduction

Run from the task workspace:

```text
python STACKS_EXT_01_LIBRARY_final/programs/merge_literature.py
```

The exact standard output is retained in `program_outputs/literature_merge_stdout.txt`. The program reads the four audited source tables, applies the explicit atomic/source-role specification, checks all source paths, normalizes the five relation types, checks the 46-unit inventory, audits the chapter's outside citation locators, and writes both deliverables and the JSON audit receipt. Exact duplicates are merged only for the same unit, source, atomic-result set, and relation type; distinct comparison clauses and original source-row IDs are preserved.

This map is exhaustive for the scoped audited corpus, the integrated chapter's credits, and the three recorded errata. It makes no claim to have surveyed every work in the world's literature. The two late source leads were actively pursued before the final freeze. The actual Saavedra Rivano (1972) LNM 265 book was obtained and VI §1.2.1, p. 314, gives the earlier arbitrary-field local-freeness statement; it receives one precise proof-input atom and introduction/section context rows. Bhatt’s standalone unpublished note was not located after both search engines and an author-page attempt, but the full h-descent theorem/proof reproduced with attribution and permission as Langer–Zhang Theorem 2.2, pp. 6–7, was read and mapped contextually. The received-source evidence supersedes the earlier receipt’s discovery-only status; no unavailable standalone theorem is treated as checked. See reviews/last_primary_leads_this_run.md and reviews/corpus_scope_this_run.md.


## Final freeze receipt

Final deterministic run: 2026-11-28T00:18:16.731312+00:00, after the two final primary-source additions and the alternative-source classification correction. Master chapter SHA-256: `422bad353ef7f25dba64593b67af450e448ca9dcde759fdbece6f66d2b2e8564`. LITERATURE.tsv SHA-256: `c146beac3304df16aeb5db2614f3f634be0e7a5b3933196ce746d12013c4a7e3`. Atomic inventory SHA-256: `05b0fde220fdda68cbafd64d00c5c7225a10063e723fe8a83c50d01c337bb34b`.
