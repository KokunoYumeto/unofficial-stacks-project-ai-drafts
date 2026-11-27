# Build integration and payload-policy review

Run STACKS_EXT_01; reviewer /root/independent_counterexamples.
Model GPT-6 Astra Pro; effort inherited and not separately exposed.
Review snapshot: 2026-11-27 20:10 UTC (21:10 Europe/Berlin).

## Scope

This is a read-only integration and build-metadata review of the current
chapter. It is not a further mathematical re-proof and does not replace
the root reviewer's page-by-page inspection. The reviewer wrote
`chapter/BUILD.md` and `programs/COMMANDS.md`, and did not change the
chapter's mathematical text, registration code or packaging.

## Build result inspected

The second original-Makefile build produced 18 pages. Inspection of the
latest `work/stacks/stratifications.log` found:

- no undefined-reference message;
- no undefined-citation message;
- no overfull box;
- no warning.

Inspection of `stratifications.blg` found six used bibliography entries,
the expected `amsalpha.bst` style and `stratifications.bib` database, and
zero warnings (`warning$ -- 0`).

Snapshot identities:

| File | Bytes | SHA-256 |
|---|---:|---|
| stratifications.tex | 55719 | 7ababaa7b4a330db2300d75c69d467e98af6503fb37b14e4c2993af9825b17f4 |
| stratifications.pdf | 385893 | 71dd9e5d5ea5606fee9704d1f8b3830e37a0ff78564c58585b60b66c317bb77d |
| stratifications.log | 32633 | c29a044eb861d2fae1f40c0d3721943f6e6ecf7e33e51ea66ae7cd1fb2c7eac4 |
| stratifications.blg | 913 | 6dd1a501df0d19118e7f411d230ef43117e621c5781fe0f6a32969b363817230 |

These identify the reviewed build, not any later rebuilt PDF. Later
source changes require the final QA pass to update its own identities.

The aggregate first build log contains expected early unresolved
references, citations and index/licence warnings before later passes.
It also exposed two chapter overfull paragraphs. Those were fixed by
the root author. The latest chapter log, rather than a search across all
historical aggregate output, establishes the clean current result.

## Registration and unchanged-source check

The integration program and patch were read. The chapter is registered
immediately after Crystalline Cohomology in the visible chapter list
and both Makefile lists. The preamble imports its auxiliary references.
The chapter's bibliography is separate, has a Makefile dependency and
has an optional tagged-build copy rule. No tag-assignment code is run.

A byte comparison of every original input ZIP member against its
working copy found exactly four changed supplied files:

1. `stacks/Makefile`
2. `stacks/chapters.tex`
3. `stacks/preamble.tex`
4. `stacks/tags/Makefile`

All are registration or build infrastructure. Every supplied
mathematical source, every supplied outside source and `stacks/my.bib`
remained byte-identical to the input. The Stacks tag registry also
remained unchanged; its SHA-256 is
`c5c7017fb5c50b60295b30801ca1b5bab8f5b379f61b084d8219441938125fcf`.
The proposed Stacks errata are records only and were not applied to the
source tree.

The early ledger's description “only the chapter-registration file”
was flagged to the root reviewer for clarification to registration/build
files, matching the actual four-file integration.

## Current payload-policy check

At the snapshot scan, 60 files were present in `deliverable/`. Hashing
each file and comparing it with every supplied ZIP member found zero
byte-identical supplied files. The scan also found:

- no nested ZIP archives;
- no third-party PDF candidates;
- no symbolic links.

The required changed `chapter/chapters.tex` is deliberately included as
one changed file, as the task specifies. The integration patch contains
only the infrastructure edits and the context needed to review them.
Metadata receipts contain paths, source hashes, numeric locators and
original applicability descriptions, rather than copies of papers.

This scan is not a final ZIP audit: no final archive was created by this
worker, and the root was still completing records and QA. The final
packaging pass should enumerate only the intended deliverable tree and
repeat the source-copy check on the actual archive members.

## Concrete final-packaging risks

The following scratch trees contain supplied or third-party material
and must remain outside any returned ZIP:

- `work/`, including all original Stacks chapters and the supplied papers;
- `tmp/source-builds/`, including copied TeX, generated paper PDFs and
  text extractions;
- `tmp/tex-environment/`, including installed font-map text and format
  binaries;
- aggregate Stacks compilation logs, which contain snippets from the
  supplied source chapters;
- the original uploads and all earlier checkpoint archives.

Only the new chapter PDF belongs in the final chapter directory.
Rendered source-library pages and source-paper PDFs are inspection aids,
not deliverables. The final package should contain the new programs and
metadata summaries, not the installed dependencies they read.

The historical `source_receipts_frobenius.py` pass used an authoring
fragment in scratch. Its command and intermediate scope are stated
honestly in COMMANDS.md; it should not be presented as the final
whole-chapter reference audit. The root's consolidated source and
record audit supplies the final coverage check.

## Source-locator qualifications retained

Ben-Zvi--Nevins compiled unchanged. Jiang and Tonini--Zhang required
scratch-only package omissions and font-outline substitutions documented
in the build review and machine-readable receipts. Their mathematical
TeX text remains the primary supplied source evidence. The generated
locator PDFs are not asserted to be unchanged publisher PDFs, and no
outside PDF was silently substituted. These limitations do not apply
to the final chapter, which builds with the Stacks preamble intact.

## Outcome

The reviewed chapter build has resolved references and citations and
meets the overfull-box requirement. Registration is consistent with the
pinned tree, no mathematical baseline file or tag registry was changed,
and the current deliverable tree contains no unchanged supplied file.
Final page inspection, record completion and the actual archive audit
remain the responsibilities of the final QA and packaging pass.

## Subsequent visual finding: chapter-list offsets

The independent page review subsequently found a defect not detected by
the initial build-log checks: page 17 duplicated chapter-list item 65
because the list's explicit enumeration resets had not been adjusted
after insertion. The root authorized a registration-only repair.
`integrate_chapter.py` now recomputes the resets from preceding items,
preserves CRLF, and supports `--baseline-zip` to regenerate the complete
integration patch. The six offsets after the insertion increase by one,
and the list now has 118 consistently numbered items. The changed list
and complete patch are delivered, with receipt
`outputs/integration_numbering_fix.json`.

This is an extension-integration correction and is not entered as a
Stacks erratum. The final rebuilt PDF and corrected page 17 require
the final QA identity and visual check. See
`reviews/pdf_pages_13_18_review.md` for the detected version's hash and
per-page findings.


## Final build and corrected-list verification

The final chapter PDF inspected by this worker is 18 pages and 385067
bytes, SHA-256
`6490f3a2735ec79bb6d2276733dfe814fe3194d2c81d185167582a6cbf48c70a`.
Its own engine log has no warning, undefined reference/citation or
overfull box; BibTeX reports zero warnings. The successful original
Makefile invocation is recorded in `tmp/chapter-final-make.log` and is
reproduced in `chapter/BUILD.md`. That file now records the actual
105 dpi render setting.

Final pages 13–18 were displayed and checked independently. A fresh
105 dpi render of the current PDF produced PNGs byte-identical to the
six inspected final images. Page 17 now lists chapters consecutively
through 118, with the first post-insertion subject group beginning at
66. No clipping, unresolved symbol or remaining numbering defect was
found. The complete final-version acknowledgement and its scope are in
`reviews/pdf_pages_13_18_review.md`. This worker did not create or
inspect a final ZIP.
