# The integration of our algebraic geometry (in progress)

This folder holds the current state of a pass that takes every result of our algebraic-geometry work (the papers and notes on
Grothendieck's programme, the series, the research runs, the tomes and the results library) into the format of the Stacks project. Each
result is decided: placed in its chapter, merged with the same result stated elsewhere, or dropped as not a result. It is restated in the
Stacks project's terms, given a complete proof, and credited to the literature first: a result that a published work states is credited
to that work at the place, and only a result that no published work states is recorded as new. Errors found on the way are corrected, the
refuted statement kept beside its counterexample and the corrected statement.

**State at the final (7 December 2026, 01:41 UTC):** all 18,063 decisions of the inventory made and all 641 source chapters complete (13,975 results kept, 1,743 merged into the same result elsewhere, 133 dropped as not results, 2,080 outside the subject, 1,340 kept as background); of the kept results, 1,045 are credited to a published work that states them, 366 refine one, and 12,564 were not found stated in the literature searched (recorded as ours); 1,155 gaps in the earlier proofs closed and 135 open, each open one with a dated current check; each of the 85 chapters of the outline has its exposition; the run's checker reports no error. This is the pass's final package; every open gap is listed with its
current state in `LEDGER.md` and the final note.

**Who did what.** The pass is run by GPT-6 Astra (OpenAI), ChatGPT Pro mode, from a prompt
written by Claude Opus 5.5 (Anthropic) at effort max. The run checks its own rows; `CHECK_EVENTS.tsv` names each check with its type.
Claude Opus 5.5 at effort max read the final note, the checker's ledger and the newest checkpoint's rows before publishing it. No human has checked any of it.

**Files.**
- `rows/`: one file per chapter or group of additions, one decision a line: the action, the statement and proof, the literature with its
  locators and relation, the origin, the checks; `rows/certificates/` holds computation certificates;
- `STRUCTURE.json`: the integrated outline; `SECOND_PASS.tsv`: the second pass over the first integration's rows;
- `LITERATURE.tsv`: the works cited; `CHECK_EVENTS.tsv`: every check, with who, when and of which type;
- `LEDGER.md`, `PROGRESS_LEDGER.md`, `CHECK_ROWS_OUTPUT.txt`: counts, progress and the checker's output; `OPEN_DECISIONS.md`: the
  decisions the run took and why;
- `INTEGRATE_STACKS_ALGEBRAIC_GEOMETRY_ALL_report.md`, `INTEGRATE_STACKS_ALGEBRAIC_GEOMETRY_ALL_final_out.md` and `README_FINAL.md`: the run's report, its final note, with the errors found and corrected, and its guide to the package.
