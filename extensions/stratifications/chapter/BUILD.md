# Build of the revised chapter

The chapter was built inside the supplied Stacks source at commit `a04446e`,
using that tree's own `Makefile`. The working copy was outside this return.
Only four registration/build files were changed: `Makefile`, `tags/Makefile`,
`preamble.tex`, and `chapters.tex`. The precise changes are in
`integration.patch`; the changed `chapters.tex` is supplied as one file.
The extension has its own bibliography. The original `my.bib`, tag registry,
and all 117 other original top-level TeX files were verified unchanged.
No Stacks tag was minted.

The pinned documentation also mentions `scripts/fix_titles_refs.py`, which
is absent from the supplied tree. Its `scripts/functions.py` obtains the
chapter list dynamically from `Makefile` (function `list_text_files`, lines
197–213); there is no additional hard-coded chapter list to modify there.

## Commands actually run

The working directory was `/workspace/scratch/7f08ef55b6af`. The original
archive had already been extracted once to `input`. The supplied bootstrap
was read and reused from the attachment, without copying it into this return:

```bash
python input/previous/STACKS_EXT_01_final/programs/bootstrap_tex_environment.py /workspace/scratch/7f08ef55b6af/work/tex-runtime
python STACKS_EXT_01_LIBRARY_final/programs/build_chapter.py --input input --work work/stacks
```

The builder ran this exact command in
`/workspace/scratch/7f08ef55b6af/work/stacks`, with the environment recorded by
the bootstrap:

```bash
make -j1 'FOO_LATEX=/workspace/scratch/7f08ef55b6af/work/tex-runtime/pdflatex-local -interaction=nonstopmode -halt-on-error' 'PDFLATEX=/workspace/scratch/7f08ef55b6af/work/tex-runtime/pdflatex-local -interaction=nonstopmode -halt-on-error' stratifications.pdf
```

The project's PDF target itself runs the two final LaTeX passes. The first
invocation populated all external chapter auxiliary files. The same builder
was rerun after integration, after correction of the three overfull lines,
after the clarification of the Tonini–Zhang morphism, and after the final
Saavedra Rivano and Bhatt/Langer–Zhang source-credit revisions. The final
`stratifications.log` and `stratifications.blg` have no undefined reference
or citation, no rerun warning, no BibTeX warning, and no overfull box.

The resulting chapter has 27 pages. Every page of the final delivered PDF
was rendered and visually inspected in nine consecutive three-page sheets.
The complete repeat inspection after the final source-credit revisions
supersedes the earlier render hashes. See
`../reviews/pdf_visual_review_this_run.md`.

## Reproduce from the delivered source

Keep the extracted original attachment as `input` beside this return, then
run the builder above, or supply absolute `--input` and `--work` paths. The
builder creates a separate working copy when needed, applies only its
recorded registration edits, copies this chapter and its bibliography, and
uses the attached bootstrap if no runtime receipt is present. It verifies
unchanged original source files after the build.

Reconstruction of this chapter from the original chapter and the new
revision fragments is also recorded:

```bash
python STACKS_EXT_01_LIBRARY_final/programs/check_reproduction.py --input input --work work/reproduction_trial
```

This runs the integration and final editorial programs in a temporary tree.
It reproduced both delivered `stratifications.tex` and `stratifications.bib`
byte-for-byte. The first check found one unpropagated editorial clarification;
the clarification was integrated, reread, rebuilt, and the check then passed.
The diagnostic diff is retained as execution history, not an outstanding
failure. See `../program_outputs/reproduction.json`.

PDF byte hashes identify the inspected render, not a promise that a later
TeX run will reproduce time-dependent PDF metadata byte-for-byte.

## Output records

- `../program_outputs/build_receipt.json`: exact Makefile command, source
  identity, and unchanged-source checks for the final build.
- `../program_outputs/make.log`: final build output.
- `../program_outputs/make-initial.log`: initial auxiliary-file build output.
- `stratifications.log`, `stratifications.blg`, and `stratifications.bbl`:
  final LaTeX/BibTeX logs and generated bibliography.
- `../program_outputs/tex_environment.json`: the executed bootstrap receipt.
- `../program_outputs/pdf_render_receipt.json`: final page-rendering receipt.
- `../program_outputs/reproduction.json`: exact reconstruction commands and
  comparison hashes.

The supplied sources, downloaded papers, scans, and their extracts are not
included. Their precise reading addresses and fetched-byte hashes are in
the literature map, source manifest, and review receipts.
