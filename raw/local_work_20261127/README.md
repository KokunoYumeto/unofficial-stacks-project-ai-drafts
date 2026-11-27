# Local working copies of the Stacks-format work, as they stood on 27 November 2026

A second collection after [`raw/local_work_20261112/`](../local_work_20261112/README.md). The Stacks-format work of this
repository was made in local git worktrees and build folders. On 27 November 2026 every source file in those folders
was compared by content with every blob on every branch of this repository, with CRLF line endings read as LF (the
Windows checkouts had converted them). This folder holds the files whose content is on no branch: work files that were
never committed or were committed only locally, uncommitted edits, and records. Like the first collection, it is a raw
record of the method, not part of the edition: nothing in it is integrated into the source at the top of this
repository.

## What is here

| Folder | What it was | Branch checked out | What this folder holds |
|---|---|---|---|
| `worktrees/unofficial-ai-stacks-r47-illusie-linear-successor-20260907/` | The worktree of the Illusie Volume I integration, edited until 3 October 2026 | `codex/r48-illusie-corrected-release-20260913` | **The Illusie I drafts beyond that branch:** 30 fragment files in `illusie_volume_I/` that no branch has (about 7,700 lines), with the fragments' `README.md`, `compose.py` and `check.json`; `simplicial.tex` as composed from the fragments (15,520 lines, against 8,417 on that branch; 181 labels only here); the additions to `algebra.tex`, `cotangent.tex`, `defos.tex` and `moduli.tex`; a first pass of EGA coverage (`ega/coverage/`). By the fragments' own README, the source-order ledger reaches Corollary I.3.2.1.10 (printed p. 67) and later Volume I material remains to be processed. |
| `worktrees/unofficial-ai-stacks-ega-6-6-4-r39-20260831/` | The EGA I 6.6.4 worktree in which the errata intake of rounds R40 to R75 was adjudicated, 5-6 September 2026 | `codex/ega-i-6-6-4-hardening-20260831` | The 36 intake adjudication records (`validation/stacks-errata-a04446e-rNN-intake-adjudication-*.json`). All 683 correction ids they name are in [CHANGES_FROM_UPSTREAM.md](../../CHANGES_FROM_UPSTREAM.md); the records are kept for their decisions and deduplication. |
| `ai-stacks-r29-sites-modules-candidate-20260829/` | A prospective errata candidate for `sites-modules.tex` (R29), built outside the registry | not a git checkout | The candidate (22 adjudicated units, 23 operations): its payload `sites-modules.tex`, source map, decisions, adjudications, build records and scripts. Its 23 correction ids are all in CHANGES_FROM_UPSTREAM.md. |
| `ai-stacks-r26-main-integration-20260828/`, `ai-stacks-r26-main-final-20260828/` | The R26 integration and its final check | `codex/r26-integrated-main-20260828`; `codex/r27-modules` | The integration's notes (README, STATUS, ROADMAP, PROVENANCE, VALIDATION) and validation records as they stood then; the R27 candidate's records and a version of the overlay registry. |
| `ai-stacks-qa-worktree/`, `ai-stacks-r16-qa-worktree-20260825/`, `ai-stacks-r17-final-qa-20260825/`, `ai-stacks-r19-*` | Quality-check checkouts of the errata rounds | detached | Build validations of the errata candidates R2, R8, R10 to R19, the R19 unified fixed point, and the EGA overlay candidate `mc-stacks-overlay-ega-integration-v1` (manifest, registry proposal, validation). |
| `worktrees/unofficial-ai-stacks-ega-*` | The EGA I integration, sections 6.5 to 7.1 | their `codex/ega-*` branches | Semantic checkpoints of EGA I 6.5.1 to 6.6.3, the 6.6.4 source checkpoint with its tools and tests, the EGA README and a test of the 7.1 worktree, the R24 release receipt. |
| `worktrees/unofficial-ai-stacks-r32-*`, `-r33-*`, `-r39-composition-*`, `-r40-r47-ega-6-6-5-*`, `-r47-illusie-repro-*`, `unofficial-stacks-r48-build-a-*`, `stacks-errata-r50-spaces-limits-*` | Builds and reproductions of rounds R32 to R50 | as in MANIFEST.tsv | Their build and reproducibility records, two lease registries, and the unified-repository validator. `worktrees/unofficial-ai-stacks-r40-r47-ega-6-6-5-20260906/ai-integrated/registry/leases.json` does not parse as JSON; neither does the original. |
| `ai-integrated-stacks-r26-release-20260828/`, `-r27-`, `-r28-` | Release receipts | none | README, RELEASE.json and SHA256SUMS.txt of releases R26, R27 and R28. |

[MANIFEST.tsv](MANIFEST.tsv) lists every file with its kind (a modified tracked file or an untracked file of the branch
the folder had checked out, or a file of a folder that is not a git checkout), size, SHA-256, the local path it was
copied from, and how it was copied.

## What was left out

Only our own work files are here, as in the first collection. Left out, counted by folder and reason in
[LEFT_OUT.tsv](LEFT_OUT.tsv): 874 lock files of the TeX build guard; 97 git worktree pointers (each holds a local
path); 95 build outputs (bibliographies, renders, text extracted from PDFs, TeX logs); 51 local notes on folders moved to
other disks; 45 temporary files (readback receipts, scratch scripts, test logs, scope copies of EGA III chapters); 4
files of private evidence; and files with the same content as a file already here. Every other file in these folders
has the same content as a file on some branch of this repository.

Not included either: the course worktrees of the Kerodon-to-Stacks extension, which belong to the open mathematics
courses, not to this edition.

## Notes

- Everything here was written by AI or generated by its scripts, with OpenAI Codex. The Illusie drafts are the work of
  the Codex thread that worked in their folder from 28 September to 10 October 2026, which ran GPT-5.6 Sol at reasoning
  effort ultra (its turn records). The intake adjudications of 5-6 September name no model; the director thread of the
  Stacks work, which worked with their worktree on 5 September, ran GPT-5.6 Sol at reasoning effort ultra on those days.
  The checks and reports are the models' own and have not been reviewed by a person.
- How each file was copied is in MANIFEST.tsv: 121 are byte-identical copies, local paths included; 34 had Windows
  line endings, written here as LF like the rest of this repository; in 33 intake adjudication records the field
  `user_inputs_verbatim` (the task messages sent to the model) is removed and nothing else is changed.
- A defect kept as found: in `illusie_volume_I/derived-nonadditive-functors.tex` (lines 49 and 103) and in the
  composed `simplicial.tex` (lines 13414 and 13468), `{\rm h}` and `{\rm v}` were written with a carriage-return byte
  in place of `\r`, three times in each file.
- The Stacks text is the work of the Stacks project authors (see [CONTRIBUTORS](../../CONTRIBUTORS)). Like the rest of
  this repository, this modified material is distributed under the GNU Free Documentation License 1.2; see
  [COPYING](../../COPYING). The Illusie drafts are statements and proofs written from Luc Illusie, *Complexe cotangent
  et déformations I* (Lecture Notes in Mathematics 239, 1971), as their own README describes them.
