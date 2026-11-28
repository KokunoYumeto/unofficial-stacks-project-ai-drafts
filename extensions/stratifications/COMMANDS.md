# Executed programs and outputs

Run: STACKS_EXT_01_LIBRARY, 28 November 2026 (Europe/Berlin).
Commands below were run from `/workspace/scratch/7f08ef55b6af` unless their
receipt supplies a different working directory. Independent mathematical
reconstructions are prose arguments, not program execution. The finite
programs below corroborate explicit algebra and do not certify the general
category equivalences.

## Finite independent algebra checks

```bash
python STACKS_EXT_01_LIBRARY_final/programs/core_finite_checks_this_run.py
python STACKS_EXT_01_LIBRARY_final/checks/check_frobenius_independent.py
python STACKS_EXT_01_LIBRARY_final/programs/singular_certificates_this_run.py > STACKS_EXT_01_LIBRARY_final/certificates/singular_certificates_this_run.json
```

The first program writes `certificates/core_finite_checks_this_run.json`.
It checks 209 monomials, 209 instances each of d²=0 and hd+dh=1,
1,008 extra-codegeneracy identities, 85 graph-ideal identities, and
1,530 products in eight square-zero nilpotence examples. All passed.

The second writes `checks/frobenius_independent_output.json` and its text
summary. It checks 108 cofinality cases, directly enumerates 1,270 quotient
monomials, checks 140 arbitrary-test nilpotence cases, eight relative-node
splittings over nonreduced bases, and five affine one-Cartier-level examples.
All passed. The affine examples corroborate the one-level/infinite-level
distinction; the chapter's projective-line example has its own complete
Picard-degree proof.

The third checks eight primes, 32 level cases, 160 lift changes,
160 restriction comparisons, and eight cusp ideal witnesses, together
with the explicit basis and square-zero inverse identities. All passed.
The full exact output is the redirected certificate.

## Revision, literature, and records

```bash
python STACKS_EXT_01_LIBRARY_final/programs/root_literature_map.py
python STACKS_EXT_01_LIBRARY_final/programs/integrate_last_credits.py
python STACKS_EXT_01_LIBRARY_final/programs/integrate_revision.py
python STACKS_EXT_01_LIBRARY_final/programs/final_editorial_pass.py
python STACKS_EXT_01_LIBRARY_final/programs/write_root_audits.py
python STACKS_EXT_01_LIBRARY_final/programs/merge_literature.py
python STACKS_EXT_01_LIBRARY_final/programs/assemble_unit_records.py --input input
python STACKS_EXT_01_LIBRARY_final/programs/assemble_index.py
python STACKS_EXT_01_LIBRARY_final/programs/check_index_reproduction.py
python STACKS_EXT_01_LIBRARY_final/programs/audit_corpus_scope.py
python STACKS_EXT_01_LIBRARY_final/programs/check_reproduction.py --input input --work work/reproduction_trial
```

The integration, editorial, source-audit, and reconstruction receipts are
under `program_outputs/`. Revision fragments are our newly written text and
remain under `reviews/` so that the integration can be reproduced. Source
citations and primary-reading statements are authored records; no program
has inferred a mathematical theorem or a source reading from a keyword.

The final literature and index assemblers record their own precise commands
and validation receipts under `program_outputs/` and `reviews/`. They read
the supplied metadata from the original attachment; no unchanged copy of
that metadata is redistributed except the explicitly required carried
check rows and Stacks errata within the final records.

The final record assembler produced 46 unit records and 445 events;
its isolated regeneration reproduced `RECORDS.jsonl`, `UNITS.tsv`,
`CHECK_EVENTS.tsv`, `CHANGES.md`, and the assembly receipt byte for byte.
The index reproduction program copied only its named metadata inputs into
a temporary directory, reran the assembler, and reproduced all six tables
and both index-audit files byte for byte. The exact per-file identities
and program commands are in their JSON receipts. This does not assert
that source readings or mathematical proofs can be automated by those
assembly programs.

## Build and visual verification

```bash
python input/previous/STACKS_EXT_01_final/programs/bootstrap_tex_environment.py /workspace/scratch/7f08ef55b6af/work/tex-runtime
python STACKS_EXT_01_LIBRARY_final/programs/build_chapter.py --input input --work work/stacks
python STACKS_EXT_01_LIBRARY_final/programs/render_pdf_qa.py --output work/final_pdf_qa
```

The exact underlying Makefile invocation, repetition after editorial fixes,
and source-preservation checks are documented in `chapter/BUILD.md`.
The 27 individually rendered page images and their nine layout sheets
remained temporary inspection material. The PDF and the reviewer’s
inspection report are the deliverables; the rendering receipt alone does
not claim visual review.

## Source retrieval and reading

Supplied EGA and SGA sources were read in their attached LaTeX editions.
No scan of either work was downloaded or OCRed. Other source PDFs were
read as text where available and visually where necessary; the Berthelot
and Berthelot–Ogus scan passages were inspected as rendered pages.
Primary-source downloads are fixed by exact addresses and SHA-256 values
in `SOURCE_MANIFEST.json`. Transient extraction and viewing operations
were used for reading, not as mathematical proof programs. No third-party
paper, scan, or text extraction is included in this return.

## Final release validation and packaging

```bash
python STACKS_EXT_01_LIBRARY_final/programs/validate_release.py --input input --work work
python STACKS_EXT_01_LIBRARY_final/programs/package_release.py --checkpoint-sequence 1
python STACKS_EXT_01_LIBRARY_final/programs/package_release.py --final
```

The checkpoint command was executed once, at the first 45-minute due time,
before the final metadata checks. It was not rerun. Its immutable filename,
time, size and SHA-256 are recorded in `LEDGER.md`; its ZIP is not included
in this return. The final command is a separate release operation.

`program_outputs/release_validation.json` contains the full final validator
output; `reviews/release_validation.md` gives the same result in prose.
It validates the frozen source, build evidence, old-row preservation,
exact table schemas, current file hashes, relation/index coverage, source
byte receipts and the absence of unchanged input copies except the
explicitly required carried Stacks errata. The validator's first draft
incorrectly counted repeated renderings of one paper definition as distinct
paper statements; that assertion was corrected to count the 13 distinct
paper labels. No deliverable mathematical statement or metadata mapping
changed as a result.

The packager writes `MANIFEST.sha256` from the exact bytes placed in the ZIP
and verifies ZIP integrity. Its archive receipt is written outside the ZIP
to avoid a self-referential archive checksum. The final delivery message
confirms that packaging and saving succeeded.
