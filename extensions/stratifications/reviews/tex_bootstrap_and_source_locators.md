# TeX bootstrap and primary-source locator checks

Run STACKS_EXT_01; worker /root/independent_counterexamples.
Model GPT-6 Astra Pro; inherited effort setting not separately reported.
Work date: 2026-11-27 (Europe/Berlin).

## Environment repair

The installed pdfTeX executable worked, but its usual format search and font
map were not configured. The original program
`programs/bootstrap_tex_environment.py` builds a local `pdflatex.fmt` from
the installed `pdflatex.ini`, uses the installed TeX trees explicitly, and
combines selected installed font maps into a scratch-only `pdftex.map`.
It changes no TeX installation file, attached source, or Stacks statement.
The generated wrapper is:

    /workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local

The bootstrap command actually run was:

    python3 deliverable/programs/bootstrap_tex_environment.py /workspace/scratch/9a7f310d8572/tmp/tex-environment

It succeeded and combined 876 map entries. The receipt is
`programs/outputs/tex_bootstrap_receipt.json`. A one-page test containing
T1 Latin Modern, AMS symbols and an Xy-pic square compiled successfully.
The installed map contents, format binary and the test PDF stay in scratch;
they are not part of the returned ZIP.

## Initial source builds

The original `programs/build_attached_sources.py` copies source files only
to scratch and invokes the local engine. The attached originals are never
edited. The command was:

    python3 deliverable/programs/build_attached_sources.py --attached /workspace/scratch/9a7f310d8572/work/sources --scratch /workspace/scratch/9a7f310d8572/tmp/source-builds --engine /workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local --select jiang bzn tz yang jmm --passes 2

The exact command vectors, original source hashes and outcomes are in
`programs/outputs/source_initial_builds.json`.

* Ben-Zvi--Nevins compiled unmodified, with 25 pages.
* Jiang was blocked by missing `siunitx.sty`.
* Tonini--Zhang was blocked by missing `mathabx.sty`.
* Yang was blocked by missing `pst-node.sty`.
* Jeffries--Mallory--Miller--Pollitz--Quinlan-Gallego was blocked by missing
  `stmaryrd.sty`.

No replacement mathematical statements were inferred from a failed build.
The last two builds were not pursued, since the chapter need not use those
contextual sources.

Official arXiv PDF retrieval was also attempted at
`https://arxiv.org/pdf/2303.16083v1` and
`https://arxiv.org/pdf/1605.01332v2`. The web tool returned `DisabledError`
for both, so no external PDF bytes were fetched or assigned a hash.

## Documented locator-build fallbacks

Jiang does not call any of the ordinary siunitx commands in the attached
source. Omitting that package in a scratch copy let compilation proceed,
but auto-expansion then required scalable outlines for the installed EC
text metrics. The separate program
`programs/add_scratch_ec_outline_aliases.py` maps the existing EC TFM names
to installed Latin Modern Type1 outlines. It does not change the TFM
metrics or text sizes. The command was:

    python3 deliverable/programs/add_scratch_ec_outline_aliases.py /workspace/scratch/9a7f310d8572/tmp/tex-environment

It added 187 scratch-only aliases. The generated alias map is not returned.

The reproducible fallback program
`programs/build_source_locator_fallbacks.py` then copies the originals to
scratch anew, removes the declared missing package calls, and runs three
passes of the engine for each paper. The command was:

    python3 deliverable/programs/build_source_locator_fallbacks.py --attached /workspace/scratch/9a7f310d8572/work/sources --scratch /workspace/scratch/9a7f310d8572/tmp/source-builds --engine /workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local

Jiang's sole source omission is siunitx. Tonini--Zhang's omissions are
mathabx, bbm, stmaryrd and mathtext. The mathematical text is untouched.
The Tonini--Zhang build is explicitly a locator aid: omitting mathabx can
change mathematical glyph appearance or widths, so this PDF is not
claimed to be the original publisher or arXiv PDF. Its observed target
page locators agree with the ranges in the attached manuscript.

Both builds succeeded through three passes: Jiang has 46 pages and
Tonini--Zhang has 42 pages. Their input hashes, omitted-package lists,
command vectors, exit statuses and generated-PDF hashes are in
`programs/outputs/source_locator_fallback_builds.json`.

## Numeric locators read from the generated source PDFs

The original `programs/inspect_source_locators.py` locates statement starts
by their printed headings and exports no source text. The exact command was:

    python3 deliverable/programs/inspect_source_locators.py --attached /workspace/scratch/9a7f310d8572/work/sources --scratch /workspace/scratch/9a7f310d8572/tmp/source-builds

The complete hash-and-locator output is
`programs/outputs/source_locators.json`.

| Source | Statement | Statement page | Locator context |
|---|---|---:|---|
| Jiang | Theorem 2.1 | 16 | Derived limit-category description |
| Jiang | Remark 2.4 | 17 | Stratifying interpretation |
| Jiang | Proposition 6.2 | 32 | Formal completion, continuing on page 33 |
| Jiang | Theorem 6.3 | 33 | Derived comparison, proof continues on page 34 |
| Jiang | Theorem B.5 | 44 | Small/big comparison, proof continues on page 45 |
| Ben-Zvi--Nevins | Remark 2.7 | 6 | Tensor products and Hom in the pro-category |
| Ben-Zvi--Nevins | Proposition 2.11 | 7 | Proof continues on page 8 |
| Ben-Zvi--Nevins | Theorem 3.11 | 11 | Arbitrary quasi-coherent module scope, proof on page 12 |
| Ben-Zvi--Nevins | Theorem 4.3 | 14 | Morita equivalence, proof on page 15 |
| Ben-Zvi--Nevins | Remark 4.5 | 16 | Underlying ordinary pullback for left modules |
| Tonini--Zhang | Theorem 6.8 | 22 | Part (4) local-freeness proof on page 25 |
| Tonini--Zhang | Lemma 6.10 | 23 | Nilpotent invariance |
| Tonini--Zhang | Proposition 6.12 | 23 | Diagonal description, proof continues on page 24 |
| Tonini--Zhang | Lemma 6.15 | 25 | Reduction to a finite-type thickening |

This worker checked printed headings, statement scopes and the specifically
discussed conventions, not every published proof in full. The mathematical
proof-dependency reviews are recorded by their assigned reviewers. The
source TeX files remain the mathematical primary evidence; these builds
supply printed numbers and page checks. Jiang page 33 and
Tonini--Zhang page 22 were also rendered and visually inspected. Their
headings, page numbers and formulas are legible.

In Tonini--Zhang's proof of Theorem 6.8(4), page 25, the final citation to
part (2) appears to be a numbering slip: the described perfect-field atlas
supplies part (3)'s hypotheses. The theorem's finite-local-freeness
assertion and the argument through Lemmas 6.10 and 6.15 are clear. This
observation concerns an outside paper, not a Stacks erratum.

## Original Stacks auxiliaries

The program `programs/build_stacks_auxiliaries.py` runs the attached
project's own Makefile. The first attempt used `make -j3`; xr-hyper read
another concurrently written auxiliary file and TeX stopped with
`File ended within \read`. The failed-attempt receipt is
`programs/outputs/stacks_aux_parallel_attempt.json`. This was a build-order
race, with no change to the mathematical sources.

The program was changed to use `make -j1`, so each auxiliary file is
complete before another chapter reads it. The actual retry command was:

    python3 deliverable/programs/build_stacks_auxiliaries.py --stacks /workspace/scratch/9a7f310d8572/work/stacks --engine /workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local --log /workspace/scratch/9a7f310d8572/tmp/stacks-aux-build-serial.log

The serial build completed successfully (exit status 0) in 572.448 seconds.
It left 115 .aux files and 115 completed .foo targets. The exact result is
recorded in `programs/outputs/stacks_aux_serial_build.json`. This
step generates cross-reference auxiliaries for the original chapters;
it is not a claim to have visually reviewed their PDFs. The chapter's
own final build and page-by-page visual review are recorded separately.

## Environment for the final Makefile/BibTeX build

The engine wrapper's environment affects only the engine. The project
Makefile invokes `bibtex` literally, so the whole Makefile process also
needs the repaired search paths. The original helper
`programs/run_tex_environment.py` reads the bootstrap receipt and applies
those variables to an arbitrary child command, including make and its
BibTeX subprocess. Its verification command was:

    python3 deliverable/programs/run_tex_environment.py /workspace/scratch/9a7f310d8572/tmp/tex-environment -- kpsewhich amsalpha.bst

The output was:

    /usr/share/texlive/texmf-dist/bibtex/bst/amscls/amsalpha.bst

For the final chapter, invoke the project's Makefile through that helper,
with the local engine wrapper supplied as FOO_LATEX and PDFLATEX. The
chapter's BUILD.md records the exact successful final invocation.
