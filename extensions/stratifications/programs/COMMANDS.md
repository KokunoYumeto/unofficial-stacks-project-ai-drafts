# Original programs and commands

Run: STACKS_EXT_01. Unless a command says otherwise, the working directory
in the recorded workspace is `/workspace/scratch/9a7f310d8572`, containing
`work/`, `deliverable/` and `tmp/`. In the final ZIP, paths beginning
`deliverable/` refer to its top directory. The input ZIP is required to
recreate `work/`; unchanged supplied sources are deliberately excluded
from the return.

This inventory distinguishes computations, metadata extraction and build
checks. No bounded computation is claimed to prove a universal theorem.
All source-reading attestations refer to the actual reviews, not to a
program's ability to read bytes or extract labels.

## Mathematical computations

### Completed descent and nilpotence identities

```bash
python3 deliverable/programs/check_descent_identities.py \
  > deliverable/outputs/descent_identities.json
```

The original program checks the formal contracting-homotopy identity,
finite monomial nilpotence bounds, Frobenius binomial identities and
monomial division. Its output states the finite ranges. The chapter
contains the universal arguments.

### Independent counterexample reconstruction

```bash
python3 deliverable/programs/independent_counterexample_checks.py \
  > deliverable/programs/outputs/independent_counterexample_checks.json
```

This was written before reading the manuscript's examples. It checks
four transition levels for primes 2, 3, 5, 7 and 11 in exact finite
square-zero coefficient models. It checks lift independence, eventual
compatibility, the nonzero test value, zero restriction and the unit
inverse. The infinitely compatible crystal is proved algebraically in
`reviews/independent_counterexamples.md`.

### Node, cusp and two detecting thickenings

```bash
python3 deliverable/programs/node_cusp_counterexample_checks.py \
  > deliverable/programs/outputs/node_cusp_counterexample_checks.json
```

This later program checks bounded nodal linearity cases, the cusp
semigroup calculation and the detecting tests defined by `q^2` and
`q^p`. It passed for primes 2, 3, 5, 7 and 11. Its review explains why the
identities hold outside the tested ranges and why the two detecting
tests agree at p=2.

### Separate Frobenius/cusp worker's computations

The worker recorded this command from the deliverable directory:

```bash
python programs/frobenius_and_cusp_checks.py \
  > program_outputs/frobenius_and_cusp_checks.json
```

It checks finite nilpotence bounds, cusp exponent identities, nodal
splitting and finite polynomial examples. See
`reviews/targeted_frobenius_cusps.md` for the checked ranges and the
separation between these computations and the universal proofs.

## Initial inventory and source receipts

### Initial thirteen-item crosswalk

```bash
python3 deliverable/programs/prepare_units.py \
  > deliverable/outputs/prepare_units.txt
```

The program reads the supplied statement, source-map and index tables
and creates the initial `UNITS.tsv`. Later proof and placement reviews
update that table. Rerun this initialisation only in a separate working
copy, since it would replace the completed table with its initial state.

### Core source receipts

```bash
python3 deliverable/programs/create_core_source_receipts.py \
  > deliverable/programs/output/core_source_receipts.stdout
```

The program writes metadata, hashes and locators to
`reviews/core_source_receipts.json`, and the identified source correction
to `reviews/core_stacks_errata.tsv`. The reviewer's actual statement and
proof readings are described in the records. The program exports no
source-text extraction.

### Frobenius/cusp source receipts

The recorded receipt pass used the worker's intermediate chapter
fragment:

```bash
python deliverable/programs/source_receipts_frobenius.py \
  --stacks work/stacks \
  --chapter tmp/fragments/frobenius.tex \
  --output deliverable/reviews/SOURCE_RECEIPTS_FROBENIUS.json \
  > deliverable/program_outputs/source_receipts_frobenius.json
```

Its output identifies 14 source units actually read by that worker.
The fragment is a scratch authoring intermediate; the delivered chapter
and the final consolidated audit determine the release's complete
reference set. This historical command is recorded as such, rather than
being described as a final whole-chapter audit.

### Assembled Frobenius/cusp citation coverage

The worker confirmed this exact command from the workspace root:

```bash
python deliverable/programs/verify_frobenius_citation_receipts.py \
  --chapter deliverable/chapter/stratifications.tex \
  --bibliography deliverable/chapter/stratifications.bib \
  --stacks work/stacks \
  --receipts deliverable/reviews/SOURCE_RECEIPTS_FROBENIUS.json \
  --published-receipts deliverable/reviews/SOURCE_RECEIPTS_FROBENIUS_PUBLISHED.json \
  --source-root work \
  > deliverable/program_outputs/frobenius_citation_receipts_verification.json
```

This checks the assembled section's actual labels, source/tag/block hashes,
all six bibliography keys, and the supplied published-source identities.
The mathematical scope audit is recorded separately in
`reviews/bibliography_frobenius_scope_audit.md`; the script alone does not
prove the mathematics.

## Integration and the chapter build

### Register and install the extension

```bash
python3 deliverable/programs/integrate_chapter.py \
  work/stacks deliverable/chapter \
  > deliverable/outputs/integration.json
```

The same command was rerun after chapter edits, with output recorded as
`outputs/integration_final.json`. It copies the chapter and its own
bibliography, changes only registration/build files, writes the changed
chapter list and records the integration patch. It does not change
mathematical Stacks source or assign tags.

After the visual review found the duplicated chapter-list number 65, the
integration program was corrected to recompute all group resets from the
preceding item count. The exact correction pass was:

```bash
python3 deliverable/programs/integrate_chapter.py \
  work/stacks deliverable/chapter \
  --baseline-zip upload/STACKS_EXT_01.zip \
  > deliverable/outputs/integration_numbering_fix.json
```

It changed the six resets after the inserted chapter, preserved CRLF,
and produced 118 consecutively numbered items. The optional original-ZIP
argument regenerates a complete baseline integration patch without
extracting any source file. The program also avoids recopying identical
chapter and bibliography bytes. This is an extension integration repair,
not a Stacks erratum.

The exact successful chapter target and portable command forms are in
`chapter/BUILD.md`. The first chapter build produced the PDF and resolved
all final-pass references, but exposed two overfull paragraphs. After
those paragraphs were edited, the second Makefile build produced an
18-page PDF with a clean final chapter log. The full aggregate Makefile
logs remain in scratch because they also include compilation output
from supplied chapters; the final metadata and QA summaries record the
relevant results without redistributing source excerpts.

### Bootstrap the local TeX search environment

```bash
python3 deliverable/programs/bootstrap_tex_environment.py \
  /workspace/scratch/9a7f310d8572/tmp/tex-environment
```

Output receipt: `programs/outputs/tex_bootstrap_receipt.json`.
This creates a local pdflatex format, environment wrapper and a scratch
font map from installed dependencies. The map contents and format
binary are not returned. The output reported 876 initial map entries.
A one-page AMS/Latin-Modern/Xy-pic test compiled successfully.

### Makefile-level environment, including BibTeX

```bash
python3 deliverable/programs/run_tex_environment.py \
  /workspace/scratch/9a7f310d8572/tmp/tex-environment -- \
  kpsewhich amsalpha.bst
```

Verified output:

```text
/usr/share/texlive/texmf-dist/bibtex/bst/amscls/amsalpha.bst
```

The same helper runs the final Makefile command with the repaired search
paths inherited by both pdfLaTeX and the Makefile's literal `bibtex`.

### Original Stacks cross-reference auxiliaries

```bash
python3 deliverable/programs/build_stacks_auxiliaries.py \
  --stacks /workspace/scratch/9a7f310d8572/work/stacks \
  --engine /workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local \
  --log /workspace/scratch/9a7f310d8572/tmp/stacks-aux-build-serial.log
```

Output: `programs/outputs/stacks_aux_serial_build.json`.
The serial run succeeded in 572.448 seconds with 115 original `.aux`
files and 115 completed `.foo` targets.

The first version used `make -j3`, with log
`tmp/stacks-aux-build.log`; it failed when xr-hyper encountered a
partially written auxiliary file. Its exact command and failure status
are preserved in `programs/outputs/stacks_aux_parallel_attempt.json`.
The delivered program uses `-j1` to avoid that race.

## Published-source locator builds

These are source-locator aids, distinct from the chapter build. All
copies of papers, PDFs, logs containing source excerpts and text
extractions remain in scratch. Only original programs, hashes,
qualifications and numeric locators are returned.

### Unmodified-source attempts

```bash
python3 deliverable/programs/build_attached_sources.py \
  --attached /workspace/scratch/9a7f310d8572/work/sources \
  --scratch /workspace/scratch/9a7f310d8572/tmp/source-builds \
  --engine /workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local \
  --select jiang bzn tz yang jmm --passes 2
```

Output: `programs/outputs/source_initial_builds.json`.
Ben-Zvi--Nevins succeeded, producing 25 pages. Initial failures were
missing siunitx for Jiang, mathabx for Tonini--Zhang, pst-node for Yang
and stmaryrd for Jeffries--Mallory--Miller--Pollitz--Quinlan-Gallego.
The optional Yang and JMM builds were not pursued.

The web tool also attempted the official arXiv PDFs for Jiang v1 and
Tonini--Zhang v2. Both attempts returned `DisabledError`; no fetched
PDF bytes or invented download hashes are reported.

### Scratch EC-font outline aliases

```bash
python3 deliverable/programs/add_scratch_ec_outline_aliases.py \
  /workspace/scratch/9a7f310d8572/tmp/tex-environment
```

It added 187 scratch-only aliases, preserving installed EC TFM metrics
while providing installed Latin Modern Type1 outlines. This followed
Jiang's failed microtype auto-expansion with unconfigured scalable EC
outlines. A draft-mode retry had the same error. These aliases are for
literature locator builds and are unnecessary for the Stacks chapter,
which already uses Latin Modern.

### Documented fallback locator builds

```bash
python3 deliverable/programs/build_source_locator_fallbacks.py \
  --attached /workspace/scratch/9a7f310d8572/work/sources \
  --scratch /workspace/scratch/9a7f310d8572/tmp/source-builds \
  --engine /workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local \
  > deliverable/programs/outputs/source_locator_fallback_builds.json
```

The program recopies the original source to scratch, omits the explicitly
listed missing package calls, and runs three engine passes. Jiang's
scratch omission is the unused siunitx package. Tonini--Zhang's are
mathabx, bbm, stmaryrd and mathtext. Their mathematical text is unchanged.
Omitting mathabx can change symbol appearance or metrics, so that PDF is
expressly a locator aid, not an asserted original publisher PDF.

The builds succeeded: Jiang has 46 pages and Tonini--Zhang has 42.
Their exact input hashes, command vectors, omissions, statuses and
scratch-PDF hashes appear in the output receipt.

### Numeric statement starts

```bash
python3 deliverable/programs/inspect_source_locators.py \
  --attached /workspace/scratch/9a7f310d8572/work/sources \
  --scratch /workspace/scratch/9a7f310d8572/tmp/source-builds \
  > deliverable/programs/outputs/source_locators.json
```

This exports only source identities, hashes and numeric locators. The
review `reviews/tex_bootstrap_and_source_locators.md` records the source
scope checks, rendered-page spot checks and all build qualifications.
It does not claim that numeric extraction re-proves a cited theorem.

## Final consolidated validation

The release's final source, record, index and PDF-validation commands are
recorded by the final QA pass. They operate on the final chapter rather
than the historical authoring fragments listed above.

## Final root audit commands

These commands were run from the workspace containing `work/` and
`deliverable/`. When reproducing the records, unpack the supplied source
into `work/` and this release into `deliverable/`; the portable chapter
integration itself accepts arbitrary absolute paths as described in
`chapter/BUILD.md`. None of these commands supplies a fresh human review.

```bash
python3 deliverable/programs/record_source_reads.py > deliverable/outputs/source_read_audit.json
python3 deliverable/programs/reexecute_computations.py > deliverable/outputs/computations_reexecuted.json
python3 deliverable/programs/assemble_records.py > deliverable/outputs/record_assembly.json
pdftoppm -r 105 -png deliverable/chapter/stratifications.pdf tmp/chapter-final-pages/page
python3 deliverable/programs/record_pdf_review.py --image-dir tmp/chapter-final-pages --confirm-reviewed-all-pages > deliverable/outputs/pdf_review_record.json
python3 deliverable/programs/validate_release.py > deliverable/outputs/release_validation_initial.json
python3 deliverable/programs/validate_release.py --require-visual-review > deliverable/outputs/release_validation.json
```

The review-record command was run only after all18 images were explicitly
displayed and inspected. It records that actual assessment and the image
hashes; it is not an image-inspection algorithm. The validation program
checks the association to the final PDF, not the truth of the assessment.

The reexecution receipt records every exact Python command vector, source
hash, return code and output path for all five arithmetic programs. The
additional dual-number multiplication checks the smallest0H82 exponent
erratum. Original worker outputs remain separately available. Final
package creation and hash verification use `package_release.py`; its
receipt is retained in the workspace beside the ZIP.

## Reproduce the historical fragment receipts from the final chapter

The final receipt extractor also accepts the complete chapter, selecting
its Relative Frobenius and Universal Homeomorphisms sections. This run
confirmed that the following output is exactly equal to the14 historical
receipts, so no missing authoring fragment is required to reproduce them.

```bash
python deliverable/programs/source_receipts_frobenius.py --stacks work/stacks --chapter deliverable/chapter/stratifications.tex --output deliverable/outputs/frobenius_source_receipts_regenerated.json > deliverable/outputs/frobenius_source_receipt_regeneration.json
python deliverable/programs/verify_frobenius_citation_receipts.py --chapter deliverable/chapter/stratifications.tex --bibliography deliverable/chapter/stratifications.bib --stacks work/stacks --receipts deliverable/reviews/SOURCE_RECEIPTS_FROBENIUS.json --published-receipts deliverable/reviews/SOURCE_RECEIPTS_FROBENIUS_PUBLISHED.json --source-root work > deliverable/outputs/final_frobenius_citation_receipts_verification.json
python3 deliverable/programs/package_release.py --output STACKS_EXT_01_checkpoint_01.zip
python3 deliverable/programs/package_release.py --output STACKS_EXT_01_final.zip
```

The packaging program records the actual invocation in
`outputs/package_build.json`, includes a SHA256 manifest, and verifies
every archived payload against it and every ZIP CRC. The console archive
checksum is an external transport receipt; it cannot be embedded in the
archive whose own bytes it hashes. The earlier scheduled checkpoint is
immutable and is not copied into the final ZIP.
