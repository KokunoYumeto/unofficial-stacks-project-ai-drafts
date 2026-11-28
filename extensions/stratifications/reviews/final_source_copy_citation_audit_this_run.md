# Final source-copy and citation-scope audit

Date/time: 2026-11-28T00:26:10.002041+00:00. Auditor: `/root/independent_singular`, GPT-6 Astra Pro, effort not exposed. Separate read-only packaging/source audit; no new mathematical independent reproof or distinct-model review is claimed.

**Result: PASS. No concrete blocker found.** The chapter, bibliography, literature map, and index were not edited.

The audited tree snapshot contained 109 files (10,932,181 bytes), with no symlinks. SHA-256 comparison against all 501 regular files in the unpacked attachment found exactly one unchanged-file match: `STACKS_ERRATA.tsv`, expressly required to be carried forward by the prompt. There are no unchanged source, prior-review, or prior-program files in the returned tree.

The sole PDF is the newly generated 27-page chapter. No source images, source PDFs, source TeX copies, or plain-text source extractions were found. The 6.1MB initial make log was inspected at its beginning, midpoint and end; it is build output, chiefly repeated missing-auxiliary warnings, rather than a source extraction. A further bulk-copy check tested four distributed 160-word normalized signatures from each of 176 distinct source texts against 100 returned text payloads, including the generated PDF text; no target contained two signatures from one source. This complements the exact-byte and file-content checks; it is not presented as a universal plagiarism detector.

The current chapter hash equals the literature audit’s master hash. All 98 outside citation occurrences (36 bibliography keys) still exactly match that audit’s locators and line positions. All 183 TSV rows agree with the atomic JSON map; all 46 chapter units are covered; all 170 atomic results occur in the index; every one of the 182 genuine relation IDs is represented in INDEX_STAGING/LINKS.tsv. The coverage-only row retains no manufactured mathematical link.

Targeted scope inspection confirmed the Saavedra local-freeness credit, the contextual finite-bundle Bhatt/Langer–Zhang h-descent relation, the larger all-module scope of Berthelot 2012 Theorem 2.4, the classical smooth role of BO 2.11, and the absence of proof dependence on the erroneous unrestricted Bhatt–de Jong Remark 3.9. Definition/setup atoms remain separate from theorem roles. Source addresses and hashes identify reading copies outside the returned folder; they do not embed those sources.

## Actual hashes

| File | SHA-256 |
|---|---|
| `chapter/stratifications.tex` | `422bad353ef7f25dba64593b67af450e448ca9dcde759fdbece6f66d2b2e8564` |
| `chapter/stratifications.bib` | `6efee6be9f26f889166f64d499f8b4e0a84299a3d61d641002edfdde768e9467` |
| `chapter/stratifications.pdf` | `7a53eba966ee2b276843e35d7de7fbefb04517c1bb6766cd488e0a6e70d8f7d3` |
| `LITERATURE.tsv` | `c146beac3304df16aeb5db2614f3f634be0e7a5b3933196ce746d12013c4a7e3` |
| `reviews/outside_results.json` | `05b0fde220fdda68cbafd64d00c5c7225a10063e723fe8a83c50d01c337bb34b` |
| `SOURCE_MANIFEST.json` | `1124e27cbf1b97d469eee44a701cb9ba927fdb236a752114734d783d150ece12` |
| `STACKS_ERRATA.tsv` | `2d2d9b1b9b11f7b73c5b5100a1aac83c467e0a154f4a35e3c6f03ae9c75e698d` |
| `INDEX_STAGING/ENTRIES.tsv` | `f8f61923805ad53f5b92d8d5cff3e35d3fce7bd487a650117f11fe08410672b0` |
| `INDEX_STAGING/LINKS.tsv` | `f2af7379ec63840eff6a7810f246c6b8df75afdabe01a17002bbd31b9657a5d8` |

The machine-readable receipt is `reviews/final_source_copy_citation_audit_this_run.json`. Counts describe the snapshot before writing these two new receipt files. This audit concerns the current deliverable tree, not a subsequently created ZIP.
