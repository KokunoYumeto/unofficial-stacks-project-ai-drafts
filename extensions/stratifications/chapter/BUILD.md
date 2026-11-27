# Building Stratifications and Infinitesimal Crystals

This chapter is an extension of the supplied Stacks Project source tree,
identified in the input as commit `a04446e`. Build it inside that tree with
its Makefile. The deliverable does not redistribute the Stacks source or
any of the supplied papers.

## Required inputs and tools

Keep the original `STACKS_EXT_01.zip` available. Its `stacks/` directory
supplies the document class, preamble, original chapter sources,
bibliography infrastructure, scripts and tag registry. Use that pinned
source tree when reproducing the reference numbers and source receipts.
The final ZIP supplies the new chapter, its separate bibliography and the
registration changes.

A normal TeX Live installation needs pdfLaTeX, BibTeX, the AMS classes and
fonts, Latin Modern, Xy-pic, hyperref/xr-hyper and the packages loaded by
the Stacks preamble. GNU Make and Python 3 are also required. Poppler's
`pdfinfo`, `pdftotext` and `pdftoppm` are used for the recorded PDF checks.
The source-locator inspection helper additionally uses PyMuPDF (`fitz`).
No optional package omitted from a literature locator build is omitted
from the chapter or the Stacks preamble.

## Install the extension

In the following commands, start in the unpacked final ZIP and replace
the source path with the location of `stacks/` from the supplied input.
Use an isolated working copy of the pinned tree if it already contains
other work.

```bash
STACKS_EXT_PACKAGE="$PWD"
STACKS_EXT_SOURCE="/absolute/path/to/unpacked-input/stacks"
python3 "$STACKS_EXT_PACKAGE/programs/integrate_chapter.py" \
  "$STACKS_EXT_SOURCE" "$STACKS_EXT_PACKAGE/chapter"
```

The integration program is idempotent. It:

1. Copies `stratifications.tex` and `stratifications.bib` into `stacks/`.
2. Places `stratifications` immediately after `crystalline` in the
   Makefile chapter lists and the visible `chapters.tex` list, and
   recomputes every subsequent enumeration reset from the actual item count.
3. Registers the chapter's external references in `preamble.tex`.
4. Adds the new bibliography dependency and optional tagged-build copy
   rule while keeping `my.bib` unchanged.
5. Writes the changed `chapters.tex` into the deliverable's chapter
   directory and records the registration changes as `integration.patch`.

To regenerate the full integration patch directly against the original
input bytes, pass `--baseline-zip /absolute/path/to/STACKS_EXT_01.zip`.
This optional argument reads only the four registration files from the
archive and writes their changes; it does not extract or return an
unchanged source copy. The supplied patch already records the complete
final integration.

The patch is supplied for review. The integration program is the
reproducible installation route; applying the patch again after running
the program is unnecessary. No original mathematical statement or proof
is edited. The Stacks `tags/tags` file is unchanged, and no new tags are
invented or assigned. Assignment in the edition's own namespace remains
part of its later deduplication process. The modified Stacks registration
files retain their original licence; the new chapter text is CC0-1.0.

The pinned `scripts/functions.py` reads the chapter list from the
Makefile, so it needs no separate edit. The documentation's historical
`fix_titles_refs.py` filename is absent from the supplied tree; no
replacement source file is fabricated.

## Build with a normally configured TeX installation

```bash
cd "$STACKS_EXT_SOURCE"
make -j1 \
  FOO_LATEX='pdflatex -interaction=nonstopmode -halt-on-error' \
  PDFLATEX='pdflatex -interaction=nonstopmode -halt-on-error' \
  stratifications.pdf
```

The single requested target is `stratifications.pdf`. The project's own
rules create the required chapter auxiliaries, run BibTeX for the
extension, and run the final pdfLaTeX passes. They also create the index
and licence auxiliaries required by the chapter list. A fresh build can
therefore take several minutes.

Use a serial initial build. In this run, a parallel first pass let
xr-hyper read another engine's partially written auxiliary file and
failed with `File ended within \read`. The serial Makefile retry
succeeded. First-pass undefined-reference messages are expected before
auxiliaries and the bibliography exist; the final chapter log is the
one checked for resolution.

The bibliography declaration is `\bibliography{stratifications}` with
`amsalpha`. All six cited bibliography entries are in the chapter's own
file. The Stacks `my.bib` is neither replaced nor supplemented in place.

## Local environment fallback used in this run

The available pdfTeX executable initially lacked a working format/font
search setup. The supplied original helper creates the format and font
map only in scratch, using the already installed TeX trees. It makes no
system installation changes and downloads no TeX packages.

For a Debian-style installation with the same installed trees, run:

```bash
STACKS_EXT_RUNTIME="/absolute/path/to/scratch/tex-environment"
python3 "$STACKS_EXT_PACKAGE/programs/bootstrap_tex_environment.py" \
  "$STACKS_EXT_RUNTIME"
STACKS_EXT_ENGINE="$STACKS_EXT_RUNTIME/pdflatex-local"
cd "$STACKS_EXT_SOURCE"
python3 "$STACKS_EXT_PACKAGE/programs/run_tex_environment.py" \
  "$STACKS_EXT_RUNTIME" -- \
  make -j1 \
  "FOO_LATEX=$STACKS_EXT_ENGINE -interaction=nonstopmode -halt-on-error" \
  "PDFLATEX=$STACKS_EXT_ENGINE -interaction=nonstopmode -halt-on-error" \
  stratifications.pdf
```

`run_tex_environment.py` applies the same search environment to Make and
its BibTeX subprocess. Using only the engine wrapper would leave the
Makefile's literal `bibtex` invocation with the original broken search
paths. The helper was checked to resolve the installed `amsalpha.bst`.
The fallback's installed-tree paths are explicit in its source; use the
normal build above on a differently configured installation.

The final successful Makefile invocation in this workspace was:

```bash
cd /workspace/scratch/9a7f310d8572/work/stacks
python3 /workspace/scratch/9a7f310d8572/deliverable/programs/run_tex_environment.py \
  /workspace/scratch/9a7f310d8572/tmp/tex-environment -- \
  make -j1 \
  'FOO_LATEX=/workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local -interaction=nonstopmode -halt-on-error' \
  'PDFLATEX=/workspace/scratch/9a7f310d8572/tmp/tex-environment/pdflatex-local -interaction=nonstopmode -halt-on-error' \
  stratifications.pdf \
  > /workspace/scratch/9a7f310d8572/tmp/chapter-final-make.log 2>&1
```

It produced an 18-page PDF. At the recorded build-metadata check,
`stratifications.log` contained no undefined references, undefined
citations, overfull boxes or warnings. BibTeX used six entries and
reported zero warnings. The mathematical, source, record and visual
checks are documented separately; compilation is not evidence that a
mathematical assertion is true.

## PDF and record checks

The final chapter must pass all of the following checks:

- Every internal and external reference and every citation resolves in
  the final engine log.
- No overfull box exceeds 2 points.
- Every page of the final PDF is rendered and visually inspected.
- The chapter's labels, records, check-event links and index-staging
  locations agree with the final source.
- All supplied mathematical source files and the Stacks tag registry
  remain unchanged.

The rendering commands used for inspection have the form:

```bash
pdfinfo stratifications.pdf
pdftotext -layout stratifications.pdf /absolute/path/to/scratch/chapter.txt
pdftoppm -r 105 -png stratifications.pdf /absolute/path/to/scratch/page
```

Generated page images and text extractions are scratch inspection aids.
The release supplies the chapter PDF, not the rendered source-library
pages or any third-party paper PDFs.

## Computational and source-locator programs

`programs/COMMANDS.md` inventories the original programs, actual command
forms, output paths and failed attempts. The finite computations check
specific algebraic identities and bounded cases. The universal
mathematical statements are justified by their proofs and proof reviews,
not by those finite enumerations.

The literature locator builds have their own limitations. Ben-Zvi--Nevins
compiled from the unmodified attached source. Jiang and Tonini--Zhang
required declared scratch-only missing-package omissions and EC-metric /
Latin-Modern-outline substitutions. The latter PDFs are documented
locator aids; they are not presented as unchanged publisher PDFs.
Those substitutions are unnecessary for this Stacks chapter. See
`reviews/tex_bootstrap_and_source_locators.md` and the associated JSON
receipts for exact changes, hashes and page locators.
